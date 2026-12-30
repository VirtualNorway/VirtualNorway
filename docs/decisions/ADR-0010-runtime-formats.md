# ADR-0010: GLB with quantisation, EXT meshopt and KTX2 for the web

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Files must be small, quick to decode and importable elsewhere.

**Decision drivers:** Phone memory; download; Unity compatibility.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| EXT meshopt + KTX2 | Tiny decoder, fast, both engines | Unity package experimental |
| Draco + KTX2 | Stable Unity package | 75 KB decoder, slower |
| KHR meshopt | Newer | Not in Unity glTFast |
| WebP textures | Small | Not in glTFast; uncompressed in GPU memory |
| Uncompressed only | Simplest | Too large for phones |

## Proposed decision

Web: quantisation, `EXT_meshopt_compression`, KTX2. Archive and Unity: uncompressed canonical GLB.

## Consequences

- **Gain:** Compression can change later without touching sources.
- **Trade-off:** Extra build tools.

## Outstanding

- **Questions:** Texture settings for brick.
- **Validation:** POC 07, 08.

## References

- [3D formats](../research/3d-formats.md#compression)
