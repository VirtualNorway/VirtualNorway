# ADR-0013: Zoom 15 tiles with merged baseline and separate detailed buildings

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Thousands of simple neighbours surround even a small pilot; detailed buildings must be replaceable and selectable.

**Decision drivers:** Few requests and draw calls; selectable; cacheable; simple first loader.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Merged baseline per tile + GLB per detailed building | Simple, few files | One detail level for baseline |
| One GLB per building for all | Trivial | Thousands of requests |
| 3D Tiles from the start | Standard streaming | More tooling before it is needed |
| Neighbourhood packages | Readable | Uneven sizes, borders change |

## Proposed decision

Fixed Web Mercator zoom 15 squares as keys. Feature IDs in merged meshes. Hide baseline buildings when the detailed one has loaded.

## Consequences

- **Gain:** Close to 3D Tiles 1.1, so migration is a build change.
- **Trade-off:** Own loader until then.

## Evidence

The [tiled demo](../research/roa-demo.md#tiled-version) uses this grid: 43 tiles load and unload smoothly, and a tile can be added without changing its neighbours. It does not test GLB, feature IDs or hiding buildings.

## Outstanding

- **Questions:** Exact thresholds.
- **Validation:** POC 09, 14.

## References

- [Delivery](../specifications/world-delivery.md)
- [Rendering](../research/rendering-engines.md#when-to-use-which-delivery-unit)
