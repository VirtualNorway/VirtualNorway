# Røa demo: results

> The first version below covered one block of 2 × 2 km. The [tiled version](#tiled-version) replaces it.

Built and measured 2026-12-30. **[Open the demo](https://virtualnorway.net/)** · [Code](../../demo/README.md) · [Data](https://github.com/VirtualNorway/Oslo)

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

## A building newer than the map data

Tested 2026-12-30 with the new Røa senter, which is being built on the corner of Vækerøveien and Griniveien. The map data still showed the demolished petrol station, merged with the existing centre.

| Fact | Value | Source |
|---|---|---|
| Highest roof edge | 164.5 m | Oslo kommune, case 2025/12376, approval of 8 October 2026 |
| Floors above ground | 4 | Zoning plan S-4110, field A6 |
| Distance to the middle of Vækerøveien and Griniveien | 17.4 m and 11.8 m | Approved site plan in the same case |
| Property boundary 12/445 | Outline to the north and east | Kartverket, CC BY 4.0 |
| Planned opening | Autumn 2027 | [Røa Senter](https://roasenter.no/byggenytt/) |

- **Result [M]:** length 29.3 m against about 29.1 m in the approved west elevation, width 30.4 m against about 29.5 m in the south elevation and about 29 m in the north. Street level differs by about 0.1 m.
- **Only a plain volume.** The design is recent and protected, so facades, materials and signs are left out ([copyright](../legal/copyright.md)). The drawings were used to check measurements, not copied, and are not stored here.
- **The existing centre in parts [M]:** the detected outline had joined three buildings and the petrol station into one lump with one roof height. It is now ten parts: outlines from Kartverket's property boundaries, which follow the walls here, and roof heights from the 1 m surface model. This took manual reading and does not scale to all of Oslo as it is.
- **Not shown:** the planned homes on top of the existing centre, and technical installations on the roof.
- **Unverified:** the municipality's case and map services state no licence for reuse. For Røa senter we use single figures from public decisions. For Huseby Park we use lines from an adopted plan, see [below](#a-planned-project). This belongs on the lawyer's list.
- **To do:** replace the volume when new height data covers the finished building.

## A planned project

Tested 2026-12-30 with Huseby Park, Gamle Hovsetervei 3, about 195 homes beside Hovseter T-bane. It is not built. The old boarding school on the site is to be demolished and is not shown.

| Fact | Value | Source |
|---|---|---|
| Zoning adopted | 18 November 2026, case 341/26 | Oslo bystyre, minutes on [eInnsyn](https://einnsyn.no/) |
| Building limits and height limits | Zoning map PBE-2025/06867-1, revised 11 June 2026 | Byrådssak 182/2026, attachment 8 |
| Highest permitted level | 148.5 to 157.1 m (NN2000) | Same map |
| Top metre only for technical installations, parapets and railings | Section 2.2 | Same case, zoning regulations |
| Sales, building start, handover | First quarter 2027, third quarter 2027, first quarter 2029 | [Developer's advertisement](https://www.finn.no/realestate/planned/ad.html?finnkode=393012968), changed 5 October 2026 |

- **Result [M]:** six buildings as twelve plain volumes, main roofs and lower edges apart. All 133 corners of the property boundaries on the zoning map match Kartverket's within 2.1 cm.
- **It shows the limit, not the design.** The volumes fill the building limits, so the finished buildings may be smaller. Roofs are drawn 1 m below the height limit.
- **Marked as planned:** pale blue, with the status in the information panel.
- **Copyright:** public decisions, and proposals published by public authorities, are without protection under [section 14 of the Copyright Act](https://lovdata.no/dokument/NL/lov/2018-06-15-40/). We read the adopted zoning map as such a decision **[A]**. The architect's illustrations are not covered by this and were not used.
- **Not shown:** the new park path, the rebuilt Stasjonsveien, and trees that will be felled or planted. The trees on the site are today's. The old villa in the north may be kept under the plan and stays in the demo.
- **To do:** replace the volumes when a building permit gives the real shape.

## A simplified model from a recipe

Tested 2026-12-30 with Setra borettslag, Hovseterveien 64, 66, 68, 82 and 84: 270 flats in five blocks, [built in 1975](http://www.brlkollektivet.no/wp-content/uploads/2017/03/Behovsanalyse-omr%C3%A5desatsning-Hovseter.pdf), with [new facades from 2019–21](https://setrabrl.no/projects/facade/). The recipe is in the Oslo repository: `recipes/setra-borettslag.json`.

| Part | Source | Certainty |
|---|---|---|
| Roof height, length, width, balcony stacks, lift houses | Kartverket DOM1 and DTM1 | **[M]** about 0.5 m sideways |
| Floor height 2.65 m | The value that gives the same ground floor height, 2.9–3.0 m, in all five blocks | **[A]** |
| Window and railing sizes | [Setra borettslag](https://setrabrl.no/projects/facade/windows/) | Stated for the common types, others estimated |
| Number and order of windows, colours, materials | Photos on the cooperative's website, used with the photographer's permission as reference. None is copied into the model | Positions within about 0.5 m **[A]** |
| East side and north end of number 84 | A [drone photo](#colours-from-drone-photos-and-røa-x) shows part of the east side; none shows the north end | Some windows guessed, blank end |
| North half of the east side of number 68 | Partly visible | Assumed to follow the south half |

| Check **[M]** | Result |
|---|---|
| Boxes for the five blocks | 4,415, stored as about 44 kB in one tile |
| Drawing time on the development computer | 16.7 ms a frame, with and without the models |
| Walking into the walls, 400 tries | 0 got inside |

The old outline had joined number 68 with the shop beside it, so number 68 carried the shop's building number. Both are now separate and have their own numbers.

**Rights.** The photographer's permission covers the photos, not the building design. [One popular article](https://www.erlik.no/pa-hovseter-vant-idealismen-over-bilismen/) says Rinnan og Tveten designed the Hovseter area; it does not name these blocks. Enerhaugen Arkitektkontor worked on [the new facades](https://setrabrl.no/projects/facade/). We read the blocks as ordinary functional buildings: a yellow case in the [copyright policy](../legal/copyright.md#6-conservative-policy-proposed-needs-owner-approval), which allows a simplified model after human review. That policy is itself only Proposed. The owner approved publishing the model on 2026-12-30. The architects have not been asked.

## Colours from drone photos, and Røa X

Tested 2026-12-30 with about 25 drone photos from [setrabrl.no](https://setrabrl.no/), used with the photographer's permission as reference. None is copied into the map.

| What | Result |
|---|---|
| Buildings with real colours **[M]** | 63 detected buildings from the photos, listed in `colours.json` in the Oslo repository. Matched by register number, two of them by position |
| Stripes for windows and balconies | Colour and rhythm by eye, floor heights estimated **[A]**. They do not show the number of windows |
| Number 84 in Setra borettslag | Two tall windows added at the south end, and several guessed windows on the east side confirmed. The north end is still blank |
| New building at Hovseter school | The old outline was only a strip. Replaced by the whole shape from Kartverket's surface model |
| Drawing time **[M]** | 3.3 ms a frame with 30 tiles loaded, the same as the version before (the two windows differed in size) |
| Walking into the walls of Røa X and the school building **[M]** | 195 tries, 0 got inside |

**Røa X** has four apartment blocks, [finished in June 2026](https://www.bygg.no/files/2026/06/29/R%C3%B8a%20X.pdf). They were missing because the building outlines are older than the blocks. Kartverket's surface model already shows them, so outlines and roof heights are measured there **[M]**. The parts cover 88% of the measured area that is more than 6 m high on the plot. Expected error is about 1 m sideways **[A]**. The wall colour follows the article's description, light brick. The seller's drawings and illustrations were not used, so there are no facades. The old house that was moved back to the plot is missing, because it is not in the height data.

**Rights.** Colours and stripes on ordinary blocks and schools are a yellow case in the [copyright policy](../legal/copyright.md#6-conservative-policy-proposed-needs-owner-approval): a simplified look that needs human review before it is published. The owner approved publishing it on 2026-12-30. The architects have not been asked.

## A planned tunnel

Tested 2026-12-30 with the road tunnel planned under Røa. **The route is not decided.** The municipality proposed a [planning programme](https://www.oslo.kommune.no/slik-bygger-vi-oslo/forprosjekt-roatunnel/) on 13 November 2026 with seven alternatives, A to G, one of them without a tunnel. Comments are open until 4 January 2027.

| Shown | Source | Certainty |
|---|---|---|
| Alternatives A (from Røatoppen, about 840 m) and B (from Ekraveien, about 590 m) | The two with the eastern opening the city government prefers, north of Sørkedalsveien | Stated in the programme |
| Openings and the new road beside them | The municipality's drawings from 24–25 November 2026, placed with 56 of Kartverket's address points | **[M]** average error 0.2–0.8 m |
| Line between the openings | A small overview map | **[A]** 5–10 m sideways |
| Length of the drawn lines | 795 m and 575 m, against about 840 m and 590 m in the programme | **[M]** |

- **Not shown:** depth, slopes, roundabouts, changes to other roads, buildings that may have to go, and alternatives C to G.
- **Markers:** the pale blue boxes only mark the openings. They are not a design.
- **Copyright:** we read the programme and its drawings as proposals published by a public authority, without protection under [section 14 of the Copyright Act](https://lovdata.no/dokument/NL/lov/2018-06-15-40/) **[A]**. The background map in the drawings credits OpenStreetMap and others. Only the tunnel and the new road were traced, never the background.
- **To do:** update the lines when the city chooses a route. A draft zoning plan is expected in spring 2028.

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
