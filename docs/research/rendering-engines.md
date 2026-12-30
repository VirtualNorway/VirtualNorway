# Rendering engines

Research date: 2026-12-30. Scope: which web engine, which framework, and which streaming, precision and picking techniques suit the Oslo pilot and its growth. Asset formats and compression are in [3d-formats.md](3d-formats.md).

**Labels.** Unlabelled statements with a link are verified facts. **[M]** measured or calculated here. **[A]** assumption. **[H]** hypothesis needing an experiment. **Unverified** means we looked and could not confirm.

## Recommendation

| Question | Answer | Confidence |
|---|---|---|
| Engine | Three.js with `WebGLRenderer`; keep `WebGPURenderer` as a later switch | High |
| Three.js or CesiumJS? | Three.js. Reconsider only if a true globe with national terrain and imagery becomes the core product | High |
| React? | No. Plain TypeScript for the scene; any small UI library may be added around it | High |
| 3D Tiles runtime | `3d-tiles-renderer` when hierarchical detail is needed, not in the first pilot | High |
| Individual GLBs | For hand-made buildings, up to roughly 100 loaded at once **[H]** | Medium |
| Tile-grouped GLBs | For the generated baseline city, from day one | Medium |
| 3D Tiles 1.1 | When more than one level of merged detail is needed, expected at central Oslo **[H]** | Medium |

The hypothesis "TypeScript, Vite, Three.js, static files, GLB" holds. One correction: even a pilot with 10 to 100 detailed buildings sits among thousands of simple neighbours. Those neighbours should never be one file each.

## Three.js status

