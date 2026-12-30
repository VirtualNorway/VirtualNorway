# Dataset licensing matrix

Research date: 2026-12-30. This is our reading of published terms, not legal advice. Dataset facts and more sources are in [dataset-catalogue.md](dataset-catalogue.md).

**Yes** = allowed with attribution. **SA** = allowed, but share-alike terms follow the result. **Item** = depends on the individual item's licence. **Ask** = needs permission or clarification first. **No** = do not use. **[A]** = our interpretation.

"AI analysis" means feeding data to a model to measure, classify or describe. Most of these terms do not mention AI, so those cells are interpretations [A] unless a note says otherwise. "CC BY output" asks whether results can be released under CC BY 4.0.

## Matrix

| Source | Licence | View / reference | AI analysis | Geometry | Textures | Redistribute | Commercial | CC BY output |
|---|---|---|---|---|---|---|---|---|
| DTM1, DOM1 | CC BY 4.0 | Yes | Yes | Yes | n/a | Yes | Yes | **Yes** |
| Høydedata open Oslo projects | "No conditions" (1) | Yes | Yes | Yes | n/a | Yes | Yes | **Yes**, after confirming (1) |
| Høydedata restricted Oslo projects | Norge digitalt | Ask | No | No | n/a | No | No | **No** |
| Matrikkelen points and addresses, boundaries, N50, NVDB road networks, Sjøkart depth data | CC BY 4.0 | Yes | Yes | Yes | n/a | Yes | Yes | **Yes** |
| NVDB API, AR50, SR16, Askeladden sites | NLOD | Yes | Yes | Yes | n/a | Yes | Yes | **Yes** (2) |
| Protected buildings, SEFRAK | NLOD 2.0 with extra conditions | Yes | Yes | Ask (3) | n/a | Ask (3) | Ask (3) | **Ask** (3) |
| NGU Oslofjord seabed model | "No conditions" | Yes | Yes | Yes | n/a | Yes | Yes | **Yes** |
| FKB, N5, N20, FKB-AR5 | Norge digitalt | Ask | No | No | n/a | No | No | **No** |
| Matrikkelen, full register | Agreement required | No | No | No | n/a | No | No | **No** |
| OpenStreetMap | ODbL | Yes | Yes | SA | n/a | SA | SA | **Unclear** (4) |
| Overture buildings | ODbL | Yes | Yes | SA | n/a | SA | SA | **Unclear** (4) |
| Microsoft footprints | CDLA Permissive 2.0 | Yes | Yes | Yes | n/a | Yes | Yes | **Yes** [A] |
| INSPIRE Buildings WMS | CC BY-NC 4.0 | Yes | Ask | No | No | Non-commercial only | No | **No** |
| Oslo PBE 3D city model | None stated | View only | Ask | No | No | No | No | **No** |
| Oslo tree register | None stated | Yes | Ask | Ask | n/a | Ask | Ask | **Ask** |
| Trondheim 3D city model | NLOD 1.0 | Yes | Yes | Yes | Yes | Yes | Yes | **Yes** (2) |
| Norge i bilder orthophotos | Licensed product | Yes | Ask | Ask (5) | Ask (5) | Ask (5) | Ask | **No** without permission |
| Historical maps (Kartverket) | CC BY 4.0 or public domain | Yes | Yes | Yes | Yes | Yes | Yes | **Yes** |
| Historical aerial photos (Kartverket) | "No conditions"; ordered at cost | Yes | Yes | Yes | Yes | Ask | Ask | **Likely**; confirm when ordering |
| Sentinel-2 | Copernicus terms | Yes | Yes | Too coarse | Ground colour only | Yes | Yes | **Yes** [A], with notice |
| Mapillary | CC BY-SA plus terms | Yes | Ask (6) | Ask (6) | SA | SA | Conditional (6) | **No** for textures |
| KartaView | CC BY-SA 4.0 (Unverified) | Yes | Yes | Ask (6) | SA | SA | SA | **No** for textures |
| Wikimedia Commons | Per file | Yes | Item | Item | Item | Item | Item | **Item** (7) |
| Kulturminnesøk photos | Per image | Yes | Item | Item | Item | Item | Item | **Item** (7) |
| DigitaltMuseum, Oslo Museum | Per object | Yes | Item (8) | Item | Item | Item | Item | **Item** (7) |
| Oslo byarkiv photos | Free for any purpose, with credit | Yes | Yes | Yes | Yes | Yes | Yes | **Likely** (9) |
| Nasjonalbiblioteket | Per object | Yes | Item | Item | Item | Item | Item | **Item** (7) |
| Building case drawings | Copyright of the author [A] | Yes | Ask | Ask (10) | No | No | No | **Ask** (10) |
| Wikidata | CC0 [A] | Yes | Yes | n/a | n/a | Yes | Yes | **Yes** |
| Contributor's own photos | Contributor's choice | Yes | Yes | Yes | Yes | Yes | Yes | **Yes**, with contributor terms |

