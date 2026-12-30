"""Turns recipes for simplified buildings into boxes that the viewer can draw.

A recipe describes a building the way a person would: floors, windows, balconies and entrances on each side.
See `recipes/` in a region's repository. The builder calls `load`; the result is also useful on its own.

A box is [colour, u0, u1, v0, v1, z0, z1, times, step, z1b]. u, v and z are metres along, across and above the ground
height. The box is repeated `times` upwards, one `step` apart. z1b is the top at u1 when the top slopes. The last
three may be missing.
"""
import json, math

def expand(b, ground, colours, openings):
    """boxes for one building; ground is the height that z is counted from"""
    names = list(colours); C = {k: i for i, k in enumerate(names)}; out = []
    u0, u1 = b["u"]; v0, v1 = b["v"]; n, h, depth = b["floors"], b["floor"], b["depth"]; roof = b["top"]-ground; first = roof-b["parapet"]-n*h
    def box(c, *r, times=1, step=0., slope=None):
        r = [round(x, 2) for x in r]; r = [C[c], *sorted(r[:2]), *sorted(r[2:4]), *sorted(r[4:6])]
        if times > 1 or slope is not None: r += [times, round(step, 2)]
        if slope is not None: r += [round(slope, 2)]
        out.append(r)
    def side(name):
        """a function that draws on one side: from a to b along it, from o0 to o1 outwards"""
        def put(c, a, b_, o0, o1, z0, z1, **k):
            if name == "west": box(c, a, b_, v0-o1, v0-o0, z0, z1, **k)
            elif name == "east": box(c, a, b_, v1+o0, v1+o1, z0, z1, **k)
            elif name == "south": box(c, u0-o1, u0-o0, a, b_, z0, z1, **k)
            else: box(c, u1+o0, u1+o1, a, b_, z0, z1, **k)
        return put
    def opening(put, kind, at, width=None, times=1, base=0.):
        o = openings[kind]; w = (width or o["w"])/2; z = first+o["z"]
        put("dark", at-w-.07, at+w+.07, base, base+.05, z-.07, z+o["h"]+.07, times=times, step=h)
        put(o.get("fill", "glass"), at-w, at+w, base, base+.09, z, z+o["h"], times=times, step=h)
        if (width or 0) > 2: [put("dark", x-.05, x+.05, base, base+.12, z, z+o["h"]) for x in (at-w+2*w*i/round(w*2/1.2) for i in range(1, round(w*2/1.2)))]
    # ground floor in brick, coping along the roof
    box("brick", u0-.04, u1+.04, v0-.04, v1+.04, b.get("bottom", -3.2)+first-1.5, first-.12)
    for r in ((u0-.06, u1+.06, v0-.06, v0+.2), (u0-.06, u1+.06, v1-.2, v1+.06), (u0-.06, u0+.2, v0, v1), (u1-.2, u1+.06, v0, v1)): box("dark", *r, roof-.12, roof+.1)
    for name in ("west", "east", "south", "north"):
        s = b.get(name, {}); put = side(name)
        for w in s.get("windows", []): opening(put, *w, times=n)
        for w in s.get("ground", []): opening(put, *w, base=.04)
        for a, c, d in s.get("canopies", []): put("dark", a, c, 0, d, first-.4, first-.13)
        for p in s.get("posts", []): put("wood", p-.08, p+.08, 0, s["canopies"][0][2]-.1, first-3.4, first-.4)
        for a, c in s.get("terraces", []): put("slab", a, c, 0, depth, first-.2, first); put("mint", a, c, depth, depth+.05, first-.2, first+.8); put("dark", a, c, depth, depth+.05, first+.98, first+1.03)
        for a, c, flats in s.get("balconies", []):
            f = dict(times=n, step=h); w = (c-a)/flats
            put("wood", a, c, 0, .04, first, first+h-.2, **f)
            put("slab", a, c, 0, depth, first-.2, first, **f)
            put("mint", a, c, depth, depth+.05, first-.2, first+.8, **f)
            put("dark", a, c, depth, depth+.05, first+.98, first+1.03, **f)
            put("mint", a, a+.05, 0, depth, first-.2, first+.8, **f); put("dark", a, a+.05, 0, depth, first+.98, first+1.03, **f)
            put("mint", c-.05, c, 0, depth, first-.2, first+h-.2, **f)                         # full-height screen on the north side
            put("dark", a-.1, c+.1, 0, depth+.4, first+n*h-.2, first+n*h+.05)                 # roof above the top balcony
            for i in range(1, flats): put("wood", a+w*i-.06, a+w*i+.06, 0, depth-.15, first, first+h-.2, **f)
            for i in range(flats):
                m = (lambda x: a+w*i+x) if i % 2 == 0 else (lambda x: a+w*(i+1)-x)            # neighbours are mirrored
                parts = [(.45, 2.8, .65, 2.25), (3.0, 3.9, .1, 2.2)]+([(4.7, 6.2, .95, 2.25)] if w > 6 else [])
                for p, q, z0, z1 in parts:
                    x, y = sorted((m(p), m(q))); put("dark", x-.06, y+.06, .04, .08, first+z0-.06, first+z1+.06, **f); put("glass", x, y, .04, .12, first+z0, first+z1, **f)
    for r in b.get("on_roof", []):
        if len(r) == 5: box("dark", *r[:4], roof, roof+r[4])
        else: box("wall", *r[:4], roof-.1, roof+r[4], slope=roof+r[5]); box("roof", r[0]-.1, r[1]+.1, r[2]-.1, r[3]+.1, roof+r[4], roof+r[4]+.12, slope=roof+r[5]+.12)
    if "stair" in b:                                                                          # outdoor spiral stair
        (cu, cv), R = b["stair"]["at"], b["stair"]["radius"]; z = first-2.9; turns = n+1
        box("door", cu-.08, cu+.08, cv-.08, cv+.08, z, first+n*h)
        for i in range(12):
            t = 2*math.pi*i/12; x, y = cu+math.cos(t)*R*.55, cv+math.sin(t)*R*.55
            box("door", x-.28, x+.28, y-.28, y+.28, z+h*i/12, z+h*i/12+.05, times=turns, step=h)
            x, y = cu+math.cos(t)*R, cv+math.sin(t)*R; box("door", x-.02, x+.02, y-.02, y+.02, z, first+n*h)
    return out

def load(folder):
    """every building in every recipe of a region, with the shared parts filled in"""
    for f in sorted(folder.glob("*.json")) if folder.exists() else []:
        r = json.loads(f.read_text("utf-8"))
        for b in r["buildings"]: yield {"colours": r["colours"], "openings": r["openings"], "status": r["status"], "note": f"{b['name']}. {r['note']}", **r.get("types", {}).get(b.get("type"), {}), **b}

def corners(b):
    """the body's corners in EPSG:25832, and its two directions"""
    a = math.radians(90-b["bearing"]); U, V = (math.cos(a), math.sin(a)), (math.sin(a), -math.cos(a)); (e, n), (u0, u1), (v0, v1) = b["origin"], b["u"], b["v"]
    return [(e+u*U[0]+v*V[0], n+u*U[1]+v*V[1]) for u, v in ((u0, v0), (u0, v1), (u1, v1), (u1, v0))], U, V
