# Norwegian open data: can a baseline 3D Oslo be generated?

Research date: 2026-12-30. Unmarked statements are sourced or were measured by us on that date. **[A]** assumption, **[H]** hypothesis needing an experiment, **Unverified** could not be checked. This is not legal advice.

Companions: [dataset-catalogue.md](dataset-catalogue.md) (facts per dataset), [dataset-licensing-matrix.md](dataset-licensing-matrix.md) (what each licence allows).

> **Reconciled 2026-12-30.** Three recommendations below were changed after comparison with the legal research: OpenStreetMap is **not** used for the published building layer ([ADR-0012](../decisions/ADR-0012-baseline-footprints.md)); the pilot is Birkelunden, not Kvadraturen ([ADR-0027](../decisions/ADR-0027-pilot.md)); the building number is a match key, not the permanent ID ([ADR-0014](../decisions/ADR-0014-identity.md)). Later check: Microsoft's index lists the Oslo tile (quadkey 120021311, 20 MB, dated 2026-02-23); quality is untested.

## Answer

**Terrain and building volumes: yes. Simple roofs: probably [H]. Everything under CC BY 4.0: only if we solve footprints.**

| Layer | Source | Licence | Verdict |
|---|---|---|---|
| Terrain, 1 m | Kartverket DTM1 | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/fd96e6c3-eff6-437c-8fd6-e7c4718b1bf8) | Ready |
| Building and roof heights, 1 m | Kartverket DOM1 (surface model) | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/35e66707-942c-4aa2-9945-d769c2aeba35) | Ready |
| Building identity, type, status | Matrikkelen Bygningspunkt (points) | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/24d7e9d1-87f6-45a0-b38e-3447f8d7f9a1) | Ready |
| **Footprints** | OpenStreetMap | [ODbL](https://osmfoundation.org/wiki/Community_Guidelines/Produced_Work_-_Guideline) | Good data, share-alike licence |
| Footprints, alternative | Microsoft building footprints | [CDLA Permissive 2.0](https://github.com/microsoft/GlobalMLBuildingFootprints) | Permissive; quality in Oslo Unverified |
| Roads | NVDB Vegnett Pluss | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/97e6a869-8dd4-4379-bf39-f7d7dbf94863) | Ready |
| Facade textures | None suitable in bulk | - | Gap |

The professional source, FKB-Bygning, is closed to us. No open 3D building dataset for Oslo or for Norway as a whole was found.

## Decisive findings

### 1. FKB-Bygning is not open

- Access is restricted to Norge digitalt parties; private actors must buy it through a reseller ([metadata](https://kartkatalog.geonorge.no/api/getdata/8b4304ea-4fb0-479c-a24d-fa225e2c6e97)). The abstract calls FKB data "open", but its access and licence fields say otherwise.
- It holds roof lines (such as ridges) and top heights in 2.5D, with 0.2-0.5 m accuracy ([product sheet](https://dokument.geonorge.no/produktark/fkb-bygning/2025-01-07/fkb-bygning.pdf)). It would be the ideal source.
- N5, N20, FKB-AR5 and FKB-Grønnstruktur carry the same restriction.
- Price for our use: Unverified. In 2018 an OSM contributor put the N20 building layer at [about NOK 40,000 for all Norway](https://community.openstreetmap.org/t/tillatelse-til-a-bruke-norge-i-bilder/82988). Buying data would not by itself give a right to redistribute it [A].

### 2. The open footprint product has been withdrawn

- Kartverket published building polygons as open INSPIRE data from 2020, and OSM [imported them](https://wiki.openstreetmap.org/wiki/Import/Catalogue/Norway_Building_Import) under CC BY 4.0 plus explicit permission.
- On 2026-12-30 the original service returned "unknown application" and its catalogue entry returned 404. A replacement calls itself a ["limited dataset for test purpose"](https://wfs.geonorge.no/skwms1/wfs.inspire-bu-core2d_limited?service=WFS&request=GetCapabilities): 36,280 buildings nationally, none in central Oslo.
- Reason and date of withdrawal: Unverified.

### 3. Oslo's dense laser data is restricted; coarser versions are open

Høydedata's web client shows anonymous users only projects with `TILGANG = 1`, and its help text says a Norge digitalt login unlocks datasets not uploaded as open ([hoydedata.no](https://hoydedata.no/LaserInnsyn2/)). The project list for three points in central Oslo ([service](https://hoydedata.no/arcgis/rest/services/Prosjekt_DOM/ImageServer)):

| Project | Year | Points/m² | Grid | Access |
|---|---|---|---|---|
| Oslo byggesone 2025 30pkt | 2025 | 30 | 0.25 m | **Restricted** |
| Oslo 10pkt 2024 | 2024 | 10 | 0.25 m | **Restricted** |
| Bilde Oslo-Østlandet 2022, part 6 of 7 (image matching, surface only) | 2022 | 4 | 0.25 m | Open |
| Oslo kommune laserskanning 2019 | 2019 | 10 | 0.25 m | **Restricted** |
| Same, thinned | 2019 | 0.5 | 1 m | Open |
| Oslo kommune Laserskanning 2017 | 2017 | 5 | 0.25 m | **Restricted** |
| Oslo Byggesonen 2014 | 2014 | 10 | 0.25 m | **Restricted** |
| Same, thinned | 2014 | 0.5 | 1 m | Open |
| Oslo 2011 | 2011 | 5 | 0.25 m | **Restricted** |

**Trap:** the public image service also answers anonymous queries for restricted projects. Technical access is not a licence. Any pipeline must filter on `TILGANG = 1` or use only the national DTM1/DOM1 products.

### 4. DOM1 shows roof shape, at least on a sampled block

We sampled eight central points and one 21 m transect at 1 m spacing.

- At the Opera, Deichman and a Barcode building, DOM1 was within 0.04 m of the 2025 laser model. It shows Deichman Bjørvika, which the 2014 data does not. The exact age of the Oslo DOM1 tiles is Unverified.
- Across a Grünerløkka block (59.9229 N, from 10.7592 E), DOM1 rose from 18.5 m at ground level to 33.4 m at the eave, 35.7 m at the ridge and 32.9 m at the far side: a visible pitched roof. The open 2022 model showed the same shape with softer wall edges.

This is one block, not proof. Flat, gabled and hipped roofs should be recoverable for simple buildings; dormers, towers, spires and courtyard buildings will often fail [H]. Trees over roofs will cause errors, as the [OSM heights import](https://wiki.openstreetmap.org/wiki/Norway_Building_Heights_Import) also warns. Other countries [generate volumes](https://www.kartverket.no/globalassets/forskning-og-utvikling/rapporter/prosjektrapport-forprosjekt-volumgeometri-v1.0.pdf) from point clouds plus footprints or roof outlines, so the method is established.

### 5. OSM has the footprints but not the heights

Overpass counts, 2026-12-30 (`building` ways and relations):

| Area (S, W, N, E) | Buildings | `height` | `building:levels` | `roof:shape` | `ref:bygningsnr` | `building:part` | Matrikkel points |
|---|---|---|---|---|---|---|---|
| Kvadraturen (59.9055, 10.7345, 59.9135, 10.7510) | 533 | 25 (5%) | 442 (83%) | 433 (81%) | 467 (88%) | 287 | 476 |
| Bjørvika (59.9020, 10.7500, 59.9110, 10.7680) | 203 | 18 (9%) | 108 (53%) | 24 (12%) | 150 (74%) | 123 | 207 |
| Grünerløkka (59.9170, 10.7500, 59.9320, 10.7680) | 1,705 | 4 (0.2%) | 1,092 (64%) | 91 (5%) | 1,630 (96%) | 67 | 1,731 |
| Central Oslo (59.9000, 10.7100, 59.9350, 10.7900) | 12,481 | 151 (1%) | 7,453 (60%) | 2,336 (19%) | 11,844 (95%) | 1,064 | not counted |

- Coverage is close to the official register, and most buildings carry the official building number, so OSM shapes can be joined to Matrikkelen.
- Heights must come from DOM1 minus DTM1. Levels and roof tags are useful cross-checks.
- Kvadraturen is the best-tagged pilot area.

### 6. ODbL is the main licence problem

- The OSMF test is whether the published result is [intended for extraction of the original data](https://osmfoundation.org/wiki/Community_Guidelines/Produced_Work_-_Guideline). If so it is a database and stays ODbL; otherwise it is a Produced Work that can carry other terms.
- No OSMF guidance specific to 3D city models was found. A georeferenced model of every OSM footprint, in an open format meant for reuse, looks more like a derivative database [A].
- Overture does not avoid this: its buildings theme is [ODbL](https://docs.overturemaps.org/attribution/) and gives OSM [top priority](https://docs.overturemaps.org/guides/buildings/).

### 7. Access may change, in either direction

| Signal | Effect |
|---|---|
| The data-sharing act adopted 10 June 2026 requires high-value datasets to be [free for reuse](https://stortinget.no/no/Saker-og-publikasjoner/Vedtak/Beslutninger/Lovvedtak/2025-2026/vedtak-202526-083/). The adopted text sets no commencement date. | Could open FKB data |
| Geovekst had made [no legal assessment](https://www.kartverket.no/globalassets/geodataarbeid/geovekst/motedokumenter/melding-nr-5-2026.pdf) of the act's effect when it discussed it. In October 2026, which datasets count as high-value was [still open](https://www.kartverket.no/globalassets/geodataarbeid/geovekst/motedokumenter/melding-nr-6-2026.pdf). | No date to plan around |
| The act excludes data that could harm critical infrastructure. Geovekst's June 2026 review lists FKB-Bygning, orthophotos and point clouds under possible shielding, including [reduced point density](https://www.kartverket.no/globalassets/geodataarbeid/geovekst/motedokumenter/melding-nr-4-2026.pdf). | Could tighten today's open data |
| Kartverket's 2025 pre-study recommended investigating a public 3D building dataset, but [for those with FKB access](https://www.kartverket.no/globalassets/forskning-og-utvikling/rapporter/prosjektrapport-forprosjekt-volumgeometri-v1.0.pdf). A [Gjøvik test project](https://www.kartverket.no/globalassets/geodataarbeid/geovekst/motedokumenter/melding-nr-4-2026.pdf) followed in 2026. | No open national 3D product in sight |

### 8. Oslo's own 3D city model is viewable, not reusable

- The planning agency (PBE) publishes public scenes on ArcGIS Online, such as [Oslo S Digital bymodell](https://www.arcgis.com/home/item.html?id=049c1bc333344b119e29ad0701548a8c) and a [2023 photo mesh](https://www.arcgis.com/home/item.html?id=251f3e41774e44dd8d1b821e81a2a0bc). The licence fields on both are empty, so we have no permission to reuse them [A].
- No download offer or terms were found. PBE gets existing 3D buildings from a [commercial Geodata AS service](https://www.kartverket.no/globalassets/forskning-og-utvikling/rapporter/prosjektrapport-forprosjekt-volumgeometri-v1.0.pdf), so the city may be unable to relicense them [A].
- Trondheim shows it can be done: its 2014 city model is [open under NLOD](https://kartkatalog.geonorge.no/api/getdata/b3af4052-f734-4a2b-9b46-04c10e0f473f).

## Recommended foundation

| Step | Choice | Confidence |
|---|---|---|
| Terrain | DTM1 | High |
| Heights and roofs | DOM1 first; test the open 2022 0.25 m model where DOM1 is too coarse | High for heights, medium for roofs |
| Identity | Matrikkelen Bygningspunkt; use the official building number as the stable ID | High |
| Footprints for the pilot | OSM, with the generated baseline kept in a **separate layer and package licensed ODbL** | High on data, medium on licence reading |
| Handmade models | CC BY 4.0, modelled from permitted sources and not traced from OSM geometry | Medium |
| Roads, addresses, boundaries, seabed | NVDB, Matrikkelen Adresse, Administrative enheter, Sjøkart Dybdedata | High |
| Street trees | Ask Oslo's Bymiljøetaten to confirm a licence; use NVDB trees until then | Medium |
| Textures | Procedural materials, plus contributors' own photos | High |

**Path to an all-CC BY baseline**, in order of preference:

1. Ask Kartverket for building polygons for the pilot area under CC BY 4.0, and whether copies of the former INSPIRE release remain usable.
2. Test Microsoft footprints, corrected with DOM1 and Matrikkelen points [H].
3. Derive footprints directly from DOM1 minus DTM1 and Matrikkelen points [H]. Dense blocks with shared walls will be hard to split at 1 m.

## Experiments before committing

| # | Experiment | Pass criterion (proposed) |
|---|---|---|
| E1 | Generate Kvadraturen from OSM + DOM1 + DTM1 | At least 90% of buildings get a plausible volume on visual review |
| E2 | Fit roofs at 1 m and with the open 0.25 m model | At least 70% correct roof type on a hand-labelled sample |
| E3 | Compare Microsoft and DOM1-derived footprints with OSM | Decide whether an all-CC BY baseline is good enough |

## Gaps and open questions

| Question | Who can answer |
|---|---|
| Can we have footprints under CC BY 4.0? Why was the INSPIRE service withdrawn? | Kartverket (post@kartverket.no) |
| Do the open Oslo laser projects carry CC BY 4.0, NLOD or "no conditions"? Kartverket's own records differ. | Kartverket |
| Is a generated 3D baseline a Produced Work or a derivative database? | OSMF licensing working group, then a lawyer |
| Can the Oslo tree register and PBE city model be licensed openly? | Oslo kommune |
| Are orthophotos usable for measuring or texturing? They are [licensed products](https://www.kartverket.no/en/api-and-data/terms-of-use); OSM's tracing permission covers OSM only. | Kartverket / Geovekst |
| Cost and redistribution terms for buying FKB-Bygning | Geovekst resellers |

**Housekeeping:** save a dated copy of each dataset's licence metadata with every download, because both access and licence fields have changed or conflict today.