## Notes

1. **Open laser projects.** The [series record](https://kartkatalog.geonorge.no/api/getdata/f297e948-8a34-4e6c-9740-54b3a657f8d5) says "no conditions apply" but also that some projects are restricted. Kartverket's general terms put its free products under [CC BY 4.0](https://www.kartverket.no/en/api-and-data/terms-of-use), so credit ©Kartverket regardless. Filter on `TILGANG = 1`.
2. **NLOD to CC BY.** NLOD 2.0 names CC BY 4.0 as a [compatible licence](https://data.norge.no/nlod/no/2.0) for all information it covers, including databases. For records citing NLOD 1.0, compatibility was not checked.
3. **Riksantikvaren.** The [protected buildings](https://kartkatalog.geonorge.no/api/getdata/a4bfd879-120f-490e-9907-68ba870664b1) and [SEFRAK](https://kartkatalog.geonorge.no/api/getdata/93f06149-037c-48cf-b294-d166f65b6838) records cite NLOD 2.0 and then demand written permission for commercial products. The two conflict; ask before shipping this data. Looking up a building's status is low risk [A].
4. **ODbL.** If the published result is meant for extracting the original data, it is a [database](https://osmfoundation.org/wiki/Community_Guidelines/Produced_Work_-_Guideline) and must be ODbL. A Produced Work can carry other terms, but the underlying derived database must still be offered. Safe default: license any OSM-derived baseline ODbL and keep it separate from CC BY models.
5. **Orthophotos.** Kartverket calls them [licensed products](https://www.kartverket.no/en/api-and-data/terms-of-use), while allowing credited screenshots. The Geovekst tracing permission was given to [OpenStreetMap only](https://community.openstreetmap.org/t/tillatelse-til-a-bruke-norge-i-bilder/82988).
6. **Street imagery.** [Mapillary's terms](https://mapillary.com/legal) ban unapproved extraction methods, limit commercial use to two purposes (which include training and developing algorithms) and expressly allow use for OSM and Overture edits. They do not mention 3D reconstruction. Photogrammetry from CC BY-SA photos is probably share-alike [A]; measuring a fact such as a floor count probably is not [A].
7. **Per-item sources.** Accept only public domain, CC0 and CC BY for CC BY output. Reject NC and ND. Keep SA material out of CC BY models. Record source URL, author and licence for each item.
8. **BONO.** Works managed by BONO need an agreement, [including for AI text and data mining](https://dok.digitaltmuseum.org/en/terms-of-use).
9. **Oslo byarkiv.** The [terms](https://www.oslo.kommune.no/natur-kultur-og-fritid/byarkivet/oslobilder/pris-og-vilkar-ved-fotobestilling/) allow any purpose at online resolution but are not a named licence. Privacy and the photographer's moral rights still apply. Ask whether relicensing under CC BY is accepted.
10. **Drawings.** Documents obtained through public access [cannot be used contrary to the Copyright Act](https://lovdata.no/dokument/NL/lov/2018-06-15-40/KAPITTEL_2) (§ 34). The same chapter lets buildings be depicted freely (§ 31). Whether that covers a 3D model built from drawings is a question for the legal review.

## Mixing rules

| Rule | Reason |
|---|---|
| Kartverket CC BY 4.0 and NLOD 2.0 data can be combined into CC BY 4.0 output, keeping every attribution | Same or declared-compatible licences |
| Never merge OSM or Overture geometry into a CC BY asset | Share-alike may spread to the asset |
| Before adding Kartverket heights to an ODbL layer, get the licence combination reviewed | Kartverket gave [explicit permission](https://wiki.openstreetmap.org/wiki/No:Kartverket_import) to OSM, not to us |
| Never use restricted projects, even when a public service returns their values | Technical access is not permission |
| Store licence, version, URL, retrieval date and attribution for each source | Several records conflict or have changed |
