# Unity as a consumer of the shared GLB

Research date: 2026-12-30. Labels: **[S]** read in source code or package metadata, **[I]** inference, **Unverified** not confirmed. Unity was **not started**; nothing here was tested in the editor. Blender measurements are in [blender.md](blender.md).

## Conclusions

1. **No dedicated Unity export is needed.** One GLB can serve Three.js and Unity if the profile below is followed.
2. Use **Unity glTFast** as the reference importer and URP as the reference pipeline.
3. Unity must stay outside CI and outside the core toolchain: Unity Personal may not be used with Unity Build Server.
4. Publish plain GLB plus, later, a small open C# package. Do not publish prefabs or AssetBundles as the primary format.

## Shared GLB profile

| Rule | Reason |
|---|---|
| Geometry in metres, Y up, Blender export defaults | Same file for both targets |
| No WebP; PNG or JPEG, or KTX2 | glTFast has no WebP support; three.js has |
| If meshopt is used: `EXT_meshopt_compression`, not `KHR_` | glTFast lists and implements only `EXT_` **[S]**. `KHR_` is a [release candidate](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_meshopt_compression/README.md) |
| At most two UV sets | glTFast shaders support two |
| Metallic-roughness materials; no emissive strength, sheen, IOR or volume that the look depends on | Not supported by glTFast import |
| Building ID in the node name **and** `extras`; other metadata in a separate JSON file | `extras` needs extra code in glTFast 6 |
| LOD as separate files or named nodes, not `MSFT_lod` | Neither glTFast, the Blender exporter nor three.js `GLTFLoader` handles it |
| An uncompressed GLB is the canonical build output; compressed files are derived from it | Works in Unity without optional packages |

## glTFast

