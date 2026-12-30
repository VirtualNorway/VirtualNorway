# ADR-0008: One canonical GLB for all engines

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Blender, Three.js and Unity should share one model.

**Decision drivers:** Model once; no duplicated storage; no engine dependency.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| One canonical GLB, derived web files | Single result, open format | Restricted material features |
| Export per engine | Best per engine | Double work, drift |
| USD as centre | Strong composition | Unity importer stalled in preview; heavy for web |

## Proposed decision

The pipeline makes one uncompressed `canonical.glb`. Web files derive from it. Others import it directly.

## Consequences

- **Gain:** Other engines follow for free.
- **Trade-off:** Lowest common denominator in materials.

## Outstanding

- **Questions:** None blocking.
- **Validation:** POC 08.

## References

- [3D formats](../research/3d-formats.md)
- [Modelling](../architecture/modelling-architecture.md#one-model-several-engines)
