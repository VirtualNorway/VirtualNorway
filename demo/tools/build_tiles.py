"""Builds map tiles for one region from open map data.

Experiment, not the production pipeline. Needs Python 3.11+, numpy and tifffile.
Usage: python build_tiles.py <cache folder outside Git> <region repository, e.g. ../Oslo> <tiles, e.g. 17350-17355/9520-9527>

Only the named tiles are built. Tiles built earlier stay as they are, so an area grows by naming new tiles.
Tiles are Web Mercator squares at zoom 15 (about 611 m in Oslo), the same grid for every municipality.

Sources: Kartverket DTM1, DOM1, Matrikkelen building points and municipal borders (CC BY 4.0),
Microsoft building footprints (CDLA-Permissive-2.0), NVDB road network (NLOD).
No OpenStreetMap data and no imagery is used.
"""
import argparse, collections, csv, datetime, gzip, hashlib, json, math, pathlib, re, time, urllib.request
import concurrent.futures as cf
import numpy as np, tifffile
import recipes

REGION = {"id": "oslo", "name": "Oslo", "origin": {"lon": 10.75, "lat": 59.91}}; MUNICIPALITY = "0301"
Z, N = 15, 2**15
CELLS = 128                          # terrain squares along one side of a tile
HW = 390                             # half the width of the working window: the tile and about 80 m around it, metres
R = 412                              # the same in UTM, which is turned a little
MS = "https://minedbuildings.z5.web.core.windows.net/global-buildings/dataset-links.csv"
# Matrikkelen status codes for moved, demolished, or approved but not finished: not matched to a volume
GONE = {"BF", "BR", "GR", "RA", "IG", "MT"}
# privacy policy: no function label for water supply, media, traffic control, police and emergency buildings
UNLABELLED = {214, 216, 313, 411, 441, 449, 821, 822, 823}
ROADS = {"Enkel bilveg": 0, "Kanalisert veg": 0, "Rundkjøring": 0, "Rampe": 0, "Gang- og sykkelveg": 1, "Sykkelveg": 1, "Gangveg": 1, "Fortau": 1, "Trapp": 1, "Gatetun": 0}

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

O = REGION["origin"]; _, NORTH0 = tm(O["lat"], O["lon"], O["lon"], 1)
def frame(lat, lon):
    """The region's flat frame: metres east and north of its origin. True to scale within 1:200,000 inside 20 km."""
    e, n = tm(lat, lon, O["lon"], 1); return e-500000, n-NORTH0
def to_tile(lat, lon): return (np.asarray(lon)+180)/360*N, (1-np.arcsinh(np.tan(np.radians(lat)))/math.pi)/2*N
def from_tile(x, y): return np.degrees(np.arctan(np.sinh(math.pi*(1-2*np.asarray(y)/N)))), np.asarray(x)/N*360-180

def ring_mask(edges, x, y):
    """Points inside a set of rings, given as an array of edges (ax, ay, bx, by)."""
    r = np.zeros(np.broadcast(x, y).shape, bool)
    if r.size:
        for ax, ay, bx, by in edges[(np.minimum(edges[:,1], edges[:,3]) <= np.max(y)) & (np.maximum(edges[:,1], edges[:,3]) >= np.min(y))]:
            if ay != by: r ^= ((ay > y) != (by > y)) & (x < (bx-ax)*(y-ay)/(by-ay)+ax)
    return r
def edges(geometry):
    polys = [geometry["coordinates"]] if geometry["type"] == "Polygon" else geometry["coordinates"]
    return np.array([(*a[:2], *b[:2]) for p in polys for r in p for a, b in zip(r, r[1:]+r[:1])], float).reshape(-1, 4)

# --- download
def get(url, path, **h):
    if path.exists(): return path
    for attempt in range(4):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=90).read()
            if path.suffix == ".tif" and data[:2] not in (b"II", b"MM"): raise OSError("not a height file")
            path.write_bytes(data); return path
        except OSError:
            if attempt == 3: raise
            time.sleep(3*(attempt+1))
