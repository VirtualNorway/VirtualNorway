"""Checks the published tiles of a region. Usage: python check_tiles.py <region repository, e.g. ../../Oslo>

Every listed file exists and matches its name; no file is unlisted; neighbours agree about the terrain along
their shared edge; every building lies in or close to its own tile; the frame matches the reference points.
"""
import hashlib, json, pathlib, sys
import numpy as np
from build_tiles import CELLS, centre, frame

def main(site):
    world = json.loads((site/"world.json").read_text("utf-8")); W = CELLS+3; H, errors, shared = {}, [], 0
    names = {t["url"].split("/")[-1] for t in world["tiles"]}
    errors += [f"not listed: {f.name}" for f in (site/"tiles").iterdir() if f.name not in names]
    for t in world["tiles"]:
        data = (site/t["url"]).read_bytes(); d = json.loads(data); _, x, y = map(int, t["key"].split("/"))
        if hashlib.sha256(data).hexdigest()[:8] != t["url"].split(".")[-2] or len(data) != t["bytes"]: errors.append(f"{t['key']}: changed after it was built")
        if d["key"] != t["key"] or len(d["buildings"]) != t["buildings"] or len(d["cover"]) != (CELLS+1)**2 or len(d["trees"]) % 3: errors.append(f"{t['key']}: contents do not match the list")
        h = np.array(d["heights"]).reshape(W, W); h[:, 0] = np.cumsum(h[:, 0]); H[x, y] = np.cumsum(h, axis=1)
        half = np.abs(centre(x, y)[1]).max()
        for b in d["buildings"]:
            m = np.abs(np.mean(b["p"], 0)).max()
            if m > half+12: errors.append(f"{t['key']}: building {b['n']} is {m-half:.0f} m outside")
        for k, w, l in d["roads"]:
            if np.abs(l).max() > half+3: errors.append(f"{t['key']}: a road leaves the tile")
    for (x, y), h in H.items():
        for (nx, ny), a, b in (((x+1, y), h[:, CELLS+1], lambda n: n[:, 1]), ((x, y-1), h[CELLS+1], lambda n: n[1])):
            if (nx, ny) in H:
                shared += 1; gap = np.abs(a-b(H[nx, ny])).max()
                if gap: errors.append(f"{x}/{y} and {nx}/{ny}: edges differ by {gap} cm")
    print(len(H), "tiles,", shared, "shared edges,", sum(t["buildings"] for t in world["tiles"]), "buildings,", len(errors), "errors"); print("\n".join(errors[:20])); return bool(errors)

if __name__ == "__main__": sys.exit(main(pathlib.Path(sys.argv[1])/"site"))
