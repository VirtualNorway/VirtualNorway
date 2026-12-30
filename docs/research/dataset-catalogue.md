# Dataset catalogue

Research date: 2026-12-30. **[A]** assumption, **[H]** hypothesis, **Unverified** not checked or not found. "Metadata" links go to the live Geonorge catalogue record. What each licence permits is in [dataset-licensing-matrix.md](dataset-licensing-matrix.md); conclusions are in [norwegian-open-data.md](norwegian-open-data.md).

Unless a row says otherwise, Geonorge open datasets need no login and show no fee. No published quotas were found. Geonorge downloads are offered per county, municipality or whole country through the [download API](https://nedlasting.geonorge.no/api/capabilities/24d7e9d1-87f6-45a0-b38e-3447f8d7f9a1).

## Elevation

| Dataset | Coverage and resolution | Updated | Formats and access | Licence |
|---|---|---|---|---|
| **DTM1** national terrain model | National, 1 m | Continuous | GeoTIFF in 15 km tiles by [Atom feed](https://nedlasting.geonorge.no/geonorge/ATOM/hoydedata/Hoydedata_ServiceFeed.atom); [WCS](https://kartkatalog.geonorge.no/api/getdata/0f0a0f38-00c4-4213-a9e5-2d861dc4abb0) | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/fd96e6c3-eff6-437c-8fd6-e7c4718b1bf8) in metadata; the feed itself says NLOD 2.0 |
| **DOM1** national surface model | National, 1 m, includes buildings and trees | Continuous; Oslo tile date Unverified | GeoTIFF from hoydedata.no; [WCS](https://kartkatalog.geonorge.no/api/getdata/a456f3c2-96f6-42f0-9960-e9888fc0c2de) | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/35e66707-942c-4aa2-9945-d769c2aeba35) |
| Høydedata projects, open | Oslo: 0.5 points/m² (2014, 2019) and 4 points/m² image matching (2022) | Per project | LAZ and GeoTIFF from [hoydedata.no](https://hoydedata.no/LaserInnsyn2/) | [Open, "no conditions apply"](https://kartkatalog.geonorge.no/api/getdata/f297e948-8a34-4e6c-9740-54b3a657f8d5); project-level terms Unverified |
| Høydedata projects, restricted | Oslo: 5-30 points/m² (2011, 2014, 2017, 2019, 2024, 2025) | Per project | Norge digitalt login | Some projects are [access-restricted](https://kartkatalog.geonorge.no/api/getdata/f297e948-8a34-4e6c-9740-54b3a657f8d5) |
| Seamless best-resolution DTM and DOM services | National | Continuous | WCS, parties only | [Norge digitalt](https://kartkatalog.geonorge.no/api/getdata/03dc2612-16a0-4c7f-a83d-65566207ce89) |
| Elevation and depth API | Point lookup from DTM1, DOM1 and depth curves | Unknown | [REST/JSON](https://ws.geonorge.no/hoydedata/v1/datakilder), no login | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/71ad2bf9-06e8-469f-9ffa-296182274154) |

Accuracy: the national point cloud specification sets a systematic vertical error limit of 0.05 m and horizontal limit of 0.15 m for the [highest laser class](https://dokument.geonorge.no/produktspesifikasjoner/punktsky/1.0.1/produktspesifikasjon-punktsky-101.pdf) (version 1.0.1, since superseded). The restricted 2025 Oslo project is in that class. The open 2022 project is in a custom class without fixed limits. DTM1/DOM1 accuracy in Oslo: Unverified.

## Buildings and property

| Dataset | Coverage and content | Updated | Formats and access | Licence |
|---|---|---|---|---|
| **FKB-Bygning** | National; outlines, roof lines, top heights; [0.2-0.5 m](https://dokument.geonorge.no/produktark/fkb-bygning/2025-01-07/fkb-bygning.pdf) | Continuous | FGDB, GML, SOSI; Norge digitalt parties, or purchase through a reseller | [Norge digitalt](https://kartkatalog.geonorge.no/api/getdata/8b4304ea-4fb0-479c-a24d-fa225e2c6e97). Price Unverified |
| **Matrikkelen Bygningspunkt** | National; point, building number, type, status, address and property IDs, SEFRAK ID | Continuous; WFS about 10 minutes behind | FGDB, GML, PostGIS, SOSI; [WFS](https://kartkatalog.geonorge.no/api/getdata/c750a3f5-1cb8-46aa-a5eb-e13ee0cb9689) | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/24d7e9d1-87f6-45a0-b38e-3447f8d7f9a1) |
| Matrikkelen, full register | National; owners, units and more | Continuous | Agreement required; Matrikkelloven § 30 applies | [Restricted](https://kartkatalog.geonorge.no/api/getdata/e77e6fdc-591d-4b1b-91b2-bd9d13fb33b7) |
| Matrikkelen Adresse, apartment level | National; unit numbers, usable to [infer floor counts](https://wiki.openstreetmap.org/wiki/Import/Catalogue/Norway_Building_Import) | Continuous | CSV, FGDB, GML, PostGIS, SOSI | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/365b0591-b536-42a6-a20d-22e404fbfe55) |
| INSPIRE Buildings polygons | Was national. Now a [test subset](https://wfs.geonorge.no/skwms1/wfs.inspire-bu-core2d_limited?service=WFS&request=GetCapabilities) with no buildings in central Oslo | - | WFS | Was [CC BY 4.0](https://wiki.openstreetmap.org/wiki/Import/Catalogue/Norway_Building_Import); subset terms Unverified |
| INSPIRE Buildings WMS | National map images only | Daily | WMS | [CC BY-NC 4.0](https://kartkatalog.geonorge.no/api/getdata/56d76f1c-0bee-4775-b2f4-4af06322449c) |
| N20 Bygning | National, 1:20,000 outlines | Yearly | SOSI, parties only | [Norge digitalt](https://kartkatalog.geonorge.no/api/getdata/b187c449-04ac-42fe-9eab-83d81bf338bc) |
| **OpenStreetMap** | 12,481 buildings in central Oslo; 95% with official number, 1% with height | Continuous, volunteer-run | [Overpass](https://overpass-api.de/) and extracts; no login | [ODbL](https://osmfoundation.org/wiki/Licence_and_Legal_FAQ) |
| Overture buildings | Global; OSM first, then others. Oslo content Unverified | Release 2026-12-16.0 was latest | [S3 and Azure](https://docs.overturemaps.org/guides/buildings/), no fee | [ODbL](https://docs.overturemaps.org/attribution/) |
| Microsoft footprints | [Includes Norway](https://github.com/microsoft/GlobalMLBuildingFootprints): about 2 million footprint edits in January 2025 from 2021-2024 imagery, without heights. Europe: 94.3% precision, 85.9% recall. Oslo quality Unverified | Irregular | Bulk files | [CDLA Permissive 2.0](https://github.com/microsoft/GlobalMLBuildingFootprints) |
| Oslo 3D city model (PBE) | Parts of Oslo in public ArcGIS scenes | Irregular | View only; no download offer found | [None stated](https://www.arcgis.com/home/item.html?id=049c1bc333344b119e29ad0701548a8c) |
| Geodata Online 3D buildings | [Commercial](https://www.kartverket.no/globalassets/forskning-og-utvikling/rapporter/prosjektrapport-forprosjekt-volumgeometri-v1.0.pdf), follows FKB updates | Shortly after FKB changes | Subscription | Proprietary [A] |
| Trondheim 3D city model | About 36 km², 2014 | Not planned | 3ds, direct download | [NLOD 1.0](https://kartkatalog.geonorge.no/api/getdata/b3af4052-f734-4a2b-9b46-04c10e0f473f) |

## Base maps, addresses, roads, land and sea

| Dataset | Coverage and scale | Updated | Formats and access | Licence |
|---|---|---|---|---|
| N50 Kartdata | National, 1:50,000; too coarse for city buildings | Weekly | FGDB, GML, PostGIS, SOSI | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/ea192681-d039-42ec-b1bc-f3ce04c189ac) |
| N20 and N5 Kartdata | 1:20,000 and 1:5,000 | Yearly | SOSI, parties only | Norge digitalt ([N20](https://kartkatalog.geonorge.no/api/getdata/c9e53371-c296-4631-a08d-2e7248a81757), [N5](https://kartkatalog.geonorge.no/api/getdata/6bb353c3-2b21-42fe-b296-31e60f64f95d)) |
| Matrikkelen Adresse | National, official addresses | Continuous | CSV, FGDB, GML, PostGIS, SOSI | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/f7df7a18-b30f-4745-bd64-d0863812350c) |
| Address API | National | Daily | [REST/JSON](https://api.kartverket.no/adresser/v1/), no login; not meant for bulk extraction | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/44eeffdc-6069-4000-a49b-2d6bfc59ac61) |
| Administrative boundaries | National municipalities | Yearly | FGDB, GeoJSON, GML, PostGIS, SOSI | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/041f1e6e-bdbc-4091-b48f-8a5990f3cc5b) |
| NVDB Vegnett Pluss | National; drivable roads over 50 m, cycleways, pavements and crossings (some still being collected) | Monthly | GML, SOSI | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/97e6a869-8dd4-4379-bf39-f7d7dbf94863) |
| NVDB API | National road objects; Oslo has 6,721 trees and 823 bridges registered (our query) | Continuous [A] | [REST v4](https://nvdbapiles.atlas.vegvesen.no/); our queries needed no login | [NLOD](https://dataut.vegvesen.no/en/dataservice/nvdb-les-nasjonal-vegdatabank) |
| FKB-AR5 (NIBIO land use) | National, 1:1,000 and coarser | Continuous | FGDB, GML, SOSI, parties only | [Norge digitalt](https://kartkatalog.geonorge.no/api/getdata/166382b4-82d6-4ea9-a68e-6fd0c87bf788) |
| AR50 (NIBIO) | National, 1:20,000-1:100,000 | Irregular | SOSI, GML, FGDB | [NLOD 1.0](https://kartkatalog.geonorge.no/api/getdata/4bc2d1e0-f693-4bf2-820d-c11830d849a3) |
| SR16 forest map (NIBIO) | National forest, 16 m raster | Irregular | GeoTIFF | [NLOD 1.0](https://kartkatalog.geonorge.no/api/getdata/5de45872-f534-4e97-840e-3cfd8db04398) |
| FKB-Grønnstruktur | Vegetation by height class in built-up areas | Yearly | Parties only | [Norge digitalt](https://kartkatalog.geonorge.no/api/getdata/86d6201a-4e0b-4f61-a1dc-c94164cfd160) |
| Oslo tree register | 59,497 records; species, trunk and crown diameter | Unknown | [ArcGIS REST](https://geodata.bymoslo.no/arcgis/rest/services/geodata/Temadata_Publikum/MapServer/19), no login | **None stated**. In 2018 the agency told OSM all its open datasets could be used [under NLOD](https://community.openstreetmap.org/t/tillatelse-fra-oslo-kommune-bymiljoetaten/84603/1); whether that covers this service is Unverified |
| Sjøkart Dybdedata | National sea; contours and points; not for navigation | Weekly | FGDB, GML, PostGIS, SOSI, WFS | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/2751aacf-5472-4850-a208-3532a51c529a) |
| Oslofjord seabed model (NGU) | Inner Oslofjord, 1 m grid, surveyed 2004-2008 | Not planned | GeoTIFF | [Open, "no conditions apply"](https://kartkatalog.geonorge.no/api/getdata/80321d12-119e-4d0c-886b-4b087843b688) |

The Oslo tree register includes staff-related fields (`registrant`, `last_edited_user`). Drop them if the data is ever used.

## Imagery

| Dataset | Coverage and resolution | Updated | Access | Licence |
|---|---|---|---|---|
| Norge i bilder orthophotos | National; best over towns; Oslo resolution Unverified | Continuous | Web viewer open; [services](https://kartkatalog.geonorge.no/api/getdata/dcee8bf4-fdf3-4433-a91b-209c7d9b0b0f) and [files](https://kartkatalog.geonorge.no/api/getdata/d5b180dd-0cef-4c4a-9174-ba5af69c3551) restricted | Licensed product. Screenshots may be used with [credit](https://www.kartverket.no/en/api-and-data/terms-of-use) |
| Historical aerial photos (Kartverket) | National, from 1935 | Yearly | Order from the archive; search is free, [images cost](https://kartkatalog.geonorge.no/api/getdata/be4f12d6-9145-41d8-99b0-16dd7a6cc729) | Listed as open, "no conditions apply"; confirm when ordering |
| Historical maps (Kartverket) | From the 1600s onwards | Continuous | JPEG download | [CC BY 4.0](https://kartkatalog.geonorge.no/api/getdata/a8b1ad90-e0fc-4ea0-bab8-dd80a8494052); over 100 years old is [public domain](https://www.kartverket.no/en/api-and-data/terms-of-use) |
| Sentinel-2 | Global satellite; far too coarse for buildings | Frequent | [Copernicus Data Space](https://dataspace.copernicus.eu/node/10); Kartverket [yearly mosaic](https://kartkatalog.geonorge.no/api/getdata/38a52b73-2ffb-47cc-9ecd-147ee18f62be) | [Free, full and open](https://ads.atmosphere.copernicus.eu/licences/ec-sentinel) with a source notice |
| Mapillary | Crowdsourced street photos; Oslo coverage Unverified | Continuous | API with registered app | [CC BY-SA](https://mapillary.com/legal) unless stated otherwise, plus terms of use |
| KartaView | Crowdsourced street photos; Oslo coverage Unverified | Unknown | Web and API | [CC BY-SA 4.0](https://wiki.openstreetmap.org/wiki/KartaView) according to the OSM wiki; current terms Unverified |
| Wikimedia Commons | At least 500 geotagged files within 500 m of the Opera (query limit reached) | Continuous | [API](https://commons.wikimedia.org/w/api.php), no login | Per file |

## Heritage, archives and reference

| Source | Content | Access | Licence or terms |
|---|---|---|---|
| Askeladden / Kulturminner (Riksantikvaren) | Sites, monuments, protection zones; updated continuously | FGDB, GML, PostGIS, SOSI, WFS, OGC API | [NLOD 1.0](https://kartkatalog.geonorge.no/api/getdata/c72906a0-2bc2-41d7-bea2-c92d368e3c49) |
| Freda bygninger; SEFRAK | Protected buildings; pre-1900 building register | Same formats | NLOD 2.0, **but** the records also require written permission for commercial products and forbid resale ([protected buildings](https://kartkatalog.geonorge.no/api/getdata/a4bfd879-120f-490e-9907-68ba870664b1), [SEFRAK](https://kartkatalog.geonorge.no/api/getdata/93f06149-037c-48cf-b294-d166f65b6838)) |
| Kulturminnesøk and Kulturminnebilder photos | Heritage photos | Web | [Per image](https://riksantikvaren.no/content/uploads/2024/08/Rettigheter-og-publisering-av-digitale-bilder-i-Riksantikvarens-bildearkiv.pdf): CC BY, BY-ND, BY-NC, BY-NC-ND or public domain |
| Oslo byarkiv photos | City archive photos via Oslobilder and DigitaltMuseum | Web; [higher resolution NOK 400, digitising NOK 1,250](https://www.oslo.kommune.no/natur-kultur-og-fritid/byarkivet/oslobilder/pris-og-vilkar-ved-fotobestilling/) | Free for any purpose at online resolution, with photographer and archive credited |
| Oslo Museum photos | About 1.5 million photos, [about 85,000 searchable](https://www.oslomuseum.no/en/collections/) | Oslobilder, DigitaltMuseum | Per object; general terms Unverified |
| DigitaltMuseum | National museum portal | Web; [API with key](https://store-search.dimu.org/docs) | [Per object](https://dok.digitaltmuseum.org/en/terms-of-use). Works managed by BONO need an agreement, including for AI text and data mining |
| Nasjonalbiblioteket | Photos, maps, books, newspapers | Web; API terms Unverified | [Per object](https://www.nb.no/tilgang/lisens): public domain to fully protected |
| Oslo Saksinnsyn (planning and building cases) | Approved drawings and case files, [some not online](https://www.oslo.kommune.no/plan-bygg-og-eiendom/kart-og-eiendomsinformasjon/tegninger-og-ferdigattester/) | Web, no bulk download found | No open licence found. Access does not grant reuse: such documents [cannot be used contrary to the Copyright Act](https://lovdata.no/dokument/NL/lov/2018-06-15-40/KAPITTEL_2) (§ 34) |
| Oslo Bymiljøetaten open data | City environment and transport layers | ArcGIS; the [WFS listed in Geonorge](https://kartkatalog.geonorge.no/api/getdata/1576b30e-07e0-4854-89bb-9dc486c44816) did not respond when tested | NLOD 2.0 on several layers, none on others; check each |
| Wikidata | 401 building items within 2.5 km of the centre, 329 with an image (our query) | [SPARQL](https://query.wikidata.org/), no login | CC0 [A]; not re-checked in this pass |

## Attribution wording

| Source | Wording |
|---|---|
| Kartverket | [©Kartverket](https://www.kartverket.no/en/api-and-data/terms-of-use), with a link where possible |
| NLOD data without specified wording | Norwegian: ["Inneholder data under Norsk lisens for offentlige data (NLOD) tilgjengeliggjort av [name]"](https://data.norge.no/nlod/no/2.0) |
| Overture with OSM | ["© OpenStreetMap contributors, Overture Maps Foundation"](https://docs.overturemaps.org/attribution/) |
| Modified Sentinel data | ["Contains modified Copernicus Sentinel data [Year]"](https://ads.atmosphere.copernicus.eu/licences/ec-sentinel) |
| Kartverket Sentinel mosaic | ["Copernicus Sentinel-2 data (year)/prosessert av Statens Kartverk"](https://kartkatalog.geonorge.no/api/getdata/38a52b73-2ffb-47cc-9ecd-147ee18f62be) |
| Oslo byarkiv | ["Foto: [photographer] / Oslo byarkiv"](https://www.oslo.kommune.no/natur-kultur-og-fritid/byarkivet/oslobilder/pris-og-vilkar-ved-fotobestilling/) |
| Mapillary | [Logo and link](https://mapillary.com/legal) when serving images or integrating extracted data |
