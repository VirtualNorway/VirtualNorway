# 3D formats

Research date: 2026-12-30. Scope: which formats to author, store, exchange and deliver. Engine choice and streaming are in [rendering-engines.md](rendering-engines.md); coordinates are in [geospatial-standards.md](geospatial-standards.md).

**Labels.** Unlabelled statements with a link are verified facts. **[M]** calculated here. **[A]** assumption. **[H]** hypothesis needing an experiment. **Unverified** means we looked and could not confirm.

## Recommendation

| Role | Format | Confidence |
|---|---|---|
| Editable source | `.blend` or script, plus metadata in JSON | High |
| Canonical exchange asset | Uncompressed glTF 2.0 GLB, metres, local origin, standard PBR | High |
| Web and Unity runtime delivery | Generated GLB with quantisation, `EXT_meshopt_compression` and KTX2 | Medium |
| City-scale streaming | 3D Tiles 1.1 with GLB content, generated | High |
| Semantic city data | CityJSON 2.0 for import and optional export | Medium |
| Avoid as canonical | FBX, OBJ, USD | High |

**Can one GLB serve Three.js and Unity? Yes, with limits.** The uncompressed GLB is safe in both. The compressed GLB works in both when Unity has two extra packages, one of which is still experimental. Always keep the uncompressed file so compression can be changed later.

## Formats compared