| Topic | Finding |
|---|---|
| Release | r188, npm `0.188.0`, 2026-12-21, MIT ([npm](https://www.npmjs.com/package/three)). r186 to r188 were tagged 5 to 7 weeks apart ([releases](https://github.com/mrdoob/three.js/releases)) |
| `WebGLRenderer` | Still maintained and the project's recommended choice for pure WebGL 2 applications, but no large new features are planned ([manual](https://threejs.org/manual/pages/webgpurenderer.html)) |
| `WebGPURenderer` | Falls back to WebGL 2 automatically. The manual still calls it experimental and warns of missing features or lower performance in some scenes ([manual](https://threejs.org/manual/pages/webgpurenderer.html)) |
| TSL | Shader language that compiles to WGSL or GLSL. `ShaderMaterial`, `onBeforeCompile` and `EffectComposer` do not work in `WebGPURenderer` ([manual](https://threejs.org/manual/pages/webgpurenderer.html)) |
| Many-mesh performance | One user test in May 2026 (r183, 4,000 meshes) measured about twice the CPU time of `WebGLRenderer`, on both backends ([forum](https://discourse.threejs.org/t/webgpurenderer-2x-slower-cpu-and-5-10x-slower-first-frame-than-webglrenderer-on-many-mesh-scenes-r183-same-on-both-backends/91904)). Single report, not reproduced here |
| `GLTFLoader` | Supports Draco, both meshopt extensions, quantisation, KTX2, WebP, AVIF and GPU instancing. `KHR_materials_variants` needs a third-party plugin; `MSFT_lod` is not listed ([source](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/loaders/GLTFLoader.js)) |

### Ecosystem lag

Pin exact versions. On the research date the newest Three.js was outside the declared range of several companions:

| Package | Version, date, licence | Declared `three` range |
|---|---|---|
| [3d-tiles-renderer](https://www.npmjs.com/package/3d-tiles-renderer) | 0.5.5, 2026-12-15, Apache-2.0 | `>=0.167.0` |
| [three-mesh-bvh](https://www.npmjs.com/package/three-mesh-bvh) | 0.10.1, 2026-12-09, MIT | `>=0.159.0` |
| [@takram/three-atmosphere](https://www.npmjs.com/package/@takram/three-atmosphere) | 0.19.1, 2026-05-06, MIT | `>=0.170.0` |
| [postprocessing](https://www.npmjs.com/package/postprocessing) | 6.39.6, 2026-11-01, Zlib | `<0.188.0`, so r188 is excluded |
| [Giro3D](https://www.npmjs.com/package/@giro3d/giro3d) | 3.1.0, 2026-12-22, MIT | `<0.187.0` |
| [iTowns](https://www.npmjs.com/package/itowns) | 2.47.0, 2026-12-08, CeCILL-B or MIT | `^0.182.0` |

Starting on 0.187.0 is the low-friction choice if post-processing is used.

### Objects for many buildings

| Class | What it does | Picking | Level of detail | Limits |
|---|---|---|---|---|
| `Mesh` | One building, one or more draw calls | Direct | [`LOD`](https://github.com/mrdoob/three.js/blob/r188/src/objects/LOD.js) switches by distance | Draw calls grow with every building |
| [`InstancedMesh`](https://github.com/mrdoob/three.js/blob/r188/src/objects/InstancedMesh.js) | Same geometry, many positions | Returns `instanceId`; tests every instance | None built in | Trees and lamps, not unique buildings |
| [`BatchedMesh`](https://github.com/mrdoob/three.js/blob/r188/src/objects/BatchedMesh.js) | Different geometries, one material | Returns `batchId` | None built in, but `setGeometryIdAt` can swap geometry | Per-instance culling, colour and visibility are built in; all geometries need the same attributes |
| Merged geometry | One mesh with an ID per vertex | Read the ID from the hit triangle | Per tile only | Hiding one building needs shader or index work |

- `BatchedMesh` relies on `WEBGL_multi_draw`. MDN's data lists Firefox as [not supporting it](https://github.com/mdn/browser-compat-data/blob/main/api/WEBGL_multi_draw.json), and Three.js then [loops over individual draws](https://github.com/mrdoob/three.js/blob/r188/src/renderers/WebGLRenderer.js). Merged geometry is therefore the safer baseline.
- [`@three.ez/batched-mesh-extensions`](https://github.com/agargaro/batched-mesh-extensions) adds a spatial index and per-instance LOD to `BatchedMesh` (0.0.12, MIT). Too young to depend on **[A]**.

## Browser support

| | WebGL 2 | WebGPU |
|---|---|---|
| Global usage with support | [97.26%](https://caniuse.com/webgl2) | [86.74% full, 3.25% partial](https://caniuse.com/webgpu) |
| Chrome, Edge | Yes | Yes on Windows (x86/x64), macOS and ChromeOS; Linux depends on hardware; Windows on ARM behind a flag |
| Chrome on Android | Yes | Android 12+ on ARM, Qualcomm and Intel GPUs; Imagination from Android 16; Samsung Xclipse pending |
| Safari, iOS | Yes | Default from version 26 |
| Firefox | Yes | Windows and Apple Silicon only; Android off by default |

WebGPU rows come from the working group's [implementation status page](https://github.com/gpuweb/gpuweb/wiki/Implementation-Status), which carries no date. WebGPU can improve the experience but cannot be required.

### Mobile memory

No published iOS limit was found, and MDN states that WebGL [cannot report available video memory](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices). Evidence that the limit is real:

- An open WebKit report describes texture-heavy WebGL pages being killed and reloaded in a loop, [without a usable warning to the page](https://bugs.webkit.org/show_bug.cgi?id=300782). A WebKit developer asked for a reproduction of the claim that iOS allows far less than Android.
- An older report describes crashes on iPhone X and iPhone 11 after uploading [one to four huge textures](https://bugs.webkit.org/show_bug.cgi?id=241478).

Consequences: compressed textures, a hard cache limit, a lighter mobile profile, and no automatic reload into the same heavy view. Any figure in megabytes is a hypothesis until tested on real phones.

## Engine comparison

| Engine | Version, date, licence | Strengths here | Weaknesses here | Verdict |
|---|---|---|---|---|
| [Three.js](https://github.com/mrdoob/three.js) | r188, 2026-12-21, MIT | Free scene control, small core, largest set of relevant add-ons | Geospatial, streaming and precision must be assembled | **Use** |
| [CesiumJS](https://github.com/CesiumGS/cesium) | 1.148.1, 2026-12-02, Apache-2.0 | Globe, terrain, 3D Tiles, 64-bit positions and feature picking built in | About 9 times larger bundle; ECEF-first; less freedom in look and street-level feel **[A]** | Fallback for a national globe |
| [Babylon.js](https://github.com/BabylonJS/Babylon.js) | 9.40.0, 2026-12-14, Apache-2.0 | Full engine; [large-world mode](https://github.com/BabylonJS/Babylon.js/pull/17183); 3D Tiles through the [same NASA library](https://doc.babylonjs.com/features/featuresDeepDive/geospatial/loading3dTiles/) | Its docs note gaps in that 3D Tiles support; fewer geospatial add-ons **[A]** | Credible second choice |
| [PlayCanvas](https://github.com/playcanvas/engine) | 2.25.0, 2026-12-17, MIT | Supported by `3d-tiles-renderer` since 0.5.4 | Integration is under two months old | No |
| [MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js) | 6.23.1, 2026-12-21, BSD-3-Clause | 2D map, terrain, globe, [Three.js custom layers](https://maplibre.org/maplibre-gl-js/docs/examples/add-3d-tiles-3d-objects-and-models-using-threejs/) | Map camera and lighting rather than a street-level world **[A]** | Possible overview map |
| [deck.gl](https://github.com/visgl/deck.gl/blob/master/docs/whats-new.md) | 10.0.0, 2026-12-25, MIT | Data layers; WebGPU by default | Five days old; aimed at data visualisation | No |
| [Giro3D](https://giro3d.org/latest/), [iTowns](https://github.com/iTowns/itowns) | See above | Terrain, WMS/WMTS and 3D Tiles on Three.js | Both use `3d-tiles-renderer` internally and trail Three.js releases | Learn from, do not adopt |
| [Godot web export](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html) | 4.8, 2026-12-10, MIT | Full game engine | Web export is WebGL 2 only, without WebGPU or C#; docs warn about Safari | No |

Compressed code size, whole files, gzip level 9 **[M]**. These are upper bounds because bundlers can remove unused parts:

| Bundle | Size |
|---|---|
| Three.js core + WebGL build | 199 KB |
| Three.js core + WebGPU build | 239 KB |
| MapLibre GL JS (main module) | 271 KB |
| CesiumJS | 1,787 KB |

### Why not CesiumJS

CesiumJS solves streaming, picking and Earth-scale coordinates better out of the box. The pilot needs none of that at scale: it is a few square kilometres in a local frame. It does need a distinctive look, walking-level detail and contributor-friendly code. Because both can read glTF and 3D Tiles, choosing Three.js does not lock the assets in.

A close precedent exists. The Dutch [3DBAG viewer](https://github.com/3DBAG/3dbag-viewer) shows a nationwide building model with Three.js, `3d-tiles-renderer` and MapLibre, with Vue for the interface.

## Framework: plain TypeScript or React

| | Plain TypeScript | React Three Fiber |
|---|---|---|
| Version coupling | Three.js only | [9.8.2](https://www.npmjs.com/package/@react-three/fiber) requires React `>=19 <19.4` |
| Fit with streamed content | Direct: the tile loader owns objects | Tiles are created outside React anyway |
| Runtime cost | None | The project says components render outside React [without overhead](https://github.com/pmndrs/react-three-fiber#readme) |
| Contributors | Need Three.js | Need Three.js and React |
| Reversibility | React can be added later | Removing it means rewriting the scene layer |

React is not needed. `three-atmosphere` marks its React dependencies as optional and has a [vanilla example](https://github.com/takram-design-engineering/three-geospatial/tree/main/packages/atmosphere#vanilla-threejs), and `3d-tiles-renderer` treats React as optional too. Keep a hard boundary: the viewer core exposes commands and events, and the interface uses only those.

## 3DTilesRendererJS

[NASA-AMMOS/3DTilesRendererJS](https://github.com/NASA-AMMOS/3DTilesRendererJS), npm `3d-tiles-renderer` 0.5.5, Apache-2.0. Still pre-1.0.

| Capability | Status |
|---|---|
| 3D Tiles 1.1 | Most of the spec; warns only when a tileset uses an [unsupported feature](https://github.com/NASA-AMMOS/3DTilesRendererJS/blob/master/CHANGELOG.md) |
| Implicit tiling | Yes, through a plugin, including JSON subtrees since 0.5.4 |
| Feature IDs and metadata | [`EXT_mesh_features` and `EXT_structural_metadata`](https://github.com/NASA-AMMOS/3DTilesRendererJS/blob/master/src/three/plugins/README.md) as `GLTFLoader` plugins; tileset metadata since 0.5.5 |
| Terrain | [Quantized-mesh, Terrain-RGB and Terrarium](https://github.com/NASA-AMMOS/3DTilesRendererJS/blob/master/src/three/plugins/API.md) plugins; terrain flattening |
| Other plugins | Image overlays, tile fading, reorientation to a local origin, region loading, memory unloading |
| Memory | Cache default is about [430 MB maximum](https://github.com/NASA-AMMOS/3DTilesRendererJS/blob/master/src/core/renderer/API.md). It is a hard cap: when full, detail stops loading |
| WebGPU | Core works, but plugins with custom materials do not; the maintainer says it is [not a priority](https://github.com/NASA-AMMOS/3DTilesRendererJS/issues/1380) |

**Trap:** `BatchedTilesPlugin` reduces draw calls but is documented as [incompatible with the glTF metadata extensions](https://github.com/NASA-AMMOS/3DTilesRendererJS/blob/master/src/three/plugins/API.md#batchedtilesplugin). It therefore conflicts with selectable buildings.

## When to use which delivery unit

| Stage | Use | Move on when any of these is true **[H]** |
|---|---|---|
| 1. Individual GLB per building | Contributed buildings; simplest review, caching and reuse in Unity | More than 100 loaded at once, over 300 visible draw calls, or over 100 requests for the first view |
| 2. Tile-grouped GLB | Generated baseline from day one; distant versions of detailed buildings | One tile level no longer fits both near and far views, or our own loader starts to need error-based refinement and cache eviction |
| 3. 3D Tiles 1.1 | Several levels of merged detail | Stay here |

Reasoning:

- React Three Fiber's guide advises [at most 1,000 draw calls and ideally a few hundred](https://docs.pmnd.rs/react-three-fiber/advanced/scaling-performance). A building with two materials costs two calls, and each shadow cascade can draw it again. With two cascades that is up to six, so 100 buildings can approach 600.
- Stage 1 and 2 need only a JSON index with position, bounds and file names per cell.
- Stage 3 is a small step. In 3D Tiles 1.1 a tile's content [can be a GLB directly](https://github.com/CesiumGS/3d-tiles#version-history), so a script can wrap existing files in a `tileset.json`.
- Individual GLBs remain the source format in every stage. Tiles are always generated.

**Replacing a baseline building.** When a detailed model loads, its simple version must disappear. Give every baseline building a stable ID and let the viewer hide it by ID. Removing it from the tile at build time is simpler, but leaves a hole while the detailed file loads.

## Techniques

### Precision

At Oslo's UTM northing, neighbouring 32-bit values are 0.5 m apart; within 10 km of a local origin they are at most 1 mm apart **[M]**. Details and measurements are in [geospatial-standards.md](geospatial-standards.md).

| Technique | Use |
|---|---|
| Local origin per asset | Always. Vertices are stored relative to the building or tile |
| Local scene origin | Pilot. Subtract the Oslo origin in 64-bit JavaScript numbers before creating objects |
| Camera-relative matrices | `WebGLRenderer` already multiplies view and object matrices [on the CPU](https://github.com/mrdoob/three.js/blob/r188/src/renderers/WebGLRenderer.js), where JavaScript uses 64-bit numbers. `WebGPURenderer` needs [`highPrecision`](https://github.com/mrdoob/three.js/blob/r188/src/renderers/common/Renderer.js), which excludes instancing |
| Floating origin | Later, when the camera travels tens of kilometres. Design for it now by never storing scene positions as truth |

### Depth

With a 0.5 m near plane, a 24-bit depth buffer resolves only about 12 m at 10 km distance **[M]**, so distant surfaces will flicker.

| Option | Note |
|---|---|
| Reversed depth | Documented as [faster and more accurate than logarithmic](https://github.com/mrdoob/three.js/blob/r188/src/renderers/WebGLRenderer.js). Needs `EXT_clip_control`: [Chrome 122, Firefox 159, Safari 17.4](https://github.com/mdn/browser-compat-data/blob/main/api/EXT_clip_control.json). The full gain probably needs a floating-point depth target **[H]** |
| Logarithmic depth | Widest support, but costs fragment work |
| Larger near plane from the air | Cheap and effective; combine with either |

### Picking

| Content | Method |
|---|---|
| Individual GLB | Raycast, then walk up to the building's root node |
| Merged tile | Store `_FEATURE_ID_0` per vertex. Three.js exposes it as the lower-case attribute `_feature_id_0`; read it at the hit triangle and look the ID up in a table |
| 3D Tiles | `EXT_mesh_features` through the plugin above |
| Older `b3dm` tiles | `_BATCHID`, the same idea. That format is [deprecated](https://github.com/CesiumGS/3d-tiles#version-history) |

- [three-mesh-bvh](https://github.com/gkjohnson/three-mesh-bvh) speeds up raycasts and covers `BatchedMesh` and whole-scene hierarchies. The project cites 500 rays against 80,000 polygons at 60 fps. Build trees in a worker.
- Drawing IDs to an off-screen target is an alternative if raycasts become slow. Not needed at first **[A]**.
- IDs inside a file may be small integers. The table must map them to the permanent building ID, because integers change on every rebuild.

### Terrain, light, sky and water

| Topic | Pilot | Later |
|---|---|---|
| Terrain | One simplified GLB mesh, or a few tiles, cut from the terrain model | Quantized-mesh, or height tiles through the plugins above |
| Shadows | One directional light around the camera | [`SunLight`](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/lights/SunLight.js), which has two cascades of 1024 px by default, or [`CSM`](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/csm/CSM.js) |
| Sky | Built-in `Sky` plus fog | [three-atmosphere](https://github.com/takram-design-engineering/three-geospatial): physically based, labelled beta |
| Water | Flat plane with a simple material | Built-in [`Water`](https://github.com/mrdoob/three.js/blob/r188/examples/jsm/objects/Water.js) for WebGL, `WaterMesh` for WebGPU |

| Terrain option | For | Against |
|---|---|---|
| Height tiles (Terrain-RGB) | Small, easy to generate, shared with MapLibre | Regular grid only; quays and retaining walls become slopes; picks have no triangle index |
| Mesh tiles (GLB) | Same pipeline as buildings; exact edges; also works in Unity | Larger; seams between detail levels need care |
| [Quantized-mesh](https://github.com/CesiumGS/quantized-mesh) | Adaptive triangles, established in Cesium | Separate format and tools; nothing for Unity outside Cesium |

GLB mesh tiles fit best because sharp edges such as quays and retaining walls can be kept, and Unity can use the same file **[A]**.

**Maintenance risk:** `three-geospatial` had its last push on 2026-05-27, and its README says the funded work ended in March 2025. Treat it as optional polish.

## Performance budgets

**Every number below is a hypothesis [H].** None has been measured on this project. They exist so the first experiment has something to disprove.

| Budget | Desktop | Mobile | Reasoning |
|---|---|---|---|
| Frame rate | 60 fps | 30 fps | Common comfort targets for exploration |
| Draw calls, all passes | 500 | 200 | "A few hundred" guidance above, reduced for phones |
| Visible triangles | 3 million | 750,000 | 100 detailed buildings at 20,000 plus baseline and terrain; a quarter on phones |
| GPU memory, textures and geometry | 512 MB | 150 MB | Near the tile library's 430 MB default; phones kept low because the iOS limit is unknown |
| First view download | 10 MB | 5 MB | 5 MB takes about 4 seconds at 10 Mbit/s |
| Later streaming in flight | 6 requests | 4 requests | Leaves bandwidth for the current view |
| Tile-grouped GLB | 1 MB | 1 MB | Decodes without a visible pause; still a useful cache unit |
| Device pixel ratio | At most 2 | At most 1.5 | Fragment cost grows with its square |

| Per detailed building | Near | Middle | Far, merged |
|---|---|---|---|
| Triangles | 20,000 (landmark 80,000) | 4,000 | 300 |
| Materials | 2 (landmark 4) | 1 | Shared |
| Textures | One 1024 px set (landmark 2048 px) | 512 px | Vertex colour or atlas |
| File size | 1 MB (landmark 4 MB) | 200 KB | Part of tile |

Texture memory drives these limits. A 2048 px texture with mipmaps uses 21.3 MB uncompressed but 5.3 MB at 8 bits per pixel **[M]**. One hundred buildings with three uncompressed 1024 px maps need 1.6 GB; compressed, 400 MB; so distant buildings must drop to the middle level.

## Experiments to run first

1. 100 detailed and 5,000 baseline buildings: individual files against tiles, on a mid-range Android phone, an iPhone and an integrated-graphics laptop.
2. Merged geometry against `BatchedMesh`, including Firefox.
3. Raise texture memory on iOS until the tab dies, to find a usable cap.
4. Reversed depth on all four browser engines at street and aerial height.
5. Hide and replace one baseline building by ID without a visible gap.

## Unverified

- Real-world memory limits on current iPhones.
- Whether post-processing and `three-atmosphere` run correctly on r188. Only declared version ranges were checked.
- The third-party `WebGPURenderer` slowdown on r188; the test used r183.
- Whether reversed depth in `WebGLRenderer` gains precision without a floating-point depth target.
