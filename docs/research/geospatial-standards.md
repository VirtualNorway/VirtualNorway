# Geospatial standards for Virtual Norway

Research date 2026-12-30. Labels: **[M]** measured by us, **[A]** assumption or own calculation from unverified constants, no label = sourced. Measurements are reproduced by [`evidence/projection_check.py`](evidence/projection_check.py), which implements the UTM projection independently and compares it with [Kartverket's transformation service](https://ws.geonorge.no/transformering/v1/openapi.json) (v1.10.0). The two agreed to better than 0.001 mm at seven test points [M].

The decisions that follow from this are in [coordinate systems](../specifications/coordinate-systems.md).

## Reference systems that matter

| System | EPSG | Role |
|---|---|---|
| ETRS89 / EUREF89, geographic | [4258](https://epsg.io/4258); Norwegian realisation [10874](https://epsg.io/10874) | Official Norwegian datum, fixed to the Eurasian plate |
| EUREF89 / UTM 32N | [25832](https://epsg.io/25832) | Zone for [Oslo and southern Norway](https://geonorge.no/en/references/references/coordiante-systems) |
| EUREF89 / UTM 33N | [25833](https://epsg.io/25833) | Nordland and Troms; also used for nationwide products |
| EUREF89 / UTM 35N | [25835](https://epsg.io/25835) | Finnmark |
| NN2000:2018 height | [5941](https://epsg.io/5941) | Height system behind most existing data |
| NN2000:2025 height | [11394](https://epsg.io/11394) | Replaces 5941 |
| WGS84 geographic | 4326 | Web maps, GPS, GeoJSON |
| WGS84 geocentric (ECEF) | 4978 | 3D Tiles, CesiumJS |

### The height model changed in October 2026

Kartverket's [HREF page](https://www.kartverket.no/til-lands/posisjon/href-hoydereferansemodeller-og-transformasjonsmodeller) states that HREF2018B was official until 14 October 2026 and HREF2025A from that date. Differences reach 8 cm in Agder, Rogaland, Vestland and Møre og Romsdal; elsewhere, including Oslo, the models are described as approximately equal.

Consequence: "NN2000" alone is no longer a complete statement. Every stored height needs the vertical EPSG code it was delivered in. PROJ ships both grids ([listing](https://cdn.proj.org/files.geojson)); the [PROJ README](https://cdn.proj.org/no_kv_README.txt) gives CC BY 4.0 for HREF2018B. The licence entry for HREF2025A was not present there and is unverified.

### ETRS89 is not WGS84, but web formats pretend it is

ETRS89 follows the plate while WGS84 does not. Using published Eurasian plate rotation rates, the offset at Oslo is about 2.3 cm per year, roughly 0.9 m by the end of 2026 **[A]**. We found no Kartverket figure to confirm it. Kartverket's own service returns identical coordinates for 4258 and 4326 [M], which is the usual "null transformation".

[RFC 7946](https://www.rfc-editor.org/rfc/rfc7946) requires GeoJSON to use WGS84 longitude, latitude, and defines the optional third value as metres above the WGS84 *ellipsoid*. An NN2000 height placed in a GeoJSON coordinate would therefore be about 39 m wrong in Oslo.

## Measured effects

| Location | Zone | True north relative to grid north | Length distortion | Ellipsoid minus NN2000 |
|---|---|---|---|---|
| Bjørvika | 32 | 1.517° | −282 ppm | 39.10 m |
| Grünerløkka | 32 | 1.522° | −282 ppm | 39.10 m |
| Holmenkollen | 32 | 1.443° | −294 ppm | 39.39 m |
| Bergen | 32 | 3.197° (other side) | +103 ppm | 45.02 m |
| Oslo, wrong zone | 33 | 3.677° (other side) | +291 ppm | 39.10 m |
| Kirkenes | 33 | 14.152° | +3,671 ppm | 19.67 m |
| Kirkenes | 35 | 2.857° | −231 ppm | 19.67 m |

All values [M]; the geoid column used the service's `5942 → 4937` transformation.

What that means in practice:

| Effect | Size | Consequence |
|---|---|---|
| Grid north treated as true north, Oslo | 2.6 m sideways per 100 m | A 100 m building visibly misses its footprint |
| Grid metres treated as real metres, Oslo | 2.8 cm per 100 m; 28 cm per km | Negligible for a building, not for a city frame |
| Zone 33 used nationwide as if metric | 3.7 m per km at Kirkenes | A single national UTM frame cannot be the world frame |
| Flat ground instead of curved Earth | 0.10 m at 1.1 km, 2.4 m at 5.6 km, 9.7 m at 11 km, 39 m at 22 km | Pilot can be flat; all of Oslo cannot |
| Oslo geoid ignored | 0.29 m between Bjørvika and Holmenkollen | Convert heights properly at build time |

## Numeric precision

GPUs and glTF accessors use 32-bit floats. The spacing between representable values [M]:

| Magnitude | Example | Step |
|---|---|---|
| 6,642,407 | UTM northing in Oslo | 0.5 m |
| 598,032 | UTM easting in Oslo | 6.25 cm |
| 16,000 | City-wide local offset | 1 mm |
| 1,000 | Tile-local offset | 0.06 mm |

Real-world coordinates must never reach mesh vertices. Placement is computed in 64-bit, and only small local offsets reach the GPU.

## Formats

| Format | Use here | Reason |
|---|---|---|
| GeoJSON | Exchange of footprints and areas | Readable and diffable; WGS84 lon/lat only |
| GeoParquet, FlatGeobuf | Local build inputs | Fast columnar or indexed reads; binary, so not for hand-edited sources |
| Cloud-optimised GeoTIFF | Terrain and surface rasters | Delivered or easily converted; read by GDAL |
| 3D Tiles | Later runtime streaming | Uses ECEF frames; see [rendering research](rendering-engines.md) |
| CityJSON | Import and optional export | Compact semantic city model; see [3D formats](3d-formats.md) |