| Format | Status and openness | Strengths | Weaknesses | Use |
|---|---|---|---|---|
| **glTF 2.0 / GLB** | [Current version](https://registry.khronos.org/glTF/); open Khronos standard | [Metres, right-handed, Y up](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html), PBR, loads directly | Delivery format: no modifiers or history | Canonical exchange and delivery |
| **3D Tiles 1.1** | [OGC community standard](https://docs.ogc.org/cs/22-025r4/22-025r4.html) | Hierarchical detail, metadata, GLB content | Needs a runtime and a build step | City scale |
| **CityJSON 2.0** | [Living standard, 2.0.1, CC0](https://www.cityjson.org/specs/2.0.1/) | Compact semantic city model with LoD | Not a rendering format | Import, optional export |
| **CityGML 3.0** | [OGC standard](https://docs.ogc.org/is/20-010/20-010.html) | Reference data model for 3D cities | Verbose GML; harder to process | Import only |
| **USD** | Open source, [26.11](https://pypi.org/project/usd-core/) | Layers and composition for large productions | Heavy; Unity's importer stopped at [1.0.0-pre.2, 2024-09](https://packages.unity.com/com.unity.importer.usd) | Not now |
| **FBX** | Autodesk; the file format is [not documented](https://help.autodesk.com/cloudhelp/2016/ENU/FBX-Developer-Help/files/GUID-274163DA-9E89-4DCC-8AF6-10B0C498582E.htm) | Built-in Unity import | Closed SDK, poor to validate | Accept on request only |
| **OBJ** | Plain text, very old | Universal | No scene hierarchy, units or PBR in the base format **[A]** | Accept as input only |

### Versions to watch

- **glTF 2.1** was announced in June 2026 as a [backward-compatible revision for large composed scenes](https://www.khronos.org/blog/introducing-gltf-2.1-with-complex-scenes), with external assets, bounding volumes and unique IDs. Sources conflict on ratification, but Khronos' own [registry](https://registry.khronos.org/glTF/) still names 2.0 as current. Do not build on 2.1 yet.
- **3D Tiles 2.0** is [unreleased and changing](https://github.com/CesiumGS/3d-tiles/blob/main/next/2.0/CHANGES.md). It replaces `tileset.json` with a glTF 2.1 file. CesiumJS 1.148.1 has [early loading support](https://github.com/CesiumGS/cesium/blob/main/CHANGES.md). Since tiles are generated, moving later means regenerating, not remodelling.

## Support by target

| Format | Three.js r188 | Unity | CesiumJS | Babylon.js | Blender |
|---|---|---|---|---|---|
| GLB | [Built-in add-on](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/loaders/GLTFLoader.js) | [glTFast 6.22](https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@6.22/manual/features.html), Apache-2.0 | Yes | Yes | Yes, see [Blender research](blender.md) |
| 3D Tiles 1.1 | [`3d-tiles-renderer`](https://github.com/NASA-AMMOS/3DTilesRendererJS) | [Cesium for Unity](https://github.com/CesiumGS/cesium-unity) 1.28.0, Apache-2.0 | Native | [Same NASA library](https://doc.babylonjs.com/features/featuresDeepDive/geospatial/loading3dTiles/) | No **[A]** |
| FBX | [Add-on](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/loaders/FBXLoader.js) | [Built in](https://docs.unity3d.com/Manual/3D-formats.html) | No **[A]** | No **[A]** | Yes |
| OBJ | [Add-on](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/loaders/OBJLoader.js) | [Built in](https://docs.unity3d.com/Manual/3D-formats.html) | Convert first | Yes **[A]** | Yes |
| USD | [Add-on](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/loaders/USDLoader.js) | Pre-release package | No **[A]** | Unverified | Yes |
| CityJSON | [Third-party loader](https://www.npmjs.com/package/cityjson-threejs-loader), last release 2023-07 | Convert first | Convert first | Convert first | Add-on, unverified |

## glTF extensions

| Extension | Khronos status | Three.js r188 | Unity glTFast 6.22 | Decision |
|---|---|---|---|---|
| `KHR_mesh_quantization` | [Ratified](https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md) | Yes | Yes | Use in delivery files |
| `EXT_meshopt_compression` | Ratified | Yes | Yes, with [extra package](https://docs.unity3d.com/Packages/com.unity.meshopt.decompress@0.3/changelog/CHANGELOG.html) | **Use in delivery files** |
| `KHR_meshopt_compression` | [Release candidate](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_meshopt_compression/README.md) | Yes | **Not listed**, nor in 7.0.0-exp.2 | Avoid until glTFast lists it |
| `KHR_draco_mesh_compression` | Ratified | Yes, with decoder | Yes, with extra package | Fallback |
| `KHR_texture_basisu` | Ratified | Yes, with `KTX2Loader` | Yes, with extra package | **Use in delivery files** |
| `EXT_texture_webp` | Ratified | Yes | **Not supported** | Avoid in shared files |
| `EXT_mesh_gpu_instancing` | Ratified | Yes | Yes, without custom instance attributes | Trees and street furniture |
| `KHR_materials_variants` | Ratified | Third-party plugin | Yes | Avoid; separate files are simpler |
| `MSFT_lod` | Vendor extension | Not listed | Listed as not investigated | **Avoid**; one file per level |
| `EXT_mesh_features`, `EXT_structural_metadata` | [Draft](https://github.com/CesiumGS/glTF/blob/3d-tiles-next/extensions/2.0/Vendor/EXT_mesh_features/README.md), outside the Khronos list | Through `3d-tiles-renderer` | Not listed | Tiles only, optional extension |

Three.js entries come from the [`GLTFLoader` source](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/loaders/GLTFLoader.js), Unity entries from the [glTFast feature list](https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@6.22/manual/features.html).

## Compression

### The safe combination

`KHR_mesh_quantization` + `EXT_meshopt_compression` + `KHR_texture_basisu`

| Runtime | Needs |
|---|---|
| Three.js | `MeshoptDecoder` and `KTX2Loader`, both shipped with Three.js |
| Unity | glTFast 6.22.0, `com.unity.meshopt.decompress` 0.3.0-exp.1 (**experimental**) and `com.unity.cloud.ktx` 3.8.0 |

The same mesh combination is used for the nationwide Dutch [3DBAG tiles](https://docs.3dbag.nl/en/delivery/webservices/).

If the experimental Unity package is unacceptable, use Draco instead; its Unity package has a stable 5.6.0. Or let Unity import the uncompressed GLB in the Editor and use its own compression, which is the better path for a packaged Unity build **[A]**.

| | Meshopt | Draco |
|---|---|---|
| Decoder size, gzip **[M]** | 8 KB | 75 KB (WebAssembly and wrapper) |
| Decoding | Specification claims about [1 GB/s on modern desktops](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_meshopt_compression/README.md) | Three.js docs note [extra decoding time](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/loaders/DRACOLoader.js) on the client |
| Transfer | Designed to be compressed again by gzip or Brotli | Already dense |
| Data covered | Any buffer: geometry, animation, instances | Mesh geometry |

Meshopt's transfer benefit depends on the host compressing `.glb` files. GitHub Pages does compress `.glb` with gzip ([measured](github-platform.md#3-github-pages)).

### Accuracy cost of quantisation

glTF Transform and gltfpack both default to 14-bit positions ([source](https://github.com/donmccurdy/glTF-Transform/blob/main/packages/functions/src/quantize.ts), [source](https://github.com/zeux/meshoptimizer/blob/master/gltf/gltfpack.cpp)). Step size by object extent **[M]**:

| Extent | 14 bits | 16 bits |
|---|---|---|
| 50 m building | 3 mm | 0.8 mm |
| 100 m building | 6 mm | 1.5 mm |
| 250 m tile | 15 mm | 3.8 mm |
| 500 m tile | 31 mm | 7.6 mm |

Use 14 bits for buildings and 16 bits for tiles. This is well below expected survey error **[A]**, but the canonical GLB must stay unquantised so errors do not accumulate.

### Textures

KTX2 keeps textures compressed in GPU memory; PNG, JPEG and WebP do not. That matters more than download size on phones.

| Mode | Use | Source |
|---|---|---|
| ETC1S | Base colour, simple surfaces; smallest | [Khronos artist guide](https://github.com/KhronosGroup/3D-Formats-Guidelines/blob/main/KTXArtistGuide.md) |
| UASTC | Normal and packed roughness/metalness maps; larger | Same |

Use dimensions divisible by four, preferably powers of two **[A]**. Look for block artefacts on brick and signs before fixing the settings **[H]**.

## Tools

All are free and run locally or in CI.

| Tool | Version, date, licence | Use |
|---|---|---|
| [glTF Transform](https://github.com/donmccurdy/glTF-Transform) | 4.5.1, 2026-09-28, MIT | Main pipeline: inspect, edit, compress. Writes the `EXT` meshopt variant. Knows `EXT_mesh_features` and `EXT_structural_metadata` |
| [gltfpack](https://github.com/zeux/meshoptimizer/blob/master/gltf/README.md) | 1.3.0, 2026-09-25, MIT | Fast optimisation and simplification |
| [KTX-Software](https://github.com/KhronosGroup/KTX-Software/releases) | 4.4.2 stable, 2025-10-04; 5.0.0-rc2, 2026-08-17 | KTX2 encoding with `ktx create`. glTF Transform requires the `ktx` command from [4.4.0 or newer](https://github.com/donmccurdy/glTF-Transform/blob/main/packages/cli/src/transforms/toktx.ts) |
| [3d-tiles-tools](https://github.com/CesiumGS/3d-tiles-tools) | 0.5.4, 2026-07-15, Apache-2.0 | Merge, combine, upgrade and convert tilesets |
| [pg2b3dm](https://github.com/Geodan/pg2b3dm) | 2.28.0, 2026-10-01, MIT | PostGIS to 3D Tiles 1.1 with implicit tiling and feature metadata |
| [Tyler](https://github.com/3DGI/tyler) | 1.0.0-alpha9, 2026-12-14, Apache-2.0 | CityJSON to 3D Tiles 1.1 with metadata and meshopt |
| [py3dtiles](https://py3dtiles.org/main/) | 12.1.1, 2026-03-20, Apache-2.0 | Python library; its converter handles point clouds, not city models |
| [cjio](https://github.com/cityjson/cjio) | 0.10.1, 2025-05-09, MIT | CityJSON processing |
| [citygml-tools](https://github.com/citygml4j/citygml-tools) | 2.5.0, 2026-04-19, Apache-2.0 | CityGML to and from CityJSON |

### Defaults that destroy building identity

| Tool | Risk | Setting |
|---|---|---|
| gltfpack | Merges meshes and removes nodes; drops `extras` and unknown extensions, including feature metadata ([docs](https://github.com/zeux/meshoptimizer/blob/master/gltf/README.md)) | `-kn -km -ke`. It does keep `_FEATURE_ID_n` and `_BATCHID` |
| gltfpack | `-cz` or `-ce khr` writes the variant Unity does not list | Use `-c` or `-cc` |
| glTF Transform `optimize` | [Simplifies, flattens, joins, merges materials and prunes attributes](https://github.com/donmccurdy/glTF-Transform/blob/main/packages/cli/src/cli.ts) by default | Run explicit steps instead |

CI should check after optimisation that every building ID still exists.

### Generating 3D Tiles without paid services

| Input | Route |
|---|---|
| Existing GLB files | A project script writes `tileset.json` with bounds, transforms and error values. Simplest first step |
| Footprints and heights | PostGIS and pg2b3dm, or generated CityJSON and Tyler |
| Mixed | Generate separately, then `3d-tiles-tools merge` |

Points to handle: 3D Tiles 1.1 is Z-up and its runtimes [rotate Y-up glTF content](https://github.com/CesiumGS/3d-tiles/tree/main/specification#gltf-transforms); pg2b3dm outputs global coordinates unless told to [keep the projection](https://github.com/Geodan/pg2b3dm#readme), which it supports for implicit tiling only.

Cesium ion is not required by any of these routes.

## Keeping buildings selectable in merged files

| Layer | Content |
|---|---|
| Vertex attribute | `_FEATURE_ID_0`, a small integer per building |
| Lookup | `EXT_structural_metadata`, or a JSON file beside the tile mapping integer to permanent ID |
| Metadata | Separate building record, loaded on selection |

The JSON sidecar is easier to read, compare and use from Unity. Store the integers as described in `EXT_mesh_features` so both options remain open.

Whether glTFast exposes `_FEATURE_ID_0` to Unity scripts is **unverified**; its feature list does not mention custom vertex attributes. Individual GLBs avoid the problem because each building is a node.

## Level of detail: two opposite conventions

In CityGML and CityJSON a **higher** number means **more** detail. In games LOD0 is the **most** detailed. Mixing them will cause errors.

| CityGML 3.0 level | Building | Source |
|---|---|---|
| LOD0 | Footprint, roof print or floor plan | [OGC 20-010](https://docs.ogc.org/is/20-010/20-010.html) |
| LOD1 | Block model | Same |
| LOD2 | Generalised shape; balconies and dormers usually left out | Same |
| LOD3 | All available shape detail | Same |
| LOD4 | Removed in 3.0. Interiors can now exist at every level | Same |

CityJSON also allows refined values such as [`2.2`](https://www.cityjson.org/specs/2.0.1/), following TU Delft's scheme.

**Proposal:** use "LoD 1.2" or "LoD 2.2" only for source geometry, and names rather than numbers for delivery: `near`, `mid`, `far`. Semantic detail and runtime detail are different things: a building may have an LoD 3 source and all three runtime files.

## Asset rules that follow

1. One canonical GLB per building and runtime level, uncompressed.
2. Metres, Y up, origin at a documented local anchor. No map coordinates in vertices.
3. Core PBR only. Any extension must be on an allow list.
4. PNG or JPEG textures in the canonical file; KTX2 is generated.
5. Permanent building ID in the root node's `extras`. Three.js [copies `extras` to `userData`](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/loaders/GLTFLoader.js), and glTFast can [read it through its add-on API](https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@6.22/manual/features.html).
6. Never edit generated files.

## Experiments to run first

1. One building through the full compression chain into Three.js and a Unity build, compared visually and by dimensions.
2. ETC1S against UASTC on brick, glass and signage.
3. Meshopt against Draco: file size after transfer and load time on a phone.
4. A hand-written `tileset.json` around ten GLBs, opened in `3d-tiles-renderer`, CesiumJS and Cesium for Unity.

## Unverified

- Final ratification date of glTF 2.1; sources disagree.
- Custom vertex attributes in glTFast.
- Stability of the experimental Unity meshopt package in production.
- KTX2 behaviour across all Unity build targets; see [Unity research](unity.md).
