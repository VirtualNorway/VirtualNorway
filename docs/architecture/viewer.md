# Viewer architecture

Status: **Proposed** ([ADR-0004](../decisions/ADR-0004-threejs.md), [ADR-0005](../decisions/ADR-0005-typescript-no-framework.md)). Evidence: [rendering engines](../research/rendering-engines.md).

## Choices

| Topic | Choice | Reason |
|---|---|---|
| Engine | Three.js, `WebGLRenderer` | Recommended by Three.js for WebGL 2 applications; the WebGPU renderer is still labelled experimental |
| Language, build | TypeScript, Vite | Standard, fast, static output |
| Framework | None in the core. None in the interface to start | Streamed 3D content is managed outside any framework anyway; React can be added around the core later |
| Why not CesiumJS | About nine times larger, less control over street-level look | Switch only if a national globe becomes the product. GLB and tiles would carry over |

The interface may only use the core's commands and events. That boundary allows React, another interface or an embed later.

```mermaid
flowchart TB
  subgraph Interface
    PANEL[Building panel] ; SEARCH[Search] ; MENU[Settings] ; CREDIT[Credits line]
  end
  subgraph Core
    APP[Commands and events]
    LOAD[World loader<br/>manifest, priorities, cache]
    CAM[Cameras<br/>fly, orbit, walk]
    PICK[Selection]
    REND[Renderer<br/>light, sky, quality]
  end
  Interface <--> APP
  APP --- LOAD & CAM & PICK & REND
  LOAD --> ASSETS[(assetBase<br/>of each region)]
```

The viewer reads `regions.json`, then the [manifest](../specifications/world-delivery.md) of each region near the camera. Regions are only data: the viewer loads JSON, GLB and textures from them, never scripts.

## Runtime behaviour

| Concern | First version | Later trigger |
|---|---|---|
| Scene units | Metres in the region frame; tile matrices from the [manifest](../specifications/world-delivery.md) | Floating origin beyond 10–15 km |
| What to load | Distance to tile, then distance to building with hysteresis | Screen-space error when 3D Tiles arrives |
| Culling | Built-in frustum culling per tile and building | Occlusion culling if streets prove slow |
| Baseline | One merged mesh per tile | – |
| Detailed buildings | One object each, `near` or `mid` | Group or batch above about 100 loaded |
| Memory | Fixed budget by device class; farthest released first; geometry, textures and materials disposed | – |
| Selection | Ray against bounding-volume tree, then feature ID or object | – |
| Highlight | Colour change by feature ID in shader; outline later | – |
| Shadows | One directional light following the camera | Cascades |
| Sky, haze | Built-in sky and fog | Physically based atmosphere |
| Depth | Near plane grows with altitude; test reversed depth | – |
| Phones | Lower pixel ratio, no shadows, smaller memory budget | – |
| Lost graphics context | Reload at reduced quality, not into the same heavy view | – |

**Failure rule:** terrain and baseline first, everything else optional. A missing detailed model means the simple building stays. A missing tile shows terrain colour and a retry. The page always has text content.

## Cameras

Fly (WASD, drag, two fingers), orbit around a selection, walk at 1.7 m using terrain height and a downward ray for surfaces. Camera state goes to the address bar.

## Links

| Need | Form | Why |
|---|---|---|
| View | `/#c=10.7601,59.9267,80,215,-20&b=7k3m9q2xwd` (longitude, latitude, height, heading, pitch, building) | Fragment needs no server routing and never reaches server logs |
| Building | `/b/7k3m9q2xwd/` | Real static page with preview image for sharing and search |
| Area | `/oslo/grunerlokka/` | Static page; readable name may change, with redirect |

GitHub Pages can only answer unknown paths with status 404 plus a custom page, so important links must be real files. Untouched baseline buildings have no page; `/b/{id}/` for them falls back through the 404 page to the viewer, which finds the ID in the regions' indexes. A new building's page appears with the [daily site build](pipeline.md#two-kinds-of-publishing); until then its link works the same way. This replaces the `/oslo/buildings/{id}/` idea: city names in permanent links would break for a building that changes district, and add nothing.

Building pages are generated from `building.json` by a small script, in English and Norwegian, with structured data and a language link. Only buildings with contributed facts or models get one.

## Accessibility

A searchable list of buildings gives the same information without 3D. Controls are keyboard-operable and labelled; quality colours also have patterns or text; camera movement respects the reduced-motion setting.

## Diagnostics

An overlay shows frame time, draw calls, triangles, estimated GPU memory and downloads, and can run the scripted benchmark path from [POC 14](../roadmap/proof-of-concepts.md). Nothing is sent anywhere.
