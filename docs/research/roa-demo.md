# Røa demo: results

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
| Manifest, tiles and GLB | One area in a simple own format |
| No generated files in Git | About 1.1 MB of generated data is committed in `Oslo`, for this test only |
| Isolated build and checks | None needed yet; no contributed files are opened |
| Publishing through [ADR-0003](../decisions/ADR-0003-github-pages.md) once accepted | Published on GitHub Pages at the owner's request; the record is still Proposed |
