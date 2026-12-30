# ADR-0004: Three.js with WebGL 2

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

The viewer needs street-level quality, small downloads and control of loading.

**Decision drivers:** Size; look; contributor familiarity; no lock-in.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Three.js | 199 KB compressed, largest ecosystem, free scene control | Geography and streaming assembled by us |
| CesiumJS | Globe, streaming and precision built in | 1,787 KB, globe-first |
| Babylon.js | Complete engine | Fewer geographic add-ons |
| MapLibre or deck.gl | Maps with little code | Not a street-level world |
| Godot web | Full engine | Large, no C# or WebGPU on web |

## Proposed decision

Three.js with `WebGLRenderer`. Pin the version. Reconsider WebGPU when Three.js no longer calls it experimental.

## Consequences

- **Gain:** Small, flexible; the same choice as the Dutch 3DBAG viewer.
- **Trade-off:** We own loading, memory and precision code.

## Outstanding

- **Questions:** Version: r188 has a security fix but some add-ons do not declare support yet.
- **Validation:** POC 02 and 14.

## References

- [Rendering engines](../research/rendering-engines.md)
- [Viewer](../architecture/viewer.md)
