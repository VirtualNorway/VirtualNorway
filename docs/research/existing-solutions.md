# Existing solutions and prior art

Research date: 2026-12-30. Stars, licences and last-push dates come from the GitHub API that day. "Inference" marks our own reading; "Unverified" marks what we could not confirm. Data access and licences are covered in [norwegian-open-data.md](norwegian-open-data.md).

## Answer

**Virtual Norway partly duplicates existing work. A browser-based 3D Oslo from open data already exists, twice. What we did not find is an open, per-building replacement system for Oslo with provenance and reusable model files.**

1. "Generate Oslo from OSM and show it in Three.js" is not a differentiator. [Grand Theft City](https://github.com/Sloydai/grand-theft-city) (MIT, November 2026) and [Oslo in 3D](https://github.com/gengwg/oslo3d) (MIT, December 2026) already do it.
2. The closest project in spirit is [worldhood](https://github.com/worldhood/worldhood): open data, Three.js, contributors improving real neighbourhoods. It covers Helsinki and Tampere, not Oslo.
3. Community 3D modelling is hard to sustain. The [3D Model Repository](https://3dmr.eu) holds 141 models after almost nine years.
4. The defensible core is the building record: stable ID, source, licence, quality level, editable source file, and a GLB that any viewer can use.

## Closest matches

| Project | What it does | Status | Overlap | What it lacks for our goal |
|---|---|---|---|---|
| [Grand Theft City](https://github.com/Sloydai/grand-theft-city) (Sloyd) | Browser game of about 5 x 6.3 km of Oslo. OSM buildings and roof shapes, Kartverket 1 m elevation, NVDB roads. [Facade colours sampled](https://github.com/Sloydai/grand-theft-city/blob/main/docs/TECHNICAL-NOTES.md) from Wikimedia Commons photos. Includes a "build-city" agent skill | MIT; 0 stars, 5 commits by one person, last push 2026-11-04 | Very high on baseline and viewer | Buildings are generated at load time, not separate replaceable assets. No quality levels |
| [Oslo in 3D](https://github.com/gengwg/oslo3d) | Browser model of central Oslo with terrain and trams. Heights from 3D-GloBFP estimates; the README says some are guesses | MIT; created 2026-12-29, 0 stars | High on baseline and viewer | Same |
| [worldhood](https://github.com/worldhood/worldhood) | Open city playground with area claims, maintainers, landmark guides and required screenshots in pull requests | MIT; 6 stars, 2 contributors, 2 merged PRs, last push 2026-12-17 | Very high on community model | A game rather than a building archive; no Oslo |
| [3D Model Repository](https://3dmr.eu) (3dmr) | GLB models linked to OSM objects | CC0 code; active | High on model hosting | No baseline world, no quality levels, no models located in Norway |
| [Building New York City with Agents](https://arxiv.org/abs/2612.07444) | Agents reconstruct 3,788 Manhattan buildings as code | Paper, 2026-12-03; code release Unverified | High on AI method | Research output, not a community project |

**Before building a viewer, spend an evening running Grand Theft City's Oslo and reading its build scripts.** Its licence allows reuse of the code. Its map data stays under ODbL.

> **Reconciled 2026-12-30.** Tools that start from OpenStreetMap, such as OSM2World and the Grand Theft City scripts, may be used for private comparison only, because the published building layer avoids ODbL data ([ADR-0012](../decisions/ADR-0012-baseline-footprints.md)).

## OSM viewers and generators

| Project | Status | Licence | Use for us |
|---|---|---|---|
| [OSM2World](https://github.com/tordanik/OSM2World) | Active, 916 stars | MIT | **Evaluate first** as baseline generator: command line, exports glTF/GLB, OBJ and 3D Tiles, and supports 3dmr models |
| [Streets GL](https://github.com/StrandedKitty/streets-gl) | Last push 2025-08, 1,147 stars | MIT | Learn from browser rendering. It recommends a modern discrete GPU |
| [OSM Buildings](https://github.com/OSMBuildings/OSMBuildings) | Dormant since 2021 | Non-standard, check first | Avoid |
| [F4map](https://f4map.com) | Live, commercial | Closed | Visual reference only |
| [Blosm](https://github.com/vvoovv/blosm) | Active, 2,327 stars; paid Pro version | GPL per README | Optional contributor tool. Do not use its Google 3D import |
| [BlenderGIS](https://github.com/domlysz/BlenderGIS) | Last push 2025-12, 10,023 stars | GPL-3.0 | Optional contributor tool |
| [3DStreet](https://github.com/3DStreet/3dstreet) | Active, 372 stars | Non-standard | Street design tool; low relevance |
| [Arnis](https://github.com/louis-e/arnis) | Very active, 19,248 stars | Apache-2.0 | Shows strong demand for "generate my home town" |
| [A/B Street](https://github.com/a-b-street/abstreet) | Last push 2025-09, 8,223 stars | Apache-2.0 | Traffic simulation; low relevance |

## Automated reconstruction and city-model tooling

| Project | Status | Licence | Use for us |
|---|---|---|---|
| [roofer](https://github.com/3DBAG/roofer) | Active; engine behind 3DBAG | GPL-3.0 | **Best roof candidate.** Produces LoD1.2, 1.3 and 2.2 from a point cloud and roof outlines |
| [3DBAG](https://3dbag.nl) | About 10 million Dutch buildings | Data [CC BY 4.0](https://docs.3dbag.nl/en/copyright/) | Proof that national automation works. RMSE under 31 cm for 95% of LoD2.2 models ([paper](https://arxiv.org/abs/2201.01191)) |
| [geoflow-bundle](https://github.com/geoflow3d/geoflow-bundle) | Superseded by roofer | Non-standard | Skip |
| [City3D](https://github.com/tudelft3d/City3D) | Active | GPL-3.0 | Fallback; [infers walls](https://arxiv.org/abs/2201.10276) missing from airborne scans |
| [PolyFit](https://github.com/LiangliangNan/PolyFit) | Active | GPL-3.0 | Single buildings with clean point clouds only |
| [3dfier](https://github.com/tudelft3d/3dfier) | Active | GPL-3.0 | Block models (LoD1) including terrain |
| [cjio](https://github.com/cityjson/cjio), [ninja](https://github.com/cityjson/ninja), [Three.js loader](https://github.com/cityjson/cityjson-threejs-loader) | Usable, small projects | MIT / Apache-2.0 | CityJSON conversion and inspection |
| [val3dity](https://github.com/tudelft3d/val3dity) | Active | GPL-3.0 | Geometry validation in CI |
| [3DCityDB](https://github.com/3dcitydb/3dcitydb) | Active | Apache-2.0 | Database server; too heavy for one maintainer |
| VCity: [UD-Viz](https://github.com/VCityTeam/UD-Viz), [py3dtilers](https://github.com/Oslandia/py3dtilers) | Moderate activity | Non-standard / LGPL-2.1 | py3dtilers can make 3D Tiles from city data |
| [3DTilesRendererJS](https://github.com/NASA-AMMOS/3DTilesRendererJS) | Active, 2,603 stars | Apache-2.0 | **Three.js streaming**, if plain GLB tiles are not enough |

**The Norwegian catch:** roofer's documentation reports good results at [about 10 points/m²](https://3dbag.github.io/roofer/). Oslo's 10 and 30 points/m² scans are restricted. Open alternatives are a 1 m surface grid, thinned scans at 0.5 points/m² and a 4 points/m² image-matched model ([details](norwegian-open-data.md)). Dutch accuracy figures therefore **do not transfer to Oslo**. A pilot must measure this.

## Open city models elsewhere

| Model | Content | Access | Lesson |
|---|---|---|---|
| [swissBUILDINGS3D 3.0](https://www.swisstopo.admin.ch/en/landscape-model-swissbuildings3d-3-0-beta) | National buildings with roofs and overhangs | Free, source must be named | Walls extend 3 m below the lowest terrain point to avoid floating buildings ([source](https://www.kartverket.no/globalassets/forskning-og-utvikling/rapporter/prosjektrapport-forprosjekt-volumgeometri-v1.0.pdf)). Copy this |
| [Helsinki 3D](https://www.hel.fi/en/decision-making/information-on-helsinki/maps-and-geospatial-data/helsinki-3d) | LoD1/LoD2 city model and photo mesh | [CC BY 4.0](https://hri.fi/data/en_GB/dataset/helsingin-3d-kaupunkimalli) | City-owned data makes this easy. Oslo lacks it |
| [Trondheim](https://kartkatalog.geonorge.no/api/getdata/b3af4052-f734-4a2b-9b46-04c10e0f473f) | 2014 city model | NLOD | Norwegian precedent to cite when asking Oslo |
| [Overture](https://docs.overturemaps.org/guides/buildings) | Footprints, some heights and roof shapes | [ODbL](https://docs.overturemaps.org/attribution) for buildings | No licence advantage over OSM |

## Commercial and closed worlds

| Product | Relevance | Can we use it? |
|---|---|---|
| Google Photorealistic 3D Tiles / Earth | Sets the visual expectation. Oslo has been in 3D since [2009](https://maps.googleblog.com/2009/06/more-3d-cities-in-europe.html) | **No.** [Policy](https://developers.google.com/maps/documentation/tile/policies) forbids tracing, extraction, offline use and machine interpretation |
| Microsoft Flight Simulator | Oslo is a photogrammetry city since [World Update XV](https://www.flightsimulator.com/microsoft-flight-simulator-releases-world-update-xv-nordics-greenland/) | No |
| Commercial 3D models of Oslo, e.g. [Cityweft](https://cityweft.com/coverage/norway) | Paid block and roof models | No, unless redistribution is licensed |

We cannot beat these on photorealism. We can offer open licences, editable files, clean geometry at street level, and history.

## Norway and Oslo

| Initiative | What we found |
|---|---|
| [Kartverket volume pre-study, 2025](https://www.kartverket.no/globalassets/forskning-og-utvikling/rapporter/prosjektrapport-forprosjekt-volumgeometri-v1.0.pdf) | Says LoD2.2 can be generated from Norway's FKB base map in most cases. Recommends persistent object IDs so that manually improved buildings are excluded from regeneration. **This is our replacement concept.** Any public dataset is proposed for those with FKB access |
| Oslo planning agency (PBE) | Public ArcGIS scenes such as [Oslo S digital bymodell](https://experience.arcgis.com/experience/7544bfec5b8d471ca573e9a7bae23b37), viewable without a stated reuse licence. Existing buildings come from a commercial Geodata AS service (same pre-study) |
| Oslo physical model | [3D-printed at 1:1000](https://fme.safe.com/blog/2015/11/oslo-3d-printing-city/) from city data |
| Stavanger | Reports poor automatic results from FKB for some buildings, rebuilds landmarks by hand and corrects wall lines with ground scans (same pre-study) |
| Norkart | [Kommunekart 3D](https://www.gim-international.com/content/article/new-3d-map-solution-covering-norway), nationwide since 2016, commercial |
| Historical Oslo | [Oslo Havn 1798](https://www.tu.no/artikler/bruker-spillteknologi-til-a-vise-fram-oslos-bebyggelse-fra-1798/443221), built in Unity by historians and designers. Possible partner; reuse terms Unverified |
| Earlier public 3D Oslo | Sesam/Finn's 3D map appeared around 2009 and [later disappeared](https://nrkbeta.no/2014/04/24/google-maps-na-er-hele-oslo-i-3d/) |
| [Build the Earth](https://buildtheearth.net/teams) | Lists a team covering Norway. Progress in Oslo and data licence Unverified |
| Sweco, Kulturarv, "Norwegian Buildings 3D", university projects | No reusable open Oslo building model found. Unverified, not proof of absence |

**Risk:** a public Norwegian LoD2 dataset would replace our baseline. Treat the baseline as disposable and the detailed models as the lasting asset.

## Procedural tools and component libraries

| Resource | Status | Licence | Use for us |
|---|---|---|---|
| [Building Tools](https://github.com/ranjian0/building_tools) | Active, 1,573 stars | MIT | Reference for windows, doors and roofs in Blender Python |
| [Buildify](https://www.cgchannel.com/2022/07/download-free-blender-3d-building-generator-buildify/) | 2022, Blender 3.2, Geometry Nodes | Free download; licence Unverified | Ideas only until the licence is clear |
| CGA shape grammars (CityEngine) | Mature commercial approach | Closed | Reuse the idea of splitting facades into floors, bays and elements |
| [Infinigen](https://github.com/princeton-vl/infinigen) | Active, 7,907 stars | BSD-3-Clause | Reference for procedural Blender code |
| [Poly Haven](https://polyhaven.com/license) | Active | CC0 | **Approved source** for materials and props |
| [ambientCG](https://docs.ambientcg.com/license/) | Active | CC0 | **Approved source** for materials |

We found no open library of Norwegian windows, doors, dormers and cornices. **That small library may be our most reusable contribution**, useful to all the projects above.

## Community lessons

### Evidence

| Project | Numbers | What happened |
|---|---|---|
| **3dmr** | 141 models, 41 contributors (by latest revision); one person made 56 (40%). The OSM tag is used [134 times](https://taginfo.openstreetmap.org/api/4/key/stats?key=3dmr) | Launched 2018 after a student project and [relaunched in September 2025](https://community.openstreetmap.org/t/relaunching-the-3d-model-repository/135130). Judging by sequential IDs, fewer than 50 models existed by August 2026; 96 followed, from 15 people |
| **FlightGear scenery** | [8,872 models, 326,293 placements](https://scenery.flightgear.org/api/statistics); 440 listed authors, but 224 before a new login system in 2026 | Grew by 226 models in about 9.5 months, decades into the project |
| **Build the Earth** | [Thousands of volunteers](https://www.guinnessworldrecords.com/world-records/734997-biggest-minecraft-project); Manhattan took [about five years](https://dailydot.com/minecraft-team-new-york-city-five-years) | The Portuguese team had about 400 members but [around 10 active](https://theportugalnews.com/news/2023-11-14/building-portugal-virtually/82981) |
| **Google Building Maker** | Launched 2009, [closed 2013](https://en.wikipedia.org/wiki/Google_Building_Maker) | Google [retired volunteer models](https://groups.google.com/g/3dwh/c/epXUQA2bJ2s) in favour of automated imagery |
| **Kartta Labs** | [Open 3D historical city platform](https://arxiv.org/abs/2010.06536) from Google Research, 2020 | [Dormant since 2021](https://github.com/kartta-labs/Project) |
| **worldhood** | 2 contributors after 12 weeks | Good guides alone do not bring people |

### Why 3dmr stalled and FlightGear lasted (inference)

No source states the reasons outright.

| Factor | 3dmr | FlightGear | Virtual Norway should |
|---|---|---|---|
| Visible payoff | Only [two renderers](https://wiki.openstreetmap.org/wiki/3D_Model_Repository) use the models | Models [reach every user](https://wiki.flightgear.org/Scenery_enhancement) through automatic sync | Show a merged model on the live site within minutes |
| Reuse | One model, one building | About 37 placements per model | Prioritise shared components over unique landmarks |
| Entry level | Finished model file needed | Placing an existing model counts | Offer 10-minute tasks: confirm floors, roof type, colour |
| Upload checks | Problems with orientation, colour and compression after relaunch | Submission and review queue | Validate scale, axis, origin and size automatically |
| Dependence on few people | One contributor made 40% | Broad base over many years | Plan for one to five active people, not hundreds |

3dmr's [size feedback](https://3dmr.eu) is a useful starting point: up to 5,000 faces is good, up to 100,000 gets a warning, above that is bad.

FlightGear's licence rules and review procedure are Unverified because its wiki blocked automated reading.

## Gap and differentiation

| Claim | Holds up? |
|---|---|
| "First open 3D Oslo in the browser" | **No** |
| "AI agents can build cities" is new | **No** |
| Open per-building models of Oslo with source, licence and quality level | Yes, none found |
| Baseline that is replaced building by building, with stable IDs | Yes for Oslo; Kartverket has recommended the principle |
| Open Norwegian component library | Yes, none found |
| Same assets in browser, Blender and Unity | Yes, but only if formats stay simple |

## Recommendations

| Decision | Recommendation | Confidence |
|---|---|---|
| Positioning | "An open archive of Oslo's buildings, improved one at a time", not "a 3D Oslo" | High |
| Baseline | Compare OSM2World, Grand Theft City's scripts and roofer on one block before writing a generator | High |
| Viewer | Keep it small. Reuse MIT code where it fits | High |
| 3dmr | Keep models exportable to it; contact its maintainers early. Do not build a rival general upload platform | Medium |
| worldhood and Sloyd | Contact both before the first release. Propose sharing models or an Oslo area | Medium |
| First pilot | One block with repeated 1890s facades, so that components pay off | High |
| Stop signal | If nobody outside the project has contributed after a promoted pilot, continue as a personal project and drop community infrastructure | Medium |
