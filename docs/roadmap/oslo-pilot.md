# Oslo pilot

Status: **area accepted** by the owner 2026-12-30 ([ADR-0027](../decisions/ADR-0027-pilot.md)). Content, targets and order of work below are still a proposal.

> **2026-12-30:** the owner started with a test at Røa, now [published](https://virtualnorway.github.io/VirtualNorway/) ([results](../research/roa-demo.md)). Røa stays as the map-data demo. This plan is for the first detailed buildings.

## Area: Birkelunden, Grünerløkka

A park with a church, a school and closed blocks of 1890s apartment buildings. In 2006 it became the first urban cultural environment protected as a whole in Norway: [15 blocks, 139 apartment buildings, Paulus Church, Grünerløkka school and the park](https://snl.no/Birkelunden).

| Part | Content | Size |
|---|---|---|
| **Core** | Park, church, school, blocks facing the park | About 40–60 buildings **[A]** |
| **Full pilot** | All 15 protected blocks | 139 apartment buildings and outbuildings |
| **Surroundings** | Baseline only | Tiles `15/17363/9528` and `15/17363/9529`, about 0.37 km² each |

### Why here

| Criterion | Finding |
|---|---|
| Legal clarity | Landmarks out of copyright: the church by Henrik Bull ([died 1953](https://snl.no/Henrik_Bull)), the school by Henrik Nissen ([died 1915](https://snl.no/Henrik_Nissen)). Apartment buildings date mainly from the 1890s, so most architects died long ago; each still needs a check |
| Procedural reuse | Of 204 mapped structures in our sample rectangle, 72 have five storeys and 61 have four. One recipe type covers most of them |
| Data | Terrain and surface models resolved a [pitched roof on a nearby block](../research/norwegian-open-data.md#4-dom1-shows-roof-shape-at-least-on-a-sampled-block) |
| Terrain | Gentle slope: 29.5–31.9 m over about 230 m at four sampled points |
| Reference access | Every street facade can be photographed from public ground, on foot, in an hour or two |
| Visual | Church tower, tree-filled park, tram street, coloured facades. Works at walking height, where baseline-only projects are weakest |
| Community | Hundreds of households live inside it. People recognise their own home |
| Sensitivity | No military, government or critical infrastructure noted. To be confirmed before publishing |

### What speaks against it

- Less famous than the Opera House. The first screenshot will impress locals more than tourists.
- Closed blocks with shared walls are hard for automatic footprints. That makes it an honest test, but baseline quality may disappoint.
- Courtyard facades are not visible from the street and will be marked as assumed.
- Trees hide roofs and lower facades in the surface model and in photos.

## Alternatives

Scores 1 (poor) to 5 (good) are our judgement; legal and data comments are from research.

| Area | Legal | Reuse | Visual impact | Data | Diversity | Verdict |
|---|---|---|---|---|---|---|
| **Birkelunden** | 5 | 5 | 4 | 4 | 3 | **Pilot** |
| Kvadraturen | 4 | 2 | 4 | 4 | 5 | Second area. Best tagged in OpenStreetMap, which we cannot use for geometry; borders Akershus Fortress, a military site |
| Sofienberg | 4 | 5 | 2 | 4 | 2 | Easiest buildings, weaker landmark; natural extension |
| Frogner | 4 | 3 | 4 | 4 | 3 | Rich ornament; after the component library matures |
| Karl Johans gate | 3 | 2 | 5 | 4 | 4 | Many monuments, artworks and sensitive buildings |
| Oslo Opera House | 1 | 1 | 5 | 4 | 1 | Modern protected architecture; needs Snøhetta's permission |
| Bjørvika, Barcode | 1 | 1 | 5 | 4 | 3 | Same problem for every tower |
| Oslo Central Station | 2 | 1 | 3 | 4 | 2 | Sensitive transport hub, complex |
| Aker Brygge | 2 | 2 | 4 | 4 | 3 | Mostly modern architecture |
| Post-war housing, e.g. Lambertseter | 3 | 5 | 1 | 4 | 1 | Good technical test, little appeal |

**What about the Opera House?** Ask Snøhetta for written permission now, in parallel. A yes gives a spectacular second release and a precedent. The pilot must not depend on it.

## The first experience

The visitor starts at treetop height over the park in low afternoon sun, church tower ahead, the tram street running past. After three seconds the camera is theirs. Three buildings carry a small marker: the church, one detailed apartment building, and one plain volume with the text "This building needs you".

## Content of the first public version

| Item | Amount |
|---|---|
| Real terrain and coordinates | Both tiles |
| Baseline buildings | All in both tiles |
| Recipe buildings | At least 10 |
| Hand-modelled buildings | 1 apartment building first, then the church |
| Environment | Park, trees, street surfaces, tram tracks, sky |
| Functions | Fly, orbit, select, panel, share, download, credits |

The church comes second on purpose. A tower, buttresses and brick detail take many times the work of an apartment building, and the full contribution cycle must be proven first.

## Success criteria

| # | Criterion | Target |
|---|---|---|
| 1 | Baseline covers all apartment buildings | 95% plausible in visual review |
| 2 | Position error of detailed buildings | ≤ 0.5 m against reference |
| 3 | Mid-range laptop and phone | 60 and 30 fps on the benchmark path **[H]** |
| 4 | First useful view | ≤ 5 s and ≤ 10 MB at 20 Mbit/s **[H]** |
| 5 | Merge to live | ≤ 15 minutes |
| 6 | Same GLB in Unity | Correct size and direction |
| 7 | Outsider completes a building with documentation only | At least 1, target 3 |
| 8 | Review time per recipe building | ≤ 20 minutes |
| 9 | Recurring platform cost | NOK 0 |

**Stop signal:** if nobody outside the project contributes within three months of a promoted launch, freeze community tooling. Continue as a smaller curated project, or stop.

## Before starting

1. Photograph the core from public ground: early morning, few people, even light. Mark reference lengths.
2. Check rights for the first ten buildings.
3. Ask Kartverket about footprints for the two tiles ([open questions](../analysis/decisions-and-open-questions.md)).
