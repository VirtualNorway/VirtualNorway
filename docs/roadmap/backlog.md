# Backlog

Status: **Proposed**. Stories refer to [requirements](../requirements/functional-requirements.md). **GF** marks good first tasks for new contributors.

## First ten engineering tasks

| # | Task | Done when | Hours |
|---|---|---|---|
| 1 | Create the skeleton of `VirtualNorway`, for shared code only: folders, `.gitattributes`, `.gitignore`, licence files after approval, schemas moved to `schemas/` with tests | Schema tests run in CI and on Windows | 3–4 |
| 2 | Write `tools/kit/export.py` and reference models (L-shape, box building, five broken files) | One command makes `canonical.glb` | 4–6 |
| 3 | Run it in a container without network; compare hashes Windows/Linux | POC 07 report | 4–6 |
| 4 | Implement coordinate conversion in Python and TypeScript against shared vectors | Both pass within 1 mm | 4–5 |
| 5 | Minimal viewer: manifest, tile index, terrain placeholder, fly camera, selection | Synthetic world runs locally | 8–10 |
| 6 | Import the L-shape into Unity and measure | POC 08 report | 3–4 |
| 7 | Data script for the two pilot tiles with checksums and licence snapshots | Rerun gives identical inputs | 6–8 |
| 8 | Footprint comparison | POC 01 report; ADR-0012 decided | 6–8 |
| 9 | Terrain mesh builder | POC 04 report | 8–12 |
| 10 | Photograph and model one apartment building three ways | POC 06 report | 15–25 |

Tasks 1–6 need no Oslo data and no legal answers, so work can begin while questions are out.

The [Røa demo](../research/roa-demo.md) is a separate experiment and does not complete any of these tasks.

**The `Oslo` repository exists since 2026-12-30** ([layout](../architecture/repository.md#municipality-repository)). Permanent IDs and real models are committed only there. Tasks 7–9 keep their code in `VirtualNorway` and their downloads outside Git.

## Epics and stories

### E1 Viewer
| Story | Req. | Stage |
|---|---|---|
| As a visitor I fly over the area so that I can explore it | VIEW-01, 02 | POC |
| As a visitor I click a building and see what it is and who made it | VIEW-04, 05 | MVP |
| As a visitor I copy a link that shows my friend the same view | VIEW-07 | MVP |
| As a visitor on a phone I see something useful within five seconds | VIEW-08 | MVP |
| As a visitor I walk down the street | VIEW-11 | R1 |
| As a resident I search for my address | VIEW-10 | R1 |
| As a keyboard user I find and read about every building | VIEW-15 | R1 |
| As a developer I read frame time and memory **GF** | VIEW-16 | POC |

### E2 World data
| Story | Req. | Stage |
|---|---|---|
| As a maintainer I rebuild terrain and baseline with one command | DATA-01, 02 | POC |
| As a maintainer I reimport data without changing any ID | DATA-03 | MVP |
| As a visitor I see trees and streets | DATA-06 | R1 |
| As a contributor I label roof types for test data **GF** | DATA-02 | POC |

### E3 Modelling kit
| Story | Req. | Stage |
|---|---|---|
| As an artist I open a starter file with the right outline and height | CON-01 | MVP |
| As an artist I press "Check" and understand what to fix | CON-02 | MVP |
| As an artist I see my model in the world | CON-03 | MVP |
| As a contributor I describe a building in a recipe | REUSE-01 | R1 |
| As an artist I add one window type to the library **GF** | – | R1 |

### E4 Contribution and review
| Story | Req. | Stage |
|---|---|---|
| As a reviewer I judge a pull request without opening Blender | CON-05 | MVP |
| As a contributor I claim a building | CON-04 | R1 |
| As a resident I report a wrong roof | CON-07 | MVP |
| As a historian I add a construction year with its source **GF** | CON-08 | R1 |
| As a maintainer I revert a building | CON-11 | R1 |

### E5 Publishing and security
| Story | Req. | Stage |
|---|---|---|
| As a maintainer I know contributed files cannot reach secrets | NFR-SEC-01 | MVP |
| As a maintainer I publish by merging | DATA-07 | MVP |
| As a rights holder I get an item hidden quickly | NFR-LEGAL-02 | R1 |

### E6 Building pages
| Story | Req. | Stage |
|---|---|---|
| As a contributor I share a permanent page for my building | PAGE-01, 02 | MVP, R1 |
| As a visitor I see how certain each fact is | PAGE-04 | R1 |
| As a translator I improve the Norwegian interface text **GF** | PAGE-08 | R1 |

### E7 AI contribution
| Story | Req. | Stage |
|---|---|---|
| As an AI user I give one prompt and approve two checkpoints | CON-09 | MVP |
| As a maintainer I compare agents on a fixed set | – | R1 |

### E8 Unity
| Story | Req. | Stage |
|---|---|---|
| As a Unity developer I import a building at the right size | REUSE-02 | POC |
| As a Unity developer I place many buildings with credits | REUSE-03 | MT |

### E9 Community
| Story | Req. | Stage |
|---|---|---|
| As a newcomer I find a ten-minute task | CON-06 | R1 |
| As a contributor I see my name on the building and page | CON-10 | MVP |
| As an owner I know someone else can keep the project alive | NFR-LONG-02 | R1 |

## Ten-minute tasks for newcomers

Confirm storeys and window bays from the street; choose roof type for a building; confirm main wall colour; add an architect with source; photograph a facade under an open licence; check a rights status; translate a label; report where the guide was unclear.
