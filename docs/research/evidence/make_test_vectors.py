"""Generates docs/specifications/examples/coordinate-test-vectors.json.

Evidence for the inception phase, not production code. Standard library only.
"""
import contextlib, io, json, math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
with contextlib.redirect_stdout(io.StringIO()):
    from projection_check import api, ecef, enu, tm

REGION = (59.91, 10.75, 0.0)  # latitude, longitude, ellipsoidal height


def tile(lat, lon, zoom=15):
    n = 2 ** zoom
    x = int((lon + 180) / 360 * n)
    y = int((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n)
    return f"{zoom}/{x}/{y}"


def basis(lat, lon):
    p, l = math.radians(lat), math.radians(lon)
    return ((-math.sin(l), math.cos(l), 0),
            (-math.sin(p) * math.cos(l), -math.sin(p) * math.sin(l), math.cos(p)),
            (math.cos(p) * math.cos(l), math.cos(p) * math.sin(l), math.sin(p)))


def place(anchor, heading, local):
    """Model-local metres (x right, y forward, z up) to region ENU metres."""
    h = math.radians(heading)
    e = local[0] * math.cos(h) + local[1] * math.sin(h)
    n = -local[0] * math.sin(h) + local[1] * math.cos(h)
    b, o, r = basis(*anchor[:2]), ecef(*anchor), ecef(*REGION)
    d = [o[i] + e * b[0][i] + n * b[1][i] + local[2] * b[2][i] - r[i] for i in range(3)]
    return [sum(d[i] * axis[i] for i in range(3)) for axis in basis(*REGION[:2])]


vectors = []
for name, lat, lon, nn2000, heading in (
        ("near region origin", 59.9100, 10.7500, 5.0, 0.0),
        ("east-facing", 59.9075, 10.7528, 2.0, 90.0),
        ("rotated, higher ground", 59.9230, 10.7590, 20.0, 28.4),
        ("15 km away, curvature visible", 59.9640, 10.5000, 300.0, 200.0)):
    geoid = api(lat, lon, 5942, 4937)[2]
    anchor = (lat, lon, nn2000 + geoid)
    easting, northing = tm(lat, lon, 9)
    point = place(anchor, heading, (10.0, 20.0, 5.0))
    vectors.append({
        "name": name,
        "input": {"lon": lon, "lat": lat, "heightNN2000": nn2000, "headingDeg": heading, "modelPoint": [10.0, 20.0, 5.0]},
        "expected": {
            "utm32": [round(easting, 4), round(northing, 4)],
            "geoidHeight": round(geoid, 4),
            "tile": tile(lat, lon),
            "regionEnu": [round(v, 4) for v in point],
            "gltf": [round(point[0], 4), round(point[2], 4), round(-point[1], 4)],
            "unityImported": [round(-point[0], 4), round(point[2], 4), round(-point[1], 4)],
            "unityAfterRootRotation": [round(point[0], 4), round(point[2], 4), round(point[1], 4)]}})
out = pathlib.Path(__file__).parents[2] / "specifications/examples/coordinate-test-vectors.json"
out.write_text(json.dumps({
    "note": "Synthetic points, not real buildings. Tolerance 1 mm.",
    "regionOrigin": {"lon": REGION[1], "lat": REGION[0], "ellipsoidalHeight": REGION[2]},
    "heightTransformation": "EPSG:5942 to EPSG:4937 as returned by Kartverket on 2026-12-30",
    "vectors": vectors}, indent=2) + "\n", encoding="utf-8")
print(out.read_text())
