# Røa demo: results

> The first version below covered one block of 2 × 2 km. The [tiled version](#tiled-version) replaces it.

Built and measured 2026-12-30. **[Open the demo](https://virtualnorway.github.io/VirtualNorway/)** · [Code](../../demo/README.md) · [Data](https://github.com/VirtualNorway/Oslo)

A quick experiment requested by the owner: walk around Røa and Hovseter using map data only. It gives early evidence for [POC 01, 04 and 05](../roadmap/proof-of-concepts.md), but completes none of them.

## Method

2 × 2 km around 59.9489 N, 10.6470 E. Outlines from Microsoft, heights from Kartverket DTM1 and DOM1, building type and number from Kartverket's building points, roads from NVDB. Sources and licences are listed in the [Oslo repository](https://github.com/VirtualNorway/Oslo#sources).

## Measurements [M]

| What | Result |
|---|---|
| Outlines in, buildings out | 3,062 in, 2,831 out |
| Dropped | 126 with nothing standing there in the height data, 97 too small, 8 too low |
| Buildings matched to the register | 2,560 of 2,831 (90%) |
| Register points covered by an outline | 3,448 of 4,205 (**82%**) |
| Buildings given a pitched roof | 1,371 |
| Trees found in the height data | 13,953 |
| Download | About 0.56 MB of data and 0.15 MB of code, compressed |
| Frame rate | 60 per second on one desktop computer at 1280 × 800, with 0.9–1.4 million triangles |
| Walking into walls | 2,829 automatic runs at 944 buildings; none ended inside a building |
| Data build | 28 s from downloaded files |

## Tiled version

Built and measured 2026-12-30, so that the area can grow. The viewer loads the tiles near the visitor and releases those left behind.

| What | Result [M] |
|---|---|
| Area | 43 tiles of about 611 m, 16 km², from Bogstad to Makrellbekken |
| Buildings | 7,414, of which 6,671 (90%) matched to the register and 3,344 with a pitched roof |
| Register points covered by an outline | 8,892 of 10,956 (81%) |
| Trees | 60,962 |
| Size | 5.8 MB in Git; about 2.1 MB in all to download, 54 kB for a typical tile |
| Loaded at a time | Everything within 2 km (1 km on phones), at most 41 tiles seen |
| Frame rate | 60 per second on one desktop computer with 1.7–2.6 million triangles; slowest frame 34 ms while flying 1.8 km at full speed |
| Jump to another place | About 0.1 s from a local server |
| Memory | No growth after eight jumps back and forth |
| Joins between tiles | 72 shared edges identical in the data; 2 mm or less in the viewer |
| Walking into walls | 4,195 runs, none ended inside a building |
| Python and browser projections | Agree within 0.00001 mm |
| Build | 13 s after downloading; about 2 minutes to download |

**Adding one tile** took 3 s, changed no other tile, and matched its neighbour's edge exactly.

### What it taught us

- **The municipal border matters.** 260 of the 2,831 buildings in the first version were in Bærum. Buildings, trees and roads are now cut at Kartverket's border. Terrain covers whole tiles.
- **Kartverket's height service fails when asked for several files at once** and for very large files. One tile at a time takes about a second.
- **All of Oslo in this format** would be roughly 1,300 tiles and 60 MB to download in total **[A]**, scaled from this area. Every rebuild adds changed tiles to Git history, so the data should leave Git before that.

## What it suggests

- The permissive sources give a recognisable suburb without OpenStreetMap. This supports [ADR-0012](../decisions/ADR-0012-baseline-footprints.md) for detached houses. It says nothing about closed city blocks.
- About one in five register points has no outline. Garages and sheds may explain part of this **[H]**.
- One region can be published and read from another address without shared keys, as [ADR-0015](../decisions/ADR-0015-repository.md) assumes.
- GitHub Pages addresses distinguish upper and lower case: `/Oslo/` works, `/oslo/` gives 404.

## Not tested

- Outline accuracy and roof types against reality. Nobody has compared the result with the place.
- Real phones. Only a phone-sized window with touch detection was tried.
- Other browsers, slow networks and weak computers.

## Where it differs from the design

| Design | Demo |
|---|---|
| Permanent building IDs | None. Register numbers are shown as information only |
| Manifest, tiles and GLB | Tiles use the planned [zoom 15 grid](../decisions/ADR-0013-spatial-partitioning.md), but in a simple own JSON format instead of GLB |
| [East-north-up frame](../specifications/coordinate-systems.md) with Earth curvature | One flat transverse Mercator frame with the same origin. True to scale within 1:200,000 inside 20 km, heights in NN2000, no curvature |
| No generated files in Git | Generated tiles are committed in `Oslo` (5.8 MB for 43 tiles), for this test only |
| Isolated build and checks | None needed yet; no contributed files are opened |
| Publishing through [ADR-0003](../decisions/ADR-0003-github-pages.md) once accepted | Published on GitHub Pages at the owner's request; the record is still Proposed |
