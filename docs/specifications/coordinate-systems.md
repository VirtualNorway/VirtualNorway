# Coordinate systems and placement

Status: **Proposed** ([ADR-0011](../decisions/ADR-0011-coordinates.md)). Evidence: [geospatial standards](../research/geospatial-standards.md).

## The rule in one paragraph

Model every building in real metres around its own origin. Store where it stands separately, as longitude, latitude, height and heading. Convert to local east-north-up frames once, in 64-bit, in the build. Coordinates with large values never reach a mesh, a `.blend` file or the GPU.

## Frame per purpose

| Purpose | System | Notes |
|---|---|---|
| Data ingestion | As delivered (typically EPSG:25832 or 25833 with NN2000) | Record horizontal and vertical EPSG code per dataset |
| Stored placement | ETRS89 longitude/latitude, EPSG:4258, plus height with its own EPSG code | No zone boundary anywhere in Norway |
| Building model | Local metres, origin at the anchor | See below |
| Tile and terrain | East-north-up (ENU) frame at the tile centre | True metres, true north |
| Viewer world | ENU frame at the region origin; Oslo: 10.75° E, 59.91° N, ellipsoidal height 0 | Tile transforms are 64-bit matrices |
| Unity world | Same region frame, or any anchor the user picks | See axis table |
| External exchange | GeoJSON (WGS84 lon/lat), later 3D Tiles (ECEF) | ETRS89 is treated as WGS84; this convention is documented, about 0.9 m |

**Why not UTM as the world frame?** In Oslo, UTM grid north is 1.5° off true north and lengths are 0.03% short. Kirkenes in zone 33 is 14° and 0.4% off. ENU frames have neither problem, and they match how 3D Tiles places content.

**Why handle curvature already?** Placing tiles through ECEF costs nothing extra in the build and removes a 10 m height error at 11 km. The pilot would work without it; whole-Oslo would need a rewrite.

## Building model frame

| Item | Convention |
|---|---|
| Unit | 1 Blender unit = 1 metre, scale 1.0, transforms applied |
| Up | +Z |
| Forward | +Y points away from the main facade; the **main facade faces −Y**, so Blender's Front view shows it |
| Origin, horizontal | The anchor: chosen once near the footprint centre, then frozen |
| Origin, vertical | Z = 0 is the lowest ground level along the footprint |
| Below ground | Walls continue at least 1 m below Z = 0 so slopes never show gaps |
| Heading | Degrees clockwise from true north to the model's +Y axis, 0 ≤ h < 360 |

The anchor does **not** move when a footprint is corrected. Otherwise every correction would shift the hand-made model. Contributors normally never touch these numbers: the starter file already contains the correctly rotated footprint.

```json
"placement": {
  "lon": 10.7528,
  "lat": 59.9075,
  "horizontalCrs": "EPSG:4258",
  "height": 2.0,
  "verticalCrs": "EPSG:5941",
  "headingDeg": 90.0
}
```

| Value | Stored precision | Meaning |
|---|---|---|
| `lon`, `lat` | 8 decimals | About 1 mm |
| `height` | 2 decimals | 1 cm |
| `headingDeg` | 2 decimals | 1.7 cm at 100 m |

Heights use `EPSG:5941` or `EPSG:11394`, whichever the source was delivered in. The build converts either to ellipsoidal height with the matching Kartverket grid.

## Axis conversion

Measured with Blender 5.3.1; Unity column derived from importer source code and **not yet tested in Unity** (POC 08). Details: [Blender](../research/blender.md), [Unity](../research/unity.md).

| Direction | Blender | glTF / Three.js | Unity as imported | Unity after 180° root rotation |
|---|---|---|---|---|
| East (at heading 0) | +X | +X | −X | +X |
| North (at heading 0) | +Y | −Z | −Z | +Z |
| Up | +Z | +Y | +Y | +Y |

- Blender's glTF exporter performs the first conversion (`+Y up`, the default). Never rotate a model by hand to compensate.
- A model with heading *h* gets a rotation of −*h* degrees around up, in both Blender (Z) and glTF (Y).
- Unity: rotate one common world root by 180° around Y. Never rotate individual buildings.

## Conversion chain

```mermaid
flowchart LR
  A["Model point<br/>x, y, z metres"] --> B["Rotate by heading<br/>building ENU"]
  P["lon, lat, height, vertical CRS"] --> G["Add geoid height<br/>ellipsoidal height"]
  G --> E["ECEF anchor + ENU axes"]
  B --> E
  E --> R["Region ENU<br/>64-bit"]
  R --> W["glTF axes<br/>(E, U, −N)"]
  W --> T["Three.js"]
  W --> U["Unity, root rotated 180°"]
```

## Spatial tiles

Tiles use the standard Web Mercator quadtree key `zoom/x/y` at **zoom 15**, about 611 m wide in Oslo. The key is only an address for a square of ground; no geometry is stored in Web Mercator.

| Alternative | Why not |
|---|---|
| 1 km squares in UTM 32 | Breaks at zone borders; no built-in hierarchy |
| 1 km squares in UTM 33 nationwide | Heavily distorted in the far north; no hierarchy |
| Neighbourhoods or municipalities | Boundaries change; sizes vary enormously |

A building belongs to the tile containing its anchor, even if it extends across the border. Long objects such as bridges carry their own bounding volume and are listed in every tile they touch, but stored once. Terrain tiles share identical edge vertices so no seams appear.

## Automated tests

1. **Fixed vectors.** Every implementation (Python, TypeScript, C#) reproduces [`coordinate-test-vectors.json`](examples/coordinate-test-vectors.json) within 1 mm.
2. **External reference.** A scheduled job compares the vectors with Kartverket's service. It warns, never blocks, so an outage cannot stop contributions.
3. **Asymmetric reference model.** An L-shaped block with one arm marked east and one north is exported, loaded in Three.js and Unity, and its corners compared. Symmetric test cubes hide mirrored axes.
4. **Round trip.** Placement → region frame → placement returns the input within 1 mm and 0.01°.
5. **Footprint check.** Model outline at Z = 0 against source footprint, part of [validation](validation.md).
6. **Drift.** Vectors include a point about 15 km from the origin, where flat-Earth shortcuts fail.
