# World manifest and delivery files

Status: **Proposed** ([ADR-0013](../decisions/ADR-0013-spatial-partitioning.md)). Schemas: [`world-manifest`](schemas/world-manifest.schema.json), [`tile-index`](schemas/tile-index.schema.json). Examples: [manifest](examples/world-manifest.json), [tile](examples/tile-index.json).

## Regions

`regions.json` on the main site lists the published regions, normally one per municipality ([ADR-0015](../decisions/ADR-0015-repository.md)). Each entry has: region ID, name, repository, manifest URL and bounding box. Its schema is written with the first viewer, not now.

- Each region has its own `world.json` and publishes on its own schedule.
- A tile on a municipal border can appear in several regions. The viewer shows the buildings of all of them and the terrain of the region listed first.
- `hides` only refers to buildings in the same region.
- If one region cannot be loaded, the others still work.

## Files in a region

```mermaid
flowchart TD
  M["world.json<br/>only fixed name"] --> T["tile index per zoom 15 tile"]
  M --> S["search index"]
  T --> G["terrain GLB"]
  T --> B["baseline GLB<br/>all simple buildings, merged"]
  T --> D["detailed building<br/>near.glb, mid.glb"]
  D --> R["record JSON<br/>facts, credits, sources"]
```

| Rule | Reason |
|---|---|
| All URLs are relative to `assetBase` | Moving to another host changes one value |
| Every file in a region except `world.json` has a content hash in its name | Old and new versions never mix; rollback is one file |
| `world.json` is requested with revalidation | GitHub Pages caches for 10 minutes and this cannot be configured |
| Each entry has size and SHA-256 | Progress display and integrity check |
| Matrices are 64-bit JSON numbers in the region frame | [Coordinate rule](coordinate-systems.md) |

## Loading order

1. `regions.json`, then `world.json` of regions near the camera, then indexes for nearby tiles.
2. Terrain and baseline for visible tiles, nearest first. **The scene is now usable.**
3. `mid` for detailed buildings in range, then `near` for the closest.
4. Anything beyond the memory budget is released, farthest first.

## Replacing a baseline building

The baseline always contains **every** building in the region. When a detailed model has finished loading, the viewer hides the IDs in its `hides` list by feature ID. If the model fails or is unloaded, the baseline building simply returns. There is never a hole.

This only works legally because the baseline contains no OpenStreetMap geometry; see [ADR-0012](../decisions/ADR-0012-baseline-footprints.md).

## Selection in merged geometry

Every baseline vertex carries `_FEATURE_ID_0`. The hit triangle gives the number, and the `features` array in the tile index maps it to the permanent building ID. Numbers may change with each build; IDs never do.

## Moving to 3D Tiles

The structure is deliberately close to 3D Tiles 1.1: GLB content, a transform per tile, feature IDs. A generator can later wrap the same files in a `tileset.json`. Move when merged geometry needs more than one level of detail, expected around central Oslo.