def centre(x, y):
    c = [frame(*from_tile(x+i, y+j)) for i, j in ((0, 1), (1, 1), (1, 0), (0, 0))]       # sw, se, ne, nw
    c = np.array(c, float); return c.mean(0), c-c.mean(0)
def window(x, y): return [round(float(v)) for v in tm(*from_tile(x+.5, y+.5), 9)]
def wcs(cache, x, y, k):
    e, n = window(x, y); s = 2*R
    return get(f"https://wcs.geonorge.no/skwms1/wcs.hoyde-{k}-nhm-25832?service=WCS&version=1.0.0&request=GetCoverage&coverage=NHM_{k.upper()}_25832"
               f"&crs=EPSG:25832&bbox={e-R},{n-R},{e+R},{n+R}&width={s}&height={s}&format=GeoTIFF", cache/f"{k}-{x}-{y}.tif")
def points(cache, x, y):
    e, n = window(x, y)
    return get("https://wfs.geonorge.no/skwms1/wfs.matrikkelen-bygningspunkt?service=WFS&version=2.0.0&request=GetFeature&typeNames=app:Bygning"
               f"&srsName=urn:ogc:def:crs:EPSG::25832&bbox={e-R},{n-R},{e+R},{n+R},urn:ogc:def:crs:EPSG::25832&count=20000", cache/f"points-{x}-{y}.gml")
def roads(cache, x, y):
    p = cache/f"roads-{x}-{y}.json"
    if not p.exists():
        e, n = (float(v) for v in tm(*from_tile(x+.5, y+.5), 15)); o, i = [], 0
        u = f"https://nvdbapiles.atlas.vegvesen.no/vegnett/api/v4/veglenkesekvenser/segmentert?kartutsnitt={e-R:.0f},{n-R:.0f},{e+R:.0f},{n+R:.0f}&srid=5973&antall=1000"
        while u:
            part = get(u, cache/f"roads-{x}-{y}.part{i}", **{"X-Client": "open-data-client"}); d = json.loads(part.read_text("utf-8")); part.unlink(); i += 1
            o += d["objekter"]; u = d["metadata"].get("neste", {}).get("href") if d["metadata"]["returnert"] == 1000 else None
        p.write_text(json.dumps(o), "utf-8")
    return p
def footprints(cache, keys):
    """Outlines around the wanted tiles, as arrays of longitude and latitude."""
    q = {"".join(str(((x >> i) & 1)+2*((y >> i) & 1)) for i in range(Z-1, Z-10, -1)) for x, y in keys}
    links = [r for r in csv.DictReader(get(MS, cache/"footprints.csv").open(encoding="utf-8")) if r["Location"] == "Norway" and r["QuadKey"] in q]
    la1, lo0 = from_tile(min(k[0] for k in keys)-.2, min(k[1] for k in keys)-.2); la0, lo1 = from_tile(max(k[0] for k in keys)+1.2, max(k[1] for k in keys)+1.2); out = []
    for r in links:
        for line in gzip.open(get(r["Url"], cache/f"footprints-{r['QuadKey']}.csv.gz"), "rt", encoding="utf-8"):
            v = line[line.find("[[[")+3:].split(",", 2); lon, lat = float(v[0]), float(v[1].strip(" []"))
            if lo0 < lon < lo1 and la0 < lat < la1: out.append(np.array(json.loads(line)["geometry"]["coordinates"][0][:-1], float))
    return out

# --- one tile
def inside(p, x, y): return ring_mask(np.hstack([p, np.roll(p, -1, 0)]), x, y)
def cells(p, pad=0):
    x0, y0 = np.floor(p.min(0)-pad).astype(int); x1, y1 = np.ceil(p.max(0)+pad).astype(int)
    return np.meshgrid(np.arange(x0, x1+1), np.arange(y0, y1+1))
