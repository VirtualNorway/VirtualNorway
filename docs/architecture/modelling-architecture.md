# Modelling architecture

Status: **Proposed** ([ADR-0007](../decisions/ADR-0007-source-of-truth.md), [ADR-0017](../decisions/ADR-0017-procedural-modelling.md), [ADR-0008](../decisions/ADR-0008-multi-engine.md)). Evidence: [AI modelling](../research/ai-modelling.md), [Blender](../research/blender.md).

## Three ways to a building

```mermaid
flowchart TD
  A[Baseline volume<br/>generated from open data] --> B{Regular building?}
  B -->|yes| C[Recipe<br/>floors, bays, components]
  B -->|no, or by preference| D[Blender by hand or with agent]
  C --> E[Project generator builds geometry]
  E --> F{Good enough?}
  F -->|yes| G[authority: recipe]
  F -->|needs hand work| H[Detach once]
  H --> D
  D --> I[authority: blend]
  G --> J[canonical GLB]
  I --> J
```

| Route | Best for | Size in Git incl. history **[A]** | Upgrades automatically |
|---|---|---|---|
| Baseline | Everything nobody has touched | 0 | Yes |
| Recipe | 1890s blocks, 1920s and post-war housing | About 1.2 MB, mostly previews | Yes, with review |
| Blend | Landmarks, irregular and wooden houses | About 13 MB | No |

## One authority, one direction

The danger is two files that both claim to describe the building. The rule:

- `model.authority` names the file that counts. CI rejects geometry changes to any other.
- `recipe` → `blend` is allowed once (`vn detach`). The recipe stays as history and is never run on that building again.
- `blend` → `recipe` means starting a new recipe and reviewing it as a new model.
- The baseline generator never writes into a building folder.

**Why not merge hand edits into regenerated models?** Mesh edits have no stable link to generator parameters, and Blender's library overrides [do not allow mesh editing](../research/blender.md). Any such mechanism would lose somebody's work eventually.

### Alternatives assessed

| Authority | For | Against | Verdict |
|---|---|---|---|
| `.blend` only | Everyone can edit; anything can be modelled | No readable diff; 13 MB per building; no mass improvement | For hand-made buildings |
| Python script per building | Small, readable | **Executes contributed code**; artists cannot edit | Rejected as a source. Allowed as a private tool |
| Declarative JSON | Small, safe, diffable, repeatable, editable by hand or AI | Limited to what the generator understands | For regular buildings |
| Modelling SDK | Expressive | Still executes contributed code; large API to maintain | Not now |
| Hybrid of blend and JSON | Combines the first and third | Needs the rule above | **Chosen** |

## Recipes instead of an SDK

The brief asks whether to build a modelling SDK. **No, not as a public programming interface.** Build one small generator for one building type, driven by data.

| Question | Assessment |
|---|---|
| Fewer AI tokens and errors? | Probably. In a [published test](https://arxiv.org/abs/2611.03143), a structured description succeeded in 95% of cases and direct code in 68%. Preprint, not tested on Oslo |
| Consistency and automatic improvement? | Yes: fix a cornice once, regenerate a hundred buildings |
| Easier validation? | Yes: numbers can be range-checked before anything is built |
| Safer? | Yes: data, not code |
| Risk | Growing into a private modelling language nobody else understands |

**Guard rails against over-engineering:** the [recipe schema](../specifications/schemas/recipe.schema.json) covers exactly one type, the 1890s apartment building (`murgard`). A second type is added only after ten real buildings use the first. If more than about 30% of attempted recipes need detaching, stop extending recipes and invest in Blender tools instead.

Internally the generator is ordinary Python with functions for floors, bays and roofs. If it proves stable, it *is* the SDK, and can be documented as one then.

## Who does what

| Task | Method | Reason |
|---|---|---|
| Position, footprint, height, terrain contact | Code | Measured data exists |
| Roof shape | Code, person confirms type | Open data is coarser than in the countries where automation is proven |
| Storeys and window bays | AI proposes from photo, person confirms | About 86% and 80% correct in published tests |
| Placing windows, repeating floors | Code | Exact repetition |
| Component and colour choice | AI or person, from the library | Consistency |
| Ornament, towers, landmarks | Person, AI assists | Weak AI results |
| Hidden sides | Plain and marked | Nobody knows |
| Export, levels, validation | Code | Must be identical every time |

Other techniques: photogrammetry and laser scans by contributors are welcome as *reference*, not as published meshes. Gaussian splats and image-to-3D output are not accepted as building models, because they cannot be edited, measured or attributed part by part. Hunyuan3D output is prohibited because of its [licence territory terms](../research/ai-modelling.md#tools-and-licences). Neural rendering has no role in the first versions.

## One model, several engines

```mermaid
flowchart LR
  S[recipe or .blend] --> C[canonical.glb<br/>uncompressed]
  C --> N[near.glb, mid.glb<br/>compressed]
  C --> F[merged far level]
  N --> T[Three.js viewer]
  F --> T
  C --> U[Unity via glTFast]
  C --> B[Blender import, Godot, Unreal, Cesium]
```

| Feature | Blender → GLB | Three.js | Unity glTFast | Rule |
|---|---|---|---|---|
| Metallic-roughness materials, normal maps | Yes | Yes | Yes | Use |
| Transparency | Yes | Yes | Yes | Alpha cut-out preferred; blending only for glass |
| Texture compression (KTX2) | Pipeline | Yes | With extra package | Web files only |
| Mesh compression | Pipeline | `EXT_meshopt` | Experimental package | Web files only |
| Axes and scale | Automatic | Native | X mirrored on import | Rotate Unity world root 180° once |
| Levels of detail | – | By our loader | LODGroup set up by the later package | Separate files |
| Collision | – | Not needed; ray tests on mesh | Unity mesh collider from mid level | No separate asset |
| Object names, metadata | Yes | Yes | Names yes, `extras` needs code | ID in name; rest in JSON |
| Instancing | Loses per-instance metadata | Yes | Yes | Trees only |
| Animation, lights, lightmaps | – | – | Unity can create lightmap UVs | Not exported |

**A Unity developer** downloads one GLB, installs Unity's glTFast package and drops it in. **A web contributor** never sees Unity. A small C# package that reads the manifest, places buildings and shows credits comes later, after someone asks for it.

Platform-specific files: none are committed. Canonical GLB and `.blend` packages go to GitHub Releases; web files go to the site. Each carries the source commit, so versions cannot drift apart silently.
