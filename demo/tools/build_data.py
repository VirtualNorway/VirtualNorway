"""Builds the data for the Røa demo from open map data.

Experiment, not the production pipeline. Needs Python 3.11+, numpy and tifffile.
Usage: python build_data.py <cache folder outside Git> <output folder, e.g. ../Oslo/site/roa>

Sources: Kartverket DTM1, DOM1 and Matrikkelen building points (CC BY 4.0),
Microsoft building footprints (CDLA-Permissive-2.0), NVDB road network (NLOD).
No OpenStreetMap data and no imagery is used.
"""
import collections, datetime, gzip, json, math, pathlib, re, sys, urllib.request
import concurrent.futures as cf
import numpy as np, tifffile

LAT0, LON0 = 59.9489, 10.6470        # origin: between Røa and Hovseter
HALF = 1000                          # half the width of the area, metres
STEP = 5                             # terrain grid, metres
MS = ("https://minedbuildings.z5.web.core.windows.net/global-buildings/2026-02-03/global-buildings.geojsonl/"
      "RegionName=Norway/quadkey=120021311/part-00192-4feead82-d499-422b-94cb-c036c212127a.c000.csv.gz")
# Matrikkelen status codes for moved, demolished, or approved but not finished: not matched to a volume
GONE = {"BF", "BR", "GR", "RA", "IG", "MT"}
# privacy policy: no function label for water supply, media, traffic control, police and emergency buildings
UNLABELLED = {214, 216, 313, 411, 441, 449, 821, 822, 823}

# --- projection: GRS80 transverse Mercator, checked against Kartverket in docs/research/evidence
A, F = 6378137.0, 1 / 298.257222101
def tm(lat, lon, lon0, k0=0.9996):
    n = F / (2 - F); a = A / (1 + n) * (1 + n**2 / 4 + n**4 / 64)
    al = [n/2 - 2*n**2/3 + 5*n**3/16 + 41*n**4/180, 13*n**2/48 - 3*n**3/5 + 557*n**4/1440,
          61*n**3/240 - 103*n**4/140, 49561*n**4/161280]
    p, l = np.radians(lat), np.radians(np.asarray(lon) - lon0); s = 2*math.sqrt(n)/(1+n)
    t = np.sinh(np.arctanh(np.sin(p)) - s*np.arctanh(s*np.sin(p)))
    xi, eta = np.arctan2(t, np.cos(l)), np.arctanh(np.sin(l)/np.sqrt(1+t*t))
    return (500000 + k0*a*(eta + sum(c*np.cos(2*j*xi)*np.sinh(2*j*eta) for j, c in enumerate(al, 1))),
            k0*a*(xi + sum(c*np.sin(2*j*xi)*np.cosh(2*j*eta) for j, c in enumerate(al, 1))))

E2 = F*(2-F); _w = math.sqrt(1 - E2*math.sin(math.radians(LAT0))**2)
M_LAT = math.radians(1) * A*(1-E2)/_w**3
M_LON = math.radians(1) * A/_w*math.cos(math.radians(LAT0))
def local(lat, lon):
    """East and north in metres from the origin; flat approximation, centimetres off at 1 km."""
    dl, dn = np.asarray(lat)-LAT0, np.asarray(lon)-LON0
    return dn*M_LON*np.cos(np.radians(LAT0+dl/2))/math.cos(math.radians(LAT0)), dl*M_LAT
def affine(zone_lon):
    """Matrices between the local frame and a UTM zone, fitted over the area."""
    g = np.array([(LAT0+i*.0045, LON0+j*.009) for i in (-2,-1,0,1,2) for j in (-2,-1,0,1,2)])
    e, n = local(g[:,0], g[:,1]); u = np.stack(tm(g[:,0], g[:,1], zone_lon), 1)
    X = np.stack([e, n, np.ones(len(e))], 1); fwd = np.linalg.lstsq(X, u, rcond=None)[0]
    assert np.abs(X@fwd-u).max() < .35, np.abs(X@fwd-u).max()
    m = np.vstack([fwd.T, [0,0,1]]); return fwd, np.linalg.inv(m)[:2].T
TO32, FROM32 = affine(9); _, FROM33 = affine(15)
def ap(m, x, y): return tuple(np.moveaxis(np.stack([x, y, np.ones_like(x)], -1)@m, -1, 0))

# --- download
def get(url, path, **h):
    if not path.exists():
        path.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=100).read())
    return path
