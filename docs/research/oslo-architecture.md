# Oslo building types for procedural modelling

Research date: 2026-12-30. Facts link to their source. Suitability ratings and generator suggestions are our own judgement. "Unverified" marks what we could not confirm.

## Answer

**Start with 1890s murgårder (brick tenements).** They are common, repeat well and define inner Oslo. More than [3,300 were built](https://www.oslo.kommune.no/get-file/111661/2399dbe645dc9e7e4c04839c1bd2ec1e2bf28fd70480dee35be501babf5e9871) between about 1860 and 1915, most intensively in the 1890s. Post-war blocks are easier to generate but less recognisable.

| Type | Period | Storeys | Regularity | Ornament | Procedural fit |
|---|---|---|---|---|---|
| Post-war slab blocks | 1945-1970s | 3-4, later up to 14 | Very high | None | **Excellent** |
| 1920s municipal housing | 1910-1930 | Usually up to 3-4 | Very high | Low | **Excellent** |
| 1890s murgård | c. 1860-1915 | 3-5 | High | Medium to high | **Good**, with a component library |
| Functionalist blocks | c. 1930-1940 | 3-5, some 7-8 | High | Low | **Good**; needs corner windows and balconies |
| 1980s housing | 1980s | Varied | Medium | Low | Medium |
| Wooden houses | mainly 1850s-1878 | 1-2 | Low between houses | Low to medium | Medium; simple shapes, varied details |
| Villas and town villas | 1840s onwards | 2-4 | Low to medium | Medium to high | Medium to low |
| Industrial | mainly 1800s | Varies | Medium | Medium | Medium to low |
| Bjørvika/Barcode | 2006 onwards | 8-20 in Barcode | High within a building, none between | None | **Manual or agent-assisted** |

## Murgårder, c. 1860-1915

Main source: Oslo's [loft guide](https://www.oslo.kommune.no/get-file/282417/07c11f7973915f61836816f8b3d324570d703fec37389a107a456b351157f26f) (planning agency).

| Feature | Pattern | Generator rule |
|---|---|---|
| Block | Continuous rows forming closed blocks | Model party walls once; no windows in them |
| Storeys | 3, 4 or 5 | Take from height data and check against OSM levels |
| Front and back | Decorated street side, plain courtyard side | Two facade templates per building |
| Ground floor | Heavier treatment, often shops, cornice above | Separate ground-floor template |
| Facade | Rendered brick, strongest relief in the 1890s | Render material plus cornice, band and window-surround parts |
| Roof pitch | **Usually 23-28°** | Default of 25° when data is unclear |
| Late-1800s roof | Asymmetrical: steep to the street, shallow to the courtyard, with brick dormers or gables | Separate roof type |
| Roofing | Mostly clay tile; slate, often patterned, on steep street sides; sheet metal on shallow parts | Three materials linked to roof type |
| Roof hatches | Small, seemingly random placement | Optional random detail, fixed seed |
| Corners | Usually towers or other special endings | Corner module, often manual |

### Differences by area

| Area | Character | Source |
|---|---|---|
| Grünerløkka | Early buildings modest: 3 storeys, one stairwell, sometimes a plainer courtyard building. Towards the 1890s, 4-5 storeys | [Heritage register](https://riksantikvaren.no/content/uploads/2023/03/Horingsforslag-Revisjon-av-NB-registerets-kulturmiljoer-i-Oslo.pdf) |
| Sofienberg | Mostly 1890s, uniform, **consistently 4 storeys**, fairly low relief | Same |
| Frogner (Elisenberg) | Richly decorated, bay windows behind front gardens, L-shaped flats. Late-baroque forms with curved tower roofs and shaped balconies until about 1900, then "Frogner Jugend". Typical storey count not stated: Unverified | Same |
| Frogner's plainer streets | Parts of Odins gate and Eckersbergs gate lack bays and balconies and use the **same facade schemes as lower Grünerløkka** | Same |
| Majorstuen | Mainly 4-5 storeys; many set back behind front gardens | Same |

The Odins gate example supports a shared component library: one kit can serve east and west, with extra parts for Frogner.

**Best first pilot:** Sofienberg or lower Grünerløkka. Uniform heights and low relief keep the component list short. Kvadraturen has [better OSM tagging](norwegian-open-data.md) but a wider mix of building types (judgement).

> **Reconciled 2026-12-30.** The chosen pilot is Birkelunden in upper Grünerløkka ([ADR-0027](../decisions/ADR-0027-pilot.md)); Sofienberg is the natural extension.

## Municipal housing, 1910-1930

| Example | Pattern |
|---|---|
| Torshov, 1919-1921 | 3 storeys, thinly rendered brick, hipped red-tile roofs, three-part windows |
| Torshov, from 1923 | Smooth render, shallow zinc roofs, evenly spaced identical two-part windows |
| Ila, 1926-1931 | 3-4 storeys, 750 flats |
| Ullevål Hageby | 1.5-2 storeys, rendered brick, high gable or hipped red-tile roofs |

Sources: [heritage register](https://riksantikvaren.no/content/uploads/2023/03/Horingsforslag-Revisjon-av-NB-registerets-kulturmiljoer-i-Oslo.pdf) and [loft guide](https://www.oslo.kommune.no/get-file/282417/07c11f7973915f61836816f8b3d324570d703fec37389a107a456b351157f26f). Street and courtyard sides are treated alike, so one facade template is often enough. This is the best low-risk test of the generator.

## Wooden suburbs

Kampen, Vålerenga and Rodeløkka grew just outside the old city boundary, where [building in brick was not required](https://riksantikvaren.no/content/uploads/2023/03/Horingsforslag-Revisjon-av-NB-registerets-kulturmiljoer-i-Oslo.pdf). The rule reached them when the city expanded in 1878.

| Area | Pattern |
|---|---|
| Kampen | Mainly 1859-1878. Log houses of 1-2 storeys, gable roofs, close to the street, outbuildings around yards. More regular blocks after a fire in 1879; 4-storey brick in the 1890s |
| [Vålerenga](https://lokalhistoriewiki.no/wiki/V%C3%A5lerenga_(str%C3%B8k)) | Small panelled log houses of 1-2 storeys facing the street; 3-4 storey brick after 1878 |
| Rodeløkka | 1-2 storeys, occasionally 3. 137 wooden houses were declared worthy of protection in 1988 |
| Telthusbakken | 1-2 storeys, long side to the street |

**For the generator:** simple volumes, but uneven window spacing, extensions and mixed cladding. Use a small gable-house template with per-house parameters. Do not impose a strict grid. Residents could verify these houses easily, which makes them good community tasks.

## Functionalism, c. 1930-1940

Typical features are simple volumes, large windows, window bands and [corner windows](https://www.oslo.kommune.no/get-file/282417/07c11f7973915f61836816f8b3d324570d703fec37389a107a456b351157f26f), with flat or shallow roofs.

| Example | Pattern |
|---|---|
| Marienlyst, 1934-1936 | 9 slab blocks, 530 flats, mostly 7-8 storeys, continuous south balconies |
| Sinsenbyen | 45 slab blocks, mostly 4-5 storeys, flat roofs, mainly exposed red brick |
| Skillebekk, c. 1935-1938 | 26 buildings, 3-5 storeys, some with a set-back top floor; render in white, red, light yellow or green, or exposed brick; short balconies |
| Iladalen | 3-5 storeys in the 1930s, 4-6 in 1946-1955 |

Sources: [heritage register](https://riksantikvaren.no/content/uploads/2023/03/Horingsforslag-Revisjon-av-NB-registerets-kulturmiljoer-i-Oslo.pdf) and the city's [post-war housing study](https://www.oslo.kommune.no/get-file/651383/4e31b8511592d00f0ac7bf472f8e4a2276b7f26e1ec896aee6e120ca76d69b34).

## Post-war housing and satellite towns

Source: [Etterkrigstidens massebyggeri](https://www.oslo.kommune.no/get-file/651383/4e31b8511592d00f0ac7bf472f8e4a2276b7f26e1ec896aee6e120ca76d69b34) (Oslo's heritage office, 2025).

| Period | Pattern | Examples |
|---|---|---|
| 1945-1960 | 3-4 storeys, render or exposed brick, evenly spaced two-part windows, gable roofs, small balconies. Some square tower blocks | Lambertseter |
| 1960s | Prefabricated concrete, flat roofs, light facades in concrete, fibre cement, metal or wood | Ammerud: four 14-storey slabs. Haugerud: nine 12-storey towers |
| 1970s | 3-8 storeys, some towers up to 16; standard windows, doors and balcony fronts | Romsås, Trosterud |
| 1980s | Winding layouts, varied roofs and windows, panel cladding | Holmlia |

Industrial building methods produced the repetition we want to reproduce. Later re-cladding can hide the original look, so the current facade should be checked.

## Bjørvika and Barcode

[Barcode](https://snl.no/Barcode) is a row of 12 buildings, started in 2006 and completed in 2016.

| Building | Storeys | Note |
|---|---|---|
| PwC | 12 | 2008 |
| KLP | 8-18 | 2010 |
| Deloitte | 12-16 | Snøhetta, 2013 |
| Visma | 13-17 | 2012 |
| DNB | 15-17 | Includes MVRDV's stepped building |
| Tårn A | 20 | |
| The Wedge | 11 | Red brick, a-lab |

Each has its own form and facade system, so no shared template will fit. Model them individually, using simple repeating panels within each building.

Nearby Sørenga is different: [brick facades throughout](https://www.sintef.no/contentassets/8c7a065c59b84ee8a4d65d1bff61f45d/4_sorengautstikkeren.pdf), with one block described as 5-7 storeys. It is a better procedural candidate than Barcode.

## Industrial buildings

Along Akerselva, the [heritage register](https://riksantikvaren.no/content/uploads/2023/03/Horingsforslag-Revisjon-av-NB-registerets-kulturmiljoer-i-Oslo.pdf) describes large brick surfaces, big and often round-arched windows, toothed brick bands and stepped gables, beside one-storey wooden workers' houses. Bays repeat within a building, but volumes are irregular. Use shared brick components on hand-made volumes.

## First component library

| Priority | Component | Serves |
|---|---|---|
| 1 | Two- and three-part casement windows with adjustable size | Most types |
| 1 | Cornice, floor band, plinth | Murgårder, 1920s |
| 1 | Gable, hipped, flat and asymmetrical roofs | All |
| 1 | Render, red brick, clay tile, slate, sheet metal | All |
| 2 | Window surrounds in three levels of ornament | Murgårder |
| 2 | Shopfront, gateway, entrance door | Murgårder |
| 2 | Balcony: small, continuous, enclosed | Functionalism, post-war |
| 2 | Dormer, brick gable, roof hatch, chimney | Murgårder |
| 3 | Bay window, corner tower | Frogner |
| 3 | Wood panelling and corner boards | Wooden suburbs |
| 3 | Arched industrial window | Akerselva |

## What we still need to measure

No reliable source was found for these numbers. Do not hard-code guesses as facts.

| Value | How to obtain it |
|---|---|
| Storey height by type and period | Divide measured eave height by floor count for 20-30 buildings; ground floors separately |
| Window size and spacing | Own photos with a known reference length |
| Relief depth of cornices and surrounds | A few hand measurements at street level |
| Colour palette | Own photos in even light, reduced to a fixed palette |
| Share of facades later stripped of ornament | Survey during the pilot. A figure of three in four appeared only in a search excerpt: Unverified |

## Useful references for contributors

| Source | Use |
|---|---|
| [Murbyen Oslo style guide](https://www.murbyenoslo.no/murbyens-stilarter) | Identify styles from neoclassicism to functionalism |
| [Murbyen Oslo source guide](https://www.murbyenoslo.no/finn-ut-mer-om-murgarden-din) | Find old photos and drawings of a building |
| Building case drawings (Saksinnsyn) | Dimensions and original facades. Login needed, and [copyright is unresolved](dataset-licensing-matrix.md): do not copy into the repository |
| [Oslobilder](https://oslobilder.no) | Historical photos; check the licence of each image |
