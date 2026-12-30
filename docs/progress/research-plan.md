# Research plan

Created 2026-12-30. Execution status lives in [progress.md](progress.md).

## Starting point

- The repository had no commits, no files and no instructions. `origin` points to `https://github.com/VirtualNorway/VirtualNorway.git`, whose `main` branch did not exist yet.
- The project brief is the input. Name, domain, open-source ambition and Oslo-first scope are established; everything technical is open.

## Uncertainties that could invalidate the project

Research is ordered by how much damage a bad answer would do, not by brief order.

| # | Uncertainty | If the answer is bad |
|---|---|---|
| U1 | Is there openly licensed footprint **and** height data for Oslo? | No automatic baseline; the "useful before modelled" principle fails |
| U2 | Can footprints from different sources be mixed without share-alike spreading to the models? | The preferred CC BY licence is unavailable |
| U3 | Does Norwegian law allow publishing 3D models of protected buildings, including commercially? | Modern landmarks are off limits |
| U4 | Are there lawful reference images for detailed facades? | AI-assisted modelling has nothing lawful to look at |
| U5 | Do GitHub Pages, LFS and repository limits carry the pilot? | The zero-cost premise fails |
| U6 | Can one GLB serve Three.js and Unity? | Two export pipelines from the start |
| U7 | Can untrusted `.blend` files and scripts be processed safely in CI? | Contribution model needs redesign |
| U8 | Can AI agents produce accurate buildings from permitted sources? | The AI-native premise weakens to tooling help |

## Work packages

| WP | Scope | Output |
|---|---|---|
| A | Norwegian and Oslo geodata, imagery, terms | `research/norwegian-open-data.md`, `research/dataset-catalogue.md`, `research/dataset-licensing-matrix.md` |
| B | Copyright, licences, privacy | `legal/copyright.md`, `legal/privacy.md` |
| C | GitHub Pages, storage, Actions, hosting prices | `research/github-platform.md`, `research/hosting-pricing.md` |
| D | Three.js, engines, 3D Tiles, compression | `research/rendering-engines.md`, `research/3d-formats.md` |
| E | Blender, Unity, untrusted asset processing | `research/blender.md`, `research/unity.md` |
| F | Existing projects, AI and procedural modelling, agent tooling | `research/existing-solutions.md`, `research/ai-modelling.md` |
| G | Coordinate systems and geospatial standards | `research/geospatial-standards.md` |

Findings are then reconciled into one set of decisions before architecture, specifications, roadmap and ADRs are written.

## Evidence rules

Every external claim carries a source link and is labelled where it is not a verified fact: **[A]** assumption, **[H]** hypothesis needing an experiment. Anything that could not be checked is listed as unverified, never filled in from memory.
