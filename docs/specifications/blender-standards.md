# Blender and export standards

Status: **Proposed** ([ADR-0006](../decisions/ADR-0006-blender.md), [ADR-0010](../decisions/ADR-0010-runtime-formats.md)). Evidence: [Blender research](../research/blender.md), [Unity research](../research/unity.md), [3D formats](../research/3d-formats.md).

## Version

**Blender 5.2 LTS, patch 5.2.3 or newer.** Earlier patches have a flaw that lets a crafted file run code without any script. CI rejects files saved by a newer *minor* version than the pinned one, because such files may not open correctly. Move to a new LTS once every one or two years, in one scripted migration.

## Scene

| Item | Rule |
|---|---|
| Units | Metric, 1 unit = 1 metre |
| Axes and origin | As defined in [coordinate systems](coordinate-systems.md); main facade faces −Y |
| Export collection | Everything to publish is in `EXPORT`. Guides, references and test objects stay outside |
| Object names | `{part}[-{detail}]`: `walls`, `roof`, `facade-front`, `ground-skirt` |
| Transforms | Applied (scale 1, rotation 0) on exported objects |
| Modifiers and Geometry Nodes | Allowed; evaluated at export. No external node groups |
| Linked libraries | Not allowed in submitted files. Append instead, so the file opens on its own |
| Paths | Relative, inside the package folder. CI rejects anything else: Blender would otherwise embed files from the reviewer's disk |
| Images | PNG or JPEG, in `textures/`, not packed. EXIF removed |
| Text blocks, Python drivers, add-on data | Not allowed |
| Cameras, lights, animation | Not exported |
| File size | Warning above 10 MB, rejected above 25 MB (also GitHub's browser upload limit) |

**Appending versus linking.** Linking the shared library would avoid copies, but a downloaded file would then open with missing materials. Appended library materials keep a `vn_material` property with their library ID and version, so the pipeline can still recognise and replace them centrally.

## Geometry

- Closed walls and roof when seen from outside; no interior faces, no back sides of walls.
- Normals point outwards. No duplicate or zero-area faces.
- Windows on Q3: recessed by 5–15 cm as geometry or as a normal-mapped panel. Do not cut separate window objects into hundreds of nodes; join static parts by material.
- Party walls against a neighbour are plain and carry no detail.
- Do not model trees, cars, signs with trademarks, people, or anything private.
- Curtains and generic dark glass only; never a view into a home.

## Materials

| Rule | Reason |
|---|---|
| Principled BSDF: base colour, metallic, roughness, normal, alpha | The subset that survives glTF, Three.js and Unity |
| At most 2 materials (landmark 4) | Each material costs a draw call |
| At most 2 UV sets | glTFast limit |
| No emission strength, sheen, IOR or volume that the look depends on | Not imported by Unity glTFast |
| Library material first, own texture second | Consistency and reuse |
| Textures: power of two, at most 2048 px, about 256 pixels per metre at street level **[H]** | Memory |
| No baked shadows or sunlight | Lighting is dynamic |

## Export profile

| Output | Made from | Contents | For |
|---|---|---|---|
| `canonical.glb` | `.blend` or recipe | Uncompressed, metres, Y up, PNG/JPEG textures | Unity, Blender, archive, input to the next steps |
| `near.glb` | canonical | Quantised, `EXT_meshopt_compression`, KTX2 | Web viewer |
| `mid.glb` | canonical | Same, simplified | Web viewer |
| far | canonical | Merged into the tile | Web viewer |

- Never used: Draco (kept as fallback), `KHR_meshopt_compression`, WebP, `MSFT_lod`.
- The building ID is stored in the root node name and `extras.vnId`; credit and licence in `asset.copyright`.
- Simplifiers and optimisers can drop names, `extras` and feature IDs by default. The build verifies them after each step.
- A model is exported by the project's script only. Personal exports are for local testing.
- Unity needs **no separate export**. Unity users take `canonical.glb` and rotate their world root once.
