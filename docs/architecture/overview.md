# Architecture overview

Status: **Proposed**. Decisions are recorded in the [ADRs](../decisions/README.md).

## In short

Virtual Norway is a **file-based build system with a viewer on top**. Contributors change source files in Git. A pipeline turns them, together with open geodata, into static files. A browser reads those files. There is no server, database or account system.

Five choices carry the design:

1. **The building record is the product.** Identity, evidence, rights, credits and an editable source outlive any viewer or engine.
2. **The generated city is disposable; contributed models are not.** The baseline can be regenerated whenever better data appears, without touching contributed work.
3. **One authority per building.** Either a recipe or a `.blend`, never both.
4. **Contributed content is hostile until proven otherwise.** Only validated GLB files cross into publishing.
5. **One base URL decides where assets live.** Everything else is unaware of hosting.

## System context

```mermaid
flowchart LR
  V([Visitor]) --> W
  C([Contributor<br/>with or without AI agent]) --> G
  R([Reviewer]) --> G
  U([Unity or other developer]) --> W
  subgraph VN[Virtual Norway]
    G[Municipality repository, first: oslo<br/>sources, issues, review]
    T[VirtualNorway repository<br/>viewer, tools, rules]
    P[Build and publish<br/>GitHub Actions]
    W[Static sites and assets<br/>GitHub Pages]
    L[Releases<br/>.blend and canonical GLB packages]
    G --> P --> W
    T --> P
    P --> L
  end
  K[(Kartverket<br/>terrain, heights, building points)] --> P
  F[(Permissive footprints)] --> P
  N[(NVDB roads)] --> P
  U --> L
```

## Components

```mermaid
flowchart TB
  subgraph Contributor machine
    KIT[Blender kit<br/>add-on, GPL]
    CLI[vn command<br/>Python standard library]
    AG[AI agent, optional]
    AG --> CLI
    KIT --> CLI
  end
  subgraph Municipality repository
    WORLD[world/<br/>building packages, registry]
  end
  subgraph Shared repository
    LIB[library/<br/>components, materials]
    SCH[schemas/]
  end
  subgraph Build
    BASE[Baseline builder<br/>terrain, volumes, roads]
    EXP[Isolated exporter<br/>Blender container]
    VAL[Validator]
    PACK[Packager<br/>compression, levels, manifest]
  end
  subgraph Browser
    CORE[Viewer core<br/>Three.js]
    UI[Interface]
    UI <--> CORE
  end
  CLI --> WORLD
  WORLD --> EXP --> VAL --> PACK
  LIB --> EXP
  SCH --> VAL
  BASE --> PACK --> CORE
```

| Component | Technology | Why |
|---|---|---|
| Viewer core | TypeScript, Three.js, WebGL 2 | [Viewer](viewer.md) |
| Interface | Plain TypeScript and HTML | A panel, a search box and a menu do not need a framework |
| `vn` command | Python, standard library only | Runs with Blender's own Python, so artists install nothing extra |
| Baseline builder | Python with GDAL/PROJ | Run by maintainers and CI only |
| Packager | Node.js, glTF Transform, KTX-Software | Best maintained tools |
| Unity package (later) | C#, MIT | Optional, outside the core |

.NET is not used in the core. It fits the owner's skills, but Blender requires Python and the browser requires TypeScript; a third mandatory language would shrink the contributor pool. It becomes the natural choice if a backend is ever justified.

## Geographic data flow

```mermaid
flowchart LR
  DTM[DTM1 terrain] --> TER[Terrain mesh per tile]
  DTM --> H
  DOM[DOM1 surface] --> H[Height above ground]
  FP[Footprints, permissive] --> VOL
  H --> VOL[Volume and roof fit]
  MP[Matrikkelen building points] --> REG[Registry<br/>permanent IDs]
  FP --> REG
  REG --> VOL
  VOL --> MERGE[Merged baseline GLB<br/>with feature IDs]
  TER --> MAN[Tile index]
  MERGE --> MAN
  DET[Contributed models] --> MAN
```

## Deployment

```mermaid
flowchart LR
  DEV[Contributor fork] -->|pull request| CHK[Check workflow<br/>read-only, no secrets]
  CHK --> REV{Human review}
  REV -->|merge| MAIN[main]
  subgraph OSLO[oslo repository]
    CHK
    REV
    MAIN
    EXP[Isolated export and validation]
    PUB[Publish job<br/>only job with deploy rights]
  end
  MAIN --> EXP --> PUB
  PUB --> PAGES[Region site<br/>GitHub Pages]
  PAGES --> VIEW[virtualnorway.net<br/>viewer, published from VirtualNorway]
  PUB --> REL[GitHub Releases<br/>source packages]
```

## Where to read more

| Question | Document |
|---|---|
| What is stored, and who owns the truth? | [Data](data-architecture.md) |
| How are buildings made? | [Modelling](modelling-architecture.md) |
| How is terrain, water and greenery handled? | [Terrain and environment](terrain-and-environment.md) |
| How is it drawn? | [Viewer](viewer.md) |
| How does a change become public? | [Pipeline](pipeline.md) |
| How are files organised in Git? | [Repository](repository.md) |
| How do agents take part? | [AI agents](ai-agents.md) |
| How is it protected? | [Security](security.md) |
| What happens when it grows? | [Infrastructure and migration](infrastructure.md) |
