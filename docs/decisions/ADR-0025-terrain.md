# ADR-0025: Error-simplified mesh tiles from DTM1

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Ground must fit buildings, quays and streets.

**Decision drivers:** Edges; one pipeline; Unity.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| GLB mesh tiles | Vertical edges, reusable | Larger than heightmaps |
| Height tiles | Small, streamable | No vertical edges |
| Quantized-mesh | Efficient | Extra format, weak Unity support |

## Proposed decision

Mesh tiles, 0.25 m target error, shared edges with skirts.

## Consequences

- **Gain:** Same loader as buildings.
- **Trade-off:** Nationwide streaming may need another form.

## Outstanding

- **Questions:** Size at this error.
- **Validation:** POC 04.

## References

- [Terrain](../architecture/terrain-and-environment.md)