def main(cache, OUT):
    cache.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    e0, n0 = (round(float(v)) for v in tm(LAT0, LON0, 9)); R = HALF+50; bx, by = e0-R, n0-R
    def wcs(k): return get(f"https://wcs.geonorge.no/skwms1/wcs.hoyde-{k}-nhm-25832?service=WCS&version=1.0.0&request=GetCoverage"
        f"&coverage=NHM_{k.upper()}_25832&crs=EPSG:25832&bbox={bx},{by},{bx+2*R},{by+2*R}&width={2*R}&height={2*R}&format=GeoTIFF", cache/f"{k}.tif")
    def points(): return get("https://wfs.geonorge.no/skwms1/wfs.matrikkelen-bygningspunkt?service=WFS&version=2.0.0&request=GetFeature"
        f"&typeNames=app:Bygning&srsName=urn:ogc:def:crs:EPSG::25832&bbox={bx},{by},{bx+2*R},{by+2*R},urn:ogc:def:crs:EPSG::25832&count=20000", cache/"points.gml")
    def roads():
        p = cache/"roads.json"
        if not p.exists():
            e, n = (float(v) for v in tm(LAT0, LON0, 15)); o = []; r = R+60
            u = f"https://nvdbapiles.atlas.vegvesen.no/vegnett/api/v4/veglenkesekvenser/segmentert?kartutsnitt={e-r:.0f},{n-r:.0f},{e+r:.0f},{n+r:.0f}&srid=5973&antall=1000"
            while u:
                d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"X-Client": "open-data-client"}), timeout=60))
                o += d["objekter"]; u = d["metadata"].get("neste", {}).get("href") if d["metadata"]["returnert"] == 1000 else None
            p.write_text(json.dumps(o), "utf-8")
        return p
    with cf.ThreadPoolExecutor(5) as ex:
        jobs = [ex.submit(wcs, "dtm"), ex.submit(wcs, "dom"), ex.submit(points), ex.submit(roads), ex.submit(get, MS, cache/"ms.csv.gz")]
        dtm, dom, pts, rds, ms = [j.result() for j in jobs]

    # rasters resampled to the local frame, 1 m, row = north, column = east
    c = np.arange(-HALF, HALF+1, dtype=float); gx, gy = np.meshgrid(c, c); ue, un = ap(TO32, gx, gy)
    def sample(path):
        a = tifffile.imread(path).astype(float); assert a.shape == (2*R, 2*R) and a.min() > 0
        col, row = ue-bx-.5, by+2*R-un-.5; i, j = np.floor(row).astype(int), np.floor(col).astype(int); fr, fc = row-i, col-j
        return (a[i,j]*(1-fr)*(1-fc)+a[i,j+1]*(1-fr)*fc+a[i+1,j]*fr*(1-fc)+a[i+1,j+1]*fr*fc)
    T, S = sample(dtm), sample(dom); H = np.clip(S-T, 0, 80)
    base = math.floor(T.min()); g = T[::STEP, ::STEP]
    np.round((g-base)*100).astype("<u2").tofile(OUT/"terrain.bin")

    # footprints
    polys = []
    for line in gzip.open(ms, "rt", encoding="utf-8"):
        q = line[line.find("[[[")+3:].split(",", 2); lon, lat = float(q[0]), float(q[1].strip(" []"))
        if abs(lon-LON0) < .025 and abs(lat-LAT0) < .013:
            r = np.array(json.loads(line)["geometry"]["coordinates"][0][:-1]); x, y = local(r[:,1], r[:,0]); p = np.stack([x, y], 1)
            if np.abs(p).max() < HALF-12:
                a = np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])/2
                polys.append(p if a > 0 else p[::-1])
    def inside(p, x, y):
        r = np.zeros(np.broadcast(x, y).shape, bool)
        for (ax, ay), (bx_, by_) in zip(p, np.roll(p, -1, 0)):
            if ay != by_: r ^= ((ay > y) != (by_ > y)) & (x < (bx_-ax)*(y-ay)/(by_-ay)+ax)
        return r
    def cells(p, pad=0):
        x0, y0 = np.floor(p.min(0)-pad).astype(int); x1, y1 = np.ceil(p.max(0)+pad).astype(int)
        return np.meshgrid(np.arange(x0, x1+1), np.arange(y0, y1+1))
    up = (H > 2.2).astype(np.float32)
    def grow(p, d): o = p.mean(0); v = p-o; return o+v*(1+d/np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1))
    def shifts(p, cx, cy, r):
        x, y = cells(p, 4); m = inside(p, x+.01, y+.01); ring = inside(grow(p, 3), x+.01, y+.01) & ~m
        if m.sum() < 8: return None
        best = None
        for dx in range(cx-r, cx+r+1):
            for dy in range(cy-r, cy+r+1):
                v = up[np.clip(y+dy+HALF, 0, 2*HALF), np.clip(x+dx+HALF, 0, 2*HALF)]
                s = v[m].mean()-.5*v[ring].mean()-.015*math.hypot(dx-cx, dy-cy)
                if best is None or s > best[0]: best = (s, dx, dy, v[m].mean())
        return best
    first = [b for b in (shifts(p, 0, 0, 5) for p in polys) if b and b[3] > .8]
    gx_, gy_ = (round(float(np.median([b[i] for b in first]))) for i in (1, 2))

    # official building points
    txt = pts.read_text("utf-8"); P = []
    for m in txt.split("<wfs:member>")[1:]:
        f = lambda k: (re.search(rf"<app:{k}>([^<]*)", m) or [None, ""])[1]
        x, y = (float(v) for v in re.search(r"<gml:pos>([\d.]+) ([\d.]+)", m).groups()); lx, ly = ap(FROM32, np.array(x), np.array(y))
        kind = int(f("bygningstype") or 0)
        if kind in UNLABELLED: kind = 0
        if f("bygningsstatus") not in GONE and max(abs(lx), abs(ly)) < HALF-12: P.append((float(lx), float(ly), int(f("bygningsnummer") or 0), kind, f("bygningsstatus")))

    # volumes and roofs
    B, mask, drop, off = [], np.zeros_like(H, bool), collections.Counter(), []
    for p in polys:
        b = shifts(p, gx_, gy_, 2)
        if not b: drop["too small"] += 1; continue
        if b[3] < .5: drop["nothing standing there in the height data"] += 1; continue
        p = p+np.array([b[1], b[2]]); off.append(b[1:3]); x, y = cells(p); m = inside(p, x+.01, y+.01); xs, ys = x[m], y[m]; z = S[ys+HALF, xs+HALF]
        keep = H[ys+HALF, xs+HALF] > 2
        if keep.sum() < 8: drop["too low"] += 1; continue
        mask[ys+HALF, xs+HALF] = True; xs, ys, z = xs[keep], ys[keep], z[keep]
        ground = float(T[np.clip(np.round(p[:,1]).astype(int)+HALF,0,2*HALF), np.clip(np.round(p[:,0]).astype(int)+HALF,0,2*HALF)].min())
        # smallest rectangle around the outline
        rect = None
        for v in np.roll(p, -1, 0)-p:
            L = np.linalg.norm(v)
            if L < 1.5: continue
            u = v/L; w = np.array([-u[1], u[0]]); a, c_ = p@u, p@w; area = np.ptp(a)*np.ptp(c_)
            if rect is None or area < rect[0]: rect = (area, u, w, a.min(), a.max(), c_.min(), c_.max())
        parea = abs(np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])/2)
        med = float(np.median(z)); flat = float(np.median(np.abs(z-med))); roof = None
        if rect and parea/rect[0] > .78 and parea < 700:
            _, u, w, a0, a1, c0, c1 = rect; q = np.stack([xs, ys], 1)
            for ax, lo, hi, al, lo2, hi2 in ((w, c0, c1, u, a0, a1), (u, a0, a1, w, c0, c1)):
                half = (hi-lo)/2
                for sh in (-.15, 0, .15):
                    d = np.abs(q@ax-(lo+hi)/2-sh*half); k = np.ones(len(z), bool)
                    for _ in range(3):
                        if k.sum() < 8: break
                        s, i0 = np.polyfit(d[k], z[k], 1); r = np.abs(z-(i0+s*d)); k = r < max(.5, 2.5*np.median(r))
                    e = float(np.median(np.abs(z-(i0+s*d))))
                    if -1.6 < s < -.2 and k.mean() > .65 and e < .62*flat and e < .6 and (roof is None or e < roof[0]):
                        roof = (e, ax, al, lo, hi, lo2, hi2, i0, i0+s*half)
        lo_, hi_ = p.min(0)-4, p.max(0)+4
        near_ = [t for t in P if lo_[0] < t[0] < hi_[0] and lo_[1] < t[1] < hi_[1]]
        hit = [t for t in near_ if inside(p, t[0], t[1])] or [t for t in near_ if inside(grow(p, 3), t[0], t[1])]
        rec = {"g": round(ground-base, 1), "n": [hit[0][2], hit[0][3]] if hit else None}
        if roof and roof[8]-ground > 1.5:
            _, ax, al, lo, hi, lo2, hi2, top, eave = roof
            pts4 = [al*s2+ax*s1 for s1, s2 in ((lo, lo2), (lo, hi2), (hi, hi2), (hi, lo2))]
            a = sum(pts4[i][0]*pts4[(i+1)%4][1]-pts4[(i+1)%4][0]*pts4[i][1] for i in range(4))
            if a < 0: pts4 = [pts4[1], pts4[0], pts4[3], pts4[2]]
            rec |= {"p": [[round(float(v), 1) for v in t] for t in pts4], "h": round(eave-ground, 1), "r": round(top-ground, 1)}   # ridge parallel to side 0-1
        else: rec |= {"p": [[round(float(v), 1) for v in t] for t in p], "h": round(med-ground, 1)}
        B.append(rec)

    # trees: tops in the surface model away from buildings
    near = mask.copy()
    for _ in range(3): near[1:] |= near[:-1]; near[:-1] |= near[1:]; near[:,1:] |= near[:,:-1]; near[:,:-1] |= near[:,1:]
    V = np.where(near, 0, H); K = sum(np.roll(V, (i, j), (0, 1)) for i in (-1,0,1) for j in (-1,0,1))/9
    pk = (K > 3.5) & (V < 40)
    for i in range(-2, 3):
        for j in range(-2, 3):
            if i or j: pk &= K >= np.roll(K, (i, j), (0, 1))
    yy, xx = np.nonzero(pk); order = np.argsort(-K[yy, xx]); taken = {}; trees = []
    for i in order:
        x, y, h = xx[i]-HALF, yy[i]-HALF, float(V[yy[i], xx[i]]); d = 1.5+.13*h; k = (int(x//6), int(y//6))
        if max(abs(x), abs(y)) > HALF-6 or any((x-a)**2+(y-b)**2 < d*d for i1 in (-1,0,1) for j1 in (-1,0,1) for a, b in taken.get((k[0]+i1, k[1]+j1), ())): continue
        taken.setdefault(k, []).append((x, y)); trees.append((x*10, y*10, round(h*10)))
    np.array(trees, "<i2").tofile(OUT/"trees.bin")

    # roads
    kinds = {"Enkel bilveg": 0, "Kanalisert veg": 0, "Rundkjøring": 0, "Rampe": 0, "Gang- og sykkelveg": 1, "Sykkelveg": 1, "Gangveg": 1, "Fortau": 1, "Trapp": 1, "Gatetun": 0}
    seen, Rd, skipped = set(), [], collections.Counter()
    for o in json.loads(rds.read_text("utf-8")):
        k = kinds.get(o["typeVeg"]); geo = o["geometri"]
        if k is None or o["detaljnivå"] == "Vegtrase": skipped[o["typeVeg"]] += 1; continue
        if geo.get("medium") in ("U", "B", "W") or geo.get("medium_kode") in ("U",): skipped["below ground"] += 1; continue
        key = geo["wkt"]
        if key in seen: continue
        seen.add(key); q = np.array([[float(v) for v in t.split()[:2]] for t in re.search(r"\((.*)\)", key)[1].split(",")])
        x, y = ap(FROM33, q[:,0], q[:,1]); ok = (np.abs(x) < HALF-2) & (np.abs(y) < HALF-2)
        if ok.sum() < 2: continue
        lanes = len([f for f in o.get("feltoversikt", []) if re.fullmatch(r"\d+", f)]) or 1
        w = max(3.2, 3*lanes) if k == 0 else 2.2
        Rd.append([k, round(w, 1), [round(float(v), 1) for t in zip(x[ok], y[ok]) for v in t]])

    dump = lambda n, d: (OUT/n).write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":")), "utf-8")
    dump("buildings.json", B); dump("roads.json", Rd)
    live = P
    covered = sum(bool(mask[max(0,round(t[1])+HALF-2):round(t[1])+HALF+3, max(0,round(t[0])+HALF-2):round(t[0])+HALF+3].any()) for t in live)
    rep = {"origin": [LAT0, LON0], "half": HALF, "step": STEP, "base": base, "mLat": round(M_LAT, 3), "mLon": round(M_LON, 3), "footprints_in": len(polys), "buildings": len(B), "gable": sum("r" in b for b in B),
           "matched_to_register": sum(bool(b["n"]) for b in B), "register_points": len(live), "register_points_covered": covered,
           "footprint_shift_m": [gx_, gy_], "dropped": dict(drop), "trees": len(trees), "roads": len(Rd), "retrieved": datetime.date.fromtimestamp(dtm.stat().st_mtime).isoformat()}
    dump("meta.json", rep); print(json.dumps(rep, indent=1)); print("status", collections.Counter(t[4] for t in P)); print("skipped roads", dict(skipped))
    for f in sorted(OUT.iterdir()): print(f.name, f.stat().st_size)

if __name__ == "__main__": main(pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]))