| Item | Finding |
|---|---|
| Package | `com.unity.cloud.gltfast` |
| Latest | 6.22.0 (2026-12-12); 7.0.0-exp.2 (2026-12-17) is experimental ([registry](https://packages.unity.com/com.unity.cloud.gltfast)) |
| Recommended by the local editor | 6.21.0, from the package manifest of Unity 6000.7.1f1 **[S]** |
| Licence | [Apache-2.0](https://github.com/Unity-Technologies/com.unity.cloud.gltfast/blob/main/LICENSE.md) |
| Unity version | 6000.0 or newer, since 6.19.0 |
| Pipelines | URP, HDRP and Built-in |
| Import | Editor (to prefabs) and runtime |

Source unless noted: [feature list](https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@6.22/manual/features.html).

| Extension | glTFast 6 import | Needs |
|---|---|---|
| `KHR_draco_mesh_compression` | Yes | `com.unity.cloud.draco` 5.6.0, Apache-2.0 |
| `KHR_texture_basisu` (KTX2) | Yes | `com.unity.cloud.ktx` 3.8.0, Apache-2.0 |
| `EXT_meshopt_compression` | Yes | `com.unity.meshopt.decompress`: latest **0.3.0-exp.1**, under [Unity's terms](https://docs.unity3d.com/Packages/com.unity.meshopt.decompress@0.3/license/LICENSE.html), not an open-source licence |
| `KHR_mesh_quantization`, `KHR_texture_transform`, `KHR_materials_unlit`, `KHR_materials_clearcoat`, `KHR_materials_variants` | Yes | – |
| `EXT_mesh_gpu_instancing` | Yes, without custom attributes such as `_ID` | – |
| `KHR_materials_transmission`, `ior`, `specular`, `sheen`, `volume` | Planned; transmission is approximated | – |
| `KHR_materials_emissive_strength`, `anisotropy`, `iridescence` | No | – |
| `EXT_texture_webp` | No, reported as an explicit error | – |

If Unity users should not depend on an experimental package, offer Draco or uncompressed files next to the meshopt files. **[I]**

### Runtime and editor import

| | Editor | Runtime |
|---|---|---|
| Result | Prefab in the asset database | GameObjects from a URL or bytes |
| Good for | Fixed scenes, lightmaps, colliders | Streaming the current catalogue |
| Watch for | Assets must be re-imported on update | Shader variants must be included in the build ([project setup](https://github.com/Unity-Technologies/com.unity.cloud.gltfast/blob/main/Packages/com.unity.cloud.gltfast/Documentation~/ProjectSetup.md)); GPU uploads run on the main thread; resources must be disposed ([runtime guide](https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@6.22/manual/ImportRuntime.html)) |

### Metadata

glTFast 6 reads `extras` through an add-on class and Newtonsoft JSON ([guide](https://github.com/Unity-Technologies/com.unity.cloud.gltfast/blob/main/Packages/com.unity.cloud.gltfast/Documentation~/UseCaseCustomExtras.md)). Version 7 adds raw JSON access and a `Metadata` assembly, but also renames namespaces ([changelog](https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@7.0/changelog/CHANGELOG.html)). A sidecar JSON keyed by building ID avoids both. With GPU instancing, per-instance `extras` disappear already at export (measured in [blender.md](blender.md#measurements)).

## Coordinates

glTFast converts handedness by **inverting X** ([upgrade guide](https://github.com/Unity-Technologies/com.unity.cloud.gltfast/blob/main/Packages/com.unity.cloud.gltfast/Documentation~/UpgradeGuides.md), confirmed in `Jobs.cs` **[S]**). UnityGLTF does the same: its conversion scale is `(-1, 1, 1)` ([source](https://github.com/KhronosGroup/UnityGLTF/blob/main/Runtime/Plugins/GLTFSerialization/Schema/SchemaExtensions.cs)).

| Direction | Blender | glTF, Three.js | Unity after import |
|---|---|---|---|
| East | +X | +X | **−X** |
| Up | +Z | +Y | +Y |
| North | +Y | −Z | **−Z** |

The geometry is not mirrored, but it is turned 180° from the usual Unity layout (east +X, north +Z). Rotate the **world root 180° around Y** once. Do not change the files. The Unity column is calculated from source code; confirm it with one test import.

Large coordinates are a separate problem: positions must be relative to a local tile origin, because Unity transforms are single precision. **[I]**

## glTFast and UnityGLTF

| | glTFast | UnityGLTF |
|---|---|---|
| Version | 6.22.0 | 2.25.1 (2026-11-27) |
| Maintainer | Unity | Khronos Group |
| Licence | Apache-2.0 | MIT |
| Focus, in UnityGLTF's own words | Performance, strict standards, better HDRP support | Flexibility, plugins, experimental extensions |
| `KHR_materials_*` import | Partial | Broad, including ior, volume, sheen, emissive strength |
| `MSFT_lod` | Not investigated | Import and export |
| Generate colliders in the editor importer | No option found **[S]** | Yes **[S]** |
| Generate lightmap UVs | Yes **[S]** | Yes **[S]** |
| WebP import | No | Not listed |

Sources: [UnityGLTF README](https://github.com/KhronosGroup/UnityGLTF#readme), [glTFast editor settings](https://github.com/Unity-Technologies/com.unity.cloud.gltfast/blob/main/Packages/com.unity.cloud.gltfast/Editor/Scripts/EditorImportSettings.cs), [UnityGLTF importer](https://github.com/KhronosGroup/UnityGLTF/blob/main/Editor/Scripts/GLTFImporter.cs). Both can coexist in a project, and each file can choose its importer. Following the profile above keeps files usable in either.

## Unity-specific features

| Feature | Approach |
|---|---|
| LOD | A small script builds an `LODGroup` from separate LOD files. Unity's automatic [Mesh LOD](https://docs.unity3d.com/Manual/lod/mesh-lod-generate-lods.html) is documented for the model importer; support for glTF importers is **Unverified** |
| Colliders | Add `MeshCollider` or box colliders in the helper package. Runtime mesh colliders need readable meshes, which glTFast 6 discards unless `GLTFAST_KEEP_MESH_DATA` is set |
| Lightmap UVs | Generate at editor import. Do not ship a second UV set for them |
| Render pipeline | URP. The Built-in pipeline has been deprecated since 6.5 but remains supported through the 6.7 LTS lifecycle ([Unity strategy](https://unity.com/topics/render-pipelines-strategy-for-2026)) |

## Unity version and licence

- [Unity 6.7 LTS](https://unity.com/blog/unity-6.7-lts-is-now-available) was released in December 2026 with two years of support. The local 6000.7.1f1 has the matching version number.
- glTFast 6.19 and later runs on Unity 6.0 or newer, so 6.0 is the lowest sensible target.

[Editor terms](https://unity.com/legal/editor-terms-of-service/software), updated 2026-11-16:

| Rule | Consequence |
|---|---|
| Personal requires total finances of at most USD 200,000 over 12 months | Fine for individuals. An organisation behind the project must check its own total, including funding |
| "You may not use Unity Build Server with the Unity Personal tier" | No zero-cost Unity CI. Automated builds, tests and agent-run tasks are named as automated use |
| Work from different tiers may not be combined when developed at the same time | Risk for shared Unity *projects* with mixed licences. Whether it touches a C# package or GLB files is a legal question: **Unverified** |

Unity Pro is listed at USD 2,310 per seat per year ([pricing](https://unity.com/products/pricing-updates)). No contributor should need a Unity licence to add a building.

## Recommended validation without Unity in CI

1. CI checks every GLB against the profile: allowed extensions, UV sets, image formats.
2. A volunteer imports a fixed set of sample buildings before each release, using their own Unity seat, and records the versions.
3. One of the samples is an asymmetric axis marker that proves east, north and up.

## Unverified

- Everything visual: material match between Three.js and URP, import times and memory use.
- Whether `KHR_meshopt_compression` works in any glTFast version. It is absent from the feature list, the extension source and the parts of the 7.0 changelog that were read.
- Unity 7 compatibility.