def grow(p, d): o = p.mean(0); v = p-o; return o+v*(1+d/np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1))
def area(p): return np.sum(p[:,0]*np.roll(p[:,1], -1)-np.roll(p[:,0], -1)*p[:,1])/2

def paint(look, height):
    """colours for one building; stripes are given from the roof down and leave as heights above the ground"""
    out = {"w": look["wall"], "r": look["roof"]}; s = []
    if "ends" in look: out["e"] = look["ends"]
    for i in range(40 if "every" in look else 1):
        for a, b, c in look.get("stripes", []):
            z1, z0 = height-a-i*look.get("every", 0), height-b-i*look.get("every", 0)
            if z0 > .4: s.append([round(z0, 2), round(z1, 2), c])
    return out | ({"s": s} if s else {})

def build(cache, x0, y0, rings, border, left_out, changes, models, looks):
    # corrections with a public source: replaced outlines, cleared plots and buildings that are newer than the map data
    for o in (o for c in changes for o in c.get("outlines", [])):
        rings = [np.array(o["ring"]) if hit else r for r in rings if not (hit := ring_mask(np.hstack([r, np.roll(r, -1, 0)]), *o["at"]).item()) or o["ring"]]    # no ring: the outline is removed
    mid, corners = centre(x0, y0); stat = collections.Counter(); modelled = []
    # linear maps between the tile's own metres and other systems, fitted over the window (errors of a few centimetres)
    g = np.array([(x0+.5+i*.35, y0+.5+j*.35) for i in (-2,-1,0,1,2) for j in (-2,-1,0,1,2)]); la, lo = from_tile(g[:,0], g[:,1])
    X = np.column_stack([np.stack(frame(la, lo), 1)-mid, np.ones(len(g))])
    def fit(t, tol):
        t = np.stack(t, 1); m = np.linalg.lstsq(X, t, rcond=None)[0]; assert np.abs(X@m-t).max() < tol, np.abs(X@m-t).max(); return m
    def ap(m, x, y): return tuple(np.moveaxis(np.stack([x, y, np.ones_like(x)], -1)@m, -1, 0))
    def inv(m): return np.linalg.inv(np.vstack([m.T, [0, 0, 1]]))[:2].T
    to32, to33, to_ll, to_uv = fit(tm(la, lo, 9), .1), fit(tm(la, lo, 15), .1), fit((lo, la), 1e-5), fit((g[:,0]-x0, g[:,1]-y0), 3e-4)
    here = lambda u, v: (u >= 0) & (u < 1) & (v >= 0) & (v < 1)

    e, n = window(x0, y0); bx, by = e-R, n-R
    def raster(k):
        a = tifffile.imread(cache/f"{k}-{x0}-{y0}.tif").astype(float); assert a.shape == (2*R, 2*R); a[a < -50] = 0; return a
    def sample(a, ue, un):
        col, row = ue-bx-.5, by+2*R-un-.5; i, j = np.floor(row).astype(int), np.floor(col).astype(int); fr, fc = row-i, col-j
        return a[i,j]*(1-fr)*(1-fc)+a[i,j+1]*(1-fr)*fc+a[i+1,j]*fr*(1-fc)+a[i+1,j+1]*fr*fc
    dtm = raster("dtm")
    # terrain with one extra row and column on every side; shared points get the same input in both tiles, so edges match
    gi, gj = np.meshgrid(np.arange(-1, CELLS+2), np.arange(-1, CELLS+2)); vla, vlo = from_tile(x0+gi/CELLS, y0+1-gj/CELLS)
    G = np.round(sample(dtm, *tm(vla, vlo, 9))*100).astype(int)
    c = np.arange(-HW, HW+1, dtype=float); ue, un = ap(to32, *np.meshgrid(c, c))
    T, S = sample(dtm, ue, un), sample(raster("dom"), ue, un); H = np.clip(S-T, 0, 80)

    # outlines near the tile; each belongs to the tile that holds its middle
    polys = []
    for r in rings:
        q = np.stack(frame(r[:,1], r[:,0]), 1)-mid
        if np.abs(q).max() < HW-12: polys.append((q if area(q) > 0 else q[::-1], r.mean(0)))
    # buildings with a recipe replace the outline that holds their middle
    for b in models:
        c, U, _ = recipes.corners(b); q = np.stack(ap(inv(to32), *np.array(c+[b["origin"]], float).T), 1); q, o = q[:4], q[4]
        if np.abs(q).max() < HW-12: modelled.append((b, q, o))
    polys = [r for r in polys if not any(inside(r[0], *q.mean(0)[:, None]).item() for _, q, _ in modelled)]
    up = (H > 2.2).astype(np.float32)
    def shifts(p, cx, cy, r):
        x, y = cells(p, 4); m = inside(p, x+.01, y+.01); ring = inside(grow(p, 3), x+.01, y+.01) & ~m
        if m.sum() < 8: return None
        best = None
        for dx in range(cx-r, cx+r+1):
            for dy in range(cy-r, cy+r+1):
                v = up[np.clip(y+dy+HW, 0, 2*HW), np.clip(x+dx+HW, 0, 2*HW)]
                s = v[m].mean()-.5*v[ring].mean()-.015*math.hypot(dx-cx, dy-cy)
                if best is None or s > best[0]: best = (s, dx, dy, v[m].mean())
        return best

    # official building points
    P = []
    for m in (cache/f"points-{x0}-{y0}.gml").read_text("utf-8").split("<wfs:member>")[1:]:
        f = lambda k: (re.search(rf"<app:{k}>([^<]*)", m) or [None, ""])[1]
        px, py = (float(v) for v in re.search(r"<gml:pos>([\d.]+) ([\d.]+)", m).groups()); lx, ly = ap(inv(to32), np.array(px), np.array(py))
        kind = int(f("bygningstype") or 0); kind = 0 if kind in UNLABELLED else kind
        if f("bygningsstatus") not in GONE and max(abs(lx), abs(ly)) < HW-12: P.append((float(lx), float(ly), int(f("bygningsnummer") or 0), kind))

    # volumes and roofs
    B, mask = [], np.zeros_like(H, bool)
    for p, m0 in polys:
        u, v = to_tile(m0[1], m0[0]); mine = math.floor(u) == x0 and math.floor(v) == y0 and ring_mask(border, *m0).item()
        if mine and ring_mask(left_out, *m0).item(): mine = False
        b = shifts(p, 0, 0, 2); stat["outlines"] += mine
        if not b: stat["dropped, too small"] += mine; continue
        if b[3] < .5: stat["dropped, nothing standing there"] += mine; continue
        p = p+np.array([b[1], b[2]]); x, y = cells(p); m = inside(p, x+.01, y+.01); xs, ys = x[m], y[m]; z = S[ys+HW, xs+HW]
        keep = H[ys+HW, xs+HW] > 2
        if keep.sum() < 8: stat["dropped, too low"] += mine; continue
        mask[ys+HW, xs+HW] = True
        if not mine: continue
        xs, ys, z = xs[keep], ys[keep], z[keep]
        ground = float(T[np.clip(np.round(p[:,1]).astype(int)+HW,0,2*HW), np.clip(np.round(p[:,0]).astype(int)+HW,0,2*HW)].min())
        # smallest rectangle around the outline
        rect = None
        for v in np.roll(p, -1, 0)-p:
            L = np.linalg.norm(v)
            if L < 1.5: continue
            u = v/L; w = np.array([-u[1], u[0]]); a, c_ = p@u, p@w; s = np.ptp(a)*np.ptp(c_)
            if rect is None or s < rect[0]: rect = (s, u, w, a.min(), a.max(), c_.min(), c_.max())
        parea = abs(area(p)); med = float(np.median(z)); flat = float(np.median(np.abs(z-med))); roof = None
        if rect and parea/rect[0] > .78 and parea < 700:
            _, u, w, a0, a1, c0, c1 = rect; q = np.stack([xs, ys], 1)
            for ax, lo_, hi_, al, lo2, hi2 in ((w, c0, c1, u, a0, a1), (u, a0, a1, w, c0, c1)):
                half = (hi_-lo_)/2
                for sh in (-.15, 0, .15):
                    d = np.abs(q@ax-(lo_+hi_)/2-sh*half); k = np.ones(len(z), bool)
                    for _ in range(3):
                        if k.sum() < 8: break
                        s, i0 = np.polyfit(d[k], z[k], 1); r = np.abs(z-(i0+s*d)); k = r < max(.5, 2.5*np.median(r))
                    e_ = float(np.median(np.abs(z-(i0+s*d))))
                    if -1.6 < s < -.2 and k.mean() > .65 and e_ < .62*flat and e_ < .6 and (roof is None or e_ < roof[0]):
                        roof = (e_, ax, al, lo_, hi_, lo2, hi2, i0, i0+s*half)
        l_, h_ = p.min(0)-4, p.max(0)+4; near_ = [t for t in P if l_[0] < t[0] < h_[0] and l_[1] < t[1] < h_[1]]
        hit = [t for t in near_ if inside(p, t[0], t[1])] or [t for t in near_ if inside(grow(p, 3), t[0], t[1])]
        rec = {"g": round(ground, 1), "n": [hit[0][2], hit[0][3]] if hit else None}
        look = next((l for l in looks if (hit and hit[0][2] in l.get("numbers", [])) or any(inside(p, *(np.stack(frame(a[1], a[0]))-mid)[:, None]).item() for a in l.get("at", []))), None)
        if roof and roof[8]-ground > 1.5:
            _, ax, al, lo_, hi_, lo2, hi2, top, eave = roof
            q = np.array([al*s2+ax*s1 for s1, s2 in ((lo_, lo2), (lo_, hi2), (hi_, hi2), (hi_, lo2))])
            if area(q) < 0: q = q[[1, 0, 3, 2]]
            rec |= {"p": np.round(q, 1).tolist(), "h": round(eave-ground, 1), "r": round(top-ground, 1)}   # ridge parallel to side 0-1
        else: rec |= {"p": np.round(p, 1).tolist(), "h": round(med-ground, 1)}
        if look: rec["l"] = paint(look, rec["h"]); stat["coloured from photos"] += 1
        B.append(rec)
    plots = [np.stack(frame(*np.array(c["plot"]).T[::-1]), 1)-mid for c in changes if "plot" in c]
    for b in (b for c in changes for b in c.get("buildings", [])):
        r = np.array(b["ring"]); u, v = to_tile(r[:,1].mean(), r[:,0].mean())
        p = np.stack(frame(r[:,1], r[:,0]), 1)-mid; p = p if area(p) > 0 else p[::-1]
        x, y = cells(p); m = inside(p, x+.01, y+.01) & (abs(x) <= HW) & (abs(y) <= HW); mask[y[m]+HW, x[m]+HW] = True      # no trees on these roofs, also where they reach in from the next tile
        if (math.floor(u), math.floor(v)) != (x0, y0): continue
        ground = float(T[np.round(p[:,1]).astype(int)+HW, np.round(p[:,0]).astype(int)+HW].min())
        B.append({"g": round(ground, 1), "n": b["n"], "p": np.round(p, 1).tolist(), "h": round(b["top"]-ground, 1), "t": b["note"], **({"s": b["status"]} if "status" in b else {}), **({"f": 1} if b.get("planned") else {}),
                  **{k: b[f] for k, f in (("k", "name"), ("q", "quality")) if f in b}, **({"m": 1} if b.get("marker") else {}),
                  **({"l": paint(next(l for l in looks if l["name"] == b["look"]), b["top"]-ground)} if "look" in b else {})})
    for b, p, o in modelled:
        x, y = cells(p); m = inside(grow(p, 2), x+.01, y+.01) & (abs(x) <= HW) & (abs(y) <= HW); mask[y[m]+HW, x[m]+HW] = True
        u, v = ap(to_uv, *p.mean(0))
        if not (0 <= u < 1 and 0 <= v < 1): continue
        m = inside(p, x+.01, y+.01) & (abs(x) <= HW) & (abs(y) <= HW); ground = round(float(T[y[m]+HW, x[m]+HW].min()), 1); d = p[3]-p[0]; d = d/np.hypot(*d)
        B.append({"g": ground, "n": b["n"], "p": np.round(p, 2).tolist(), "h": round(b["top"]-ground, 2), "t": b["note"], "s": b["status"],
                  "d": {"o": np.round(o, 2).tolist(), "u": np.round(d, 5).tolist(), "c": list(b["colours"].values()), "b": recipes.expand(b, ground, b["colours"], b["openings"])}})
        stat["buildings from recipes"] += 1
    stat.update({"buildings": len(B), "pitched roofs": sum("r" in b for b in B), "matched to the register": sum(bool(b["n"]) for b in B)})
    if P:
        px, py = np.array([t[:2] for t in P]).T; lon, lat = ap(to_ll, px, py)
        own = here(*ap(to_uv, px, py)) & ring_mask(border, lon, lat) & ~ring_mask(left_out, lon, lat); stat["register points"] += int(own.sum())
        i, j = np.round(py[own]).astype(int)+HW, np.round(px[own]).astype(int)+HW
        stat["register points covered"] += sum(bool(mask[a-2:a+3, b-2:b+3].any()) for a, b in zip(i, j))

    # trees: tops in the surface model away from buildings
    near = mask.copy()
    for _ in range(3): near[1:] |= near[:-1]; near[:-1] |= near[1:]; near[:,1:] |= near[:,:-1]; near[:,:-1] |= near[:,1:]
    V = np.where(near, 0, H); K = sum(np.roll(V, (i, j), (0, 1)) for i in (-1,0,1) for j in (-1,0,1))/9; pk = (K > 3.5) & (V < 40)
    for i in range(-2, 3):
        for j in range(-2, 3):
            if i or j: pk &= K >= np.roll(K, (i, j), (0, 1))
    yy, xx = np.nonzero(pk); taken = {}; trees = []
    for i in np.argsort(-K[yy, xx], kind="stable"):
        x, y, h = xx[i]-HW, yy[i]-HW, float(V[yy[i], xx[i]]); d = 1.5+.13*h; k = (int(x//6), int(y//6))
        if max(abs(x), abs(y)) > HW-6 or any((x-a)**2+(y-b)**2 < d*d for i1 in (-1,0,1) for j1 in (-1,0,1) for a, b in taken.get((k[0]+i1, k[1]+j1), ())): continue
        taken.setdefault(k, []).append((x, y)); trees.append((x, y, round(h*10)))
    trees = np.array(trees, float).reshape(-1, 3)
    for p in plots: trees = trees[~inside(p, trees[:,0], trees[:,1])]
    u, v = ap(to_uv, trees[:,0], trees[:,1]); lon, lat = ap(to_ll, trees[:,0], trees[:,1])
    # how much forest there is around each terrain point, 0-9; the ground is drawn darker there
    C = np.zeros((CELLS+3, CELLS+3)); i, j = np.round((1-v)*CELLS).astype(int)+1, np.round(u*CELLS).astype(int)+1; k = (i >= 0) & (j >= 0) & (i < CELLS+3) & (j < CELLS+3)
    np.add.at(C, (i[k], j[k]), trees[k, 2]/150); C = sum(np.roll(C, (a, b), (0, 1)) for a in (-1,0,1) for b in (-1,0,1))[1:-1, 1:-1]
    trees = trees[here(u, v) & ring_mask(border, lon, lat)]; trees[:, :2] *= 10; stat["trees"] = len(trees)

    # roads, cut at the edges of the tile
    def cut(q):
        """the parts of a line that lie in this tile and inside the border"""
        uv, line, out = np.stack(ap(to_uv, q[:,0], q[:,1]), 1), [], []
        def close():
            if len(line) > 1: out.append([round(float(v), 1) for t in line for v in t])
            line.clear()
        for a, b, ua, ub in zip(q, q[1:], uv, uv[1:]):
            ts = sorted({0., 1., *(float((s-ua[i])/(ub[i]-ua[i])) for i in (0, 1) for s in (0, 1) if (ua[i] < s) != (ub[i] < s))})
            for t0, t1 in zip(ts, ts[1:]):
                m = a+(b-a)*(t0+t1)/2; um = ua+(ub-ua)*(t0+t1)/2
                if here(*um) and ring_mask(border, *(float(v) for v in ap(to_ll, m[0], m[1]))).item():
                    if not line: line.append(a+(b-a)*t0)
                    line.append(a+(b-a)*t1)
                else: close()
        close()
        return out
    seen, lines = set(), []
    for o in json.loads((cache/f"roads-{x0}-{y0}.json").read_text("utf-8")):
        k, geo = ROADS.get(o["typeVeg"]), o["geometri"]
        if k is None or o["detaljnivå"] == "Vegtrase" or geo.get("medium") in ("U", "B", "W") or geo["wkt"] in seen: continue
        seen.add(geo["wkt"]); q = np.array([[float(v) for v in t.split()[:2]] for t in re.search(r"\((.*)\)", geo["wkt"])[1].split(",")])
        q = np.stack(ap(inv(to33), q[:,0], q[:,1]), 1)
        lanes = len([f for f in o.get("feltoversikt", []) if re.fullmatch(r"\d+", f)]) or 1; w = max(3.2, 3*lanes) if k == 0 else 2.2
        lines += [[k, round(w, 1), l] for l in cut(q)]
    # planned routes: dashed where they run underground
    plans = []
    for r in (r for c in changes for r in c.get("routes", [])):
        q = np.array(r["line"]); q = np.stack(frame(q[:,1], q[:,0]), 1)-mid; s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
        for a in np.arange(0, s[-1], r["dash"]*1.6) if "dash" in r else [0]:
            b = min(a+r["dash"], s[-1]) if "dash" in r else s[-1]; t = np.r_[a, s[(s > a) & (s < b)], b]
            plans += [[r["width"], l] for l in cut(np.stack([np.interp(t, s, q[:,i]) for i in (0, 1)], 1))]
    stat["road pieces"] = len(lines)

    d = np.diff(G, axis=1, prepend=0); d[1:, 0] = np.diff(G[:, 0])       # each number is the change from the one before, rows from the south
    return {"key": f"{Z}/{x0}/{y0}", "heights": d.ravel().tolist(), "cover": "".join(map(str, np.clip(np.round(C/4*9), 0, 9).astype(int).ravel())),
            "buildings": B, "roads": lines, **({"plans": plans} if plans else {}), "trees": trees.astype(int).ravel().tolist()}, dict(stat)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cache", type=pathlib.Path); ap.add_argument("region", type=pathlib.Path); ap.add_argument("tiles"); a = ap.parse_args()
    xs, ys = ([int(v) for v in t.split("-")] for t in a.tiles.split("/")); keys = [(x, y) for x in range(xs[0], xs[-1]+1) for y in range(ys[0], ys[-1]+1)]
    a.cache.mkdir(parents=True, exist_ok=True)
    # Properties the maintainer leaves out. The file is local and never published, so a missing file must stop the build.
    local = a.region/".local"/"left-out.geojson"
    if not local.exists(): raise SystemExit(f"{local} is missing. Ask the region's maintainer for it before building.")
    left_out = np.vstack([np.zeros((0, 4)), *(edges(f["geometry"]) for f in json.loads(local.read_text("utf-8"))["features"])])
    own = a.region/"changes.json"; changes = json.loads(own.read_text("utf-8"))["changes"] if own.exists() else []; models = list(recipes.load(a.region/"recipes")); look = a.region/"colours.json"; looks = json.loads(look.read_text("utf-8"))["looks"] if look.exists() else []
    border = edges(json.loads(get(f"https://ws.geonorge.no/kommuneinfo/v1/kommuner/{MUNICIPALITY}/omrade?utkoordsys=4258", a.cache/"border.json").read_text("utf-8"))["omrade"])
    def ours(k):
        la, lo = from_tile(*np.meshgrid(k[0]+np.linspace(0, 1, 33), k[1]+np.linspace(0, 1, 33))); return ring_mask(border, lo, la).any()
    keys = [k for k in keys if ours(k)]; print(len(keys), "tiles touch", REGION["name"])
    t = time.time()
    # the height service fails when asked for several files at once, so heights are fetched one by one
    with cf.ThreadPoolExecutor(1) as heights, cf.ThreadPoolExecutor(3) as other:
        jobs = [heights.submit(wcs, a.cache, *k, n) for k in keys for n in ("dtm", "dom")]+[other.submit(f, a.cache, *k) for k in keys for f in (points, roads)]
        for i, j in enumerate(cf.as_completed(jobs), 1):
            j.result()
            if i % 40 == 0: print(i, "of", len(jobs), "files", flush=True)
    print(f"downloaded in {time.time()-t:.0f} s"); t = time.time()
    rings = footprints(a.cache, keys); first = np.array([r[0] for r in rings]).reshape(-1, 2); tx, ty = to_tile(first[:,1], first[:,0])

    site = a.region/"site"; out = site/"tiles"; out.mkdir(parents=True, exist_ok=True); world = site/"world.json"
    listed = {t["key"]: t for t in json.loads(world.read_text("utf-8"))["tiles"]} if world.exists() else {}
    total = collections.Counter()
    with cf.ProcessPoolExecutor(8) as ex:
        jobs = {ex.submit(build, a.cache, x, y, [rings[i] for i in np.nonzero((np.abs(tx-x-.5) < .8) & (np.abs(ty-y-.5) < .8))[0]], border, left_out, changes, models, looks): (x, y) for x, y in keys}
        for j in cf.as_completed(jobs):
            (x, y), (tile, stat) = jobs[j], j.result(); total.update(stat)
            data = json.dumps(tile, separators=(",", ":")).encode(); name = f"{Z}-{x}-{y}.{hashlib.sha256(data).hexdigest()[:8]}.json"; (out/name).write_bytes(data)
            date = datetime.date.fromtimestamp((a.cache/f"dtm-{x}-{y}.tif").stat().st_mtime).isoformat()
            listed[tile["key"]] = {"key": tile["key"], "url": f"tiles/{name}", "bytes": len(data), "buildings": len(tile["buildings"]), "retrieved": date}
    world.write_text(json.dumps({"format": "vn-demo-tiles-1", "region": REGION, "zoom": Z, "cells": CELLS, "tiles": [listed[k] for k in sorted(listed)]}, ensure_ascii=False, indent=1), "utf-8", newline="\n")
    keep = {pathlib.Path(t["url"]).name for t in listed.values()}
    for f in out.glob(f"{Z}-*.json"):
        if f.name not in keep: f.unlink()                    # replaced versions of tiles
    print(f"built in {time.time()-t:.0f} s;", len(listed), "tiles in the region,", sum(t["bytes"] for t in listed.values())//1000, "kB"); print(json.dumps(total, indent=1))

if __name__ == "__main__": main()
