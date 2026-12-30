# Component and material library

Status: **Proposed** ([ADR-0018](../decisions/ADR-0018-component-library.md)). Built from real use: a component is added when a second building needs it. The library is not designed in advance. It is shared by all municipalities and lives in the [`VirtualNorway` repository](../architecture/repository.md).

```text
library/
  components/window-1890-double/1/
    component.json     name, parameters, period, evidence, credits, licence
    component.blend
    preview.jpg
  materials/render-ochre/1/
    material.json
    material.blend
    textures/
  index.json           generated; what people and agents search
```

| Topic | Rule |
|---|---|
| Name | `{type}-{period or style}-{variant}` in English, lower case |
| Version | Whole number folder. A visible change makes a new version; old versions stay |
| Upgrades | Never automatic for hand-made (`blend`) buildings. Recipe buildings are regenerated and re-reviewed as one pull request with before/after renders |
| Discovery | `vn library search "window 1890"`; the index has tags, period, dimensions and preview |
| Reuse order | Existing component → parameter change → new version → new component |
| Budget | Window ≤ 60 triangles near, door ≤ 200, balcony ≤ 300 **[H]** |
| Origin | Centre of the wall opening, outside face at Y = 0, outward = −Y |
| Credit | Component authors are credited in every building that uses them |
| Licence | Same as models. External textures only CC0 or CC BY |

## First components

For the [pilot](../roadmap/oslo-pilot.md), taken from what an 1890s apartment building needs: double casement window with surround, plinth, belt course, cornice, portal door, shop front, gate passage, simple balcony, chimney, dormer; materials ochre, grey and red render, yellow and red brick, slate, standing-seam metal, granite plinth.

Common patterns and dimensions are collected in [Oslo architecture](../research/oslo-architecture.md). Dimensions not sourced there must be measured on site.

## Repetition across buildings

Instancing windows across buildings looks attractive but costs draw calls and complicates selection. Components are therefore baked into each building's mesh. What is shared at runtime is *materials*: the build recognises `vn_material` and can later let many buildings share one texture file. That is an optimisation to test in POC 12, not a launch requirement.
