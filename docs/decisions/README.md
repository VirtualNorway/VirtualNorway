# Architecture decision records

**Accepted:** [ADR-0015](ADR-0015-repository.md) and [ADR-0027](ADR-0027-pilot.md). All other records are **Proposed**. Only the project owner can accept a decision.

| Status | Meaning |
|---|---|
| Proposed | Recommendation. Work may explore it, not depend on it irreversibly |
| Accepted | Approved by the project owner, with date in the record |
| Superseded | Replaced; links to the newer record |
| Rejected | Considered and declined; kept for the reasoning |

**Established before this analysis, not open:** project name, domain, open-source ambition, Oslo first, English as project language.

| ADR | Title | Status | Validated by |
|---|---|---|---|
| [0001](ADR-0001-overall-architecture.md) | File-based build system with a static viewer | Proposed | POC 11 shows the full cycle |
| [0002](ADR-0002-static-first.md) | No backend until a measured need | Proposed | POC 03; count e-mail requests after launch |
| [0003](ADR-0003-github-pages.md) | GitHub Pages for the first version, assets behind a base URL | Proposed | POC 03 |
| [0004](ADR-0004-threejs.md) | Three.js with WebGL 2 | Proposed | POC 02 and 14 |
| [0005](ADR-0005-typescript-no-framework.md) | TypeScript and Vite, no UI framework at first | Proposed | POC 02 |
| [0006](ADR-0006-blender.md) | Blender 5.2 LTS as modelling application | Proposed | POC 07 repeated with 5.2 LTS; measurements so far used 5.3.1 |
| [0007](ADR-0007-source-of-truth.md) | One authority per building: recipe or .blend | Proposed | POC 12: at most 30% detached |
| [0008](ADR-0008-multi-engine.md) | One canonical GLB for all engines | Proposed | POC 08 |
| [0009](ADR-0009-binary-storage.md) | Plain Git with size caps, no Git LFS | Proposed | Record sizes from POC 06 and 12 and rerun the capacity model |
| [0010](ADR-0010-runtime-formats.md) | GLB with quantisation, EXT meshopt and KTX2 for the web | Proposed | POC 07, 08 |
| [0011](ADR-0011-coordinates.md) | ETRS89 placement, local metre models, east-north-up frames | Proposed | POC 02, 08; test vectors |
| [0012](ADR-0012-baseline-footprints.md) | No OpenStreetMap geometry in the building layer | Proposed | POC 01. If it fails, the owner must choose between lower quality, waiting and ODbL |
| [0013](ADR-0013-spatial-partitioning.md) | Zoom 15 tiles with merged baseline and separate detailed buildings | Proposed | POC 09, 14 |
| [0014](ADR-0014-identity.md) | Own permanent building IDs | Proposed | Second import in POC 05 keeps all IDs |
| [0015](ADR-0015-repository.md) | One shared code repository, one model repository per municipality | **Accepted** | POC 03, 11 |
| [0016](ADR-0016-metadata-storage.md) | JSON files with JSON Schema | Proposed | Schemas already reject the most important errors |
| [0017](ADR-0017-procedural-modelling.md) | Data recipes for regular buildings, no public SDK | Proposed | POC 06 and 12 |
| [0018](ADR-0018-component-library.md) | Shared library that grows from use | Proposed | POC 12 |
| [0019](ADR-0019-ai-agents.md) | Staged contracts, command line and skills for any agent | Proposed | POC 06, 15 |
| [0020](ADR-0020-contribution-workflow.md) | GitHub-native: claim, pull request, automatic report, human review | Proposed | POC 11, 15 |
| [0021](ADR-0021-validation.md) | Same checks locally and in CI, on the exported GLB | Proposed | POC 10 |
| [0022](ADR-0022-security.md) | Three trust zones; Blender always isolated | Proposed | POC 07, 11 |
| [0023](ADR-0023-temporal.md) | Prepare for history, build only the present | Proposed | Paper test with one demolished building |
| [0024](ADR-0024-quality.md) | Separate completeness, accuracy, evidence, review and runtime level | Proposed | POC 05, 06, 10 |
| [0025](ADR-0025-terrain.md) | Error-simplified mesh tiles from DTM1 | Proposed | POC 04 |
| [0026](ADR-0026-future-infrastructure.md) | Object storage first, API second, database last | Proposed | Test second origin in POC 03 |
| [0027](ADR-0027-pilot.md) | Birkelunden as first area for detailed buildings | **Accepted** | POC 01, 05 |
| [0028](ADR-0028-licensing.md) | Apache-2.0 code, CC BY 4.0 content, GPL for Blender code, DCO | Proposed | Lawyer review before public launch. No licence files until the owner approves |
| [0029](ADR-0029-unity.md) | Unity as consumer without its own export | Proposed | POC 08 |

## Adding a record

Copy the structure of an existing record, take the next number, set status Proposed and add a row here. Never rewrite an accepted record; supersede it.
