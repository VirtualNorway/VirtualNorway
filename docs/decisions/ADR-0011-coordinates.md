# ADR-0011: ETRS89 placement, local metre models, east-north-up frames

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

GPU numbers are too coarse for map coordinates, and map grids distort: 1.5° and 28 cm/km in Oslo, 14° at Kirkenes in the national zone.

**Decision drivers:** Accuracy to a centimetre; all of Norway; simple for modellers.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Local ENU frames through ECEF | True metres and north, curvature correct, matches 3D Tiles | Slightly harder maths in the build |
| UTM 32 as world | Same as source data | Rotated and scaled; breaks at zone borders |
| UTM 33 national | One system | Large errors in the north |
| Web Mercator scene | Easy with web maps | Lengths doubled at 60° N |

## Proposed decision

Store longitude, latitude (EPSG:4258), height with vertical EPSG code, and heading. Build converts to 64-bit ENU matrices.

## Consequences

- **Gain:** One convention from Lindesnes to Nordkapp.
- **Trade-off:** Height conversion grid needed in the build.

## Outstanding

- **Questions:** PROJ support for the 2025 height model; Unity direction.
- **Validation:** POC 02, 08; test vectors.

## References

- [Specification](../specifications/coordinate-systems.md)
- [Measurements](../research/geospatial-standards.md)
