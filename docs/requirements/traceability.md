# Traceability

Where each part of the project brief is answered, so gaps are visible.

| Brief section | Answered in |
|---|---|
| 1–3 Information, vision, principles | [Vision](../vision/project-vision.md) |
| 4–5 Technical direction, preferences | [Overview](../architecture/overview.md), [ADR-0001](../decisions/ADR-0001-overall-architecture.md), [0005](../decisions/ADR-0005-typescript-no-framework.md) |
| 6 Research method | [Research plan](../progress/research-plan.md), research documents |
| 7 Existing projects | [Existing solutions](../research/existing-solutions.md) |
| 8.1 Viewer | [Requirements](functional-requirements.md#viewer), [Viewer](../architecture/viewer.md) |
| 8.2 Building pages | [Requirements](functional-requirements.md#building-pages), [Viewer: links](../architecture/viewer.md#links) |
| 8.3 Contribution | [Requirements](functional-requirements.md#contribution), [Workflow](../community/contribution-workflow.md) |
| 9 Geodata | [Geodata](../research/norwegian-open-data.md), [catalogue](../research/dataset-catalogue.md), [licences](../research/dataset-licensing-matrix.md) |
| 10 Coordinates | [Specification](../specifications/coordinate-systems.md), [research](../research/geospatial-standards.md) |
| 11 Identity, domain | [Data](../architecture/data-architecture.md), [building package](../specifications/building-package.md) |
| 12 Blender | [Standards](../specifications/blender-standards.md), [research](../research/blender.md) |
| 13 Several engines | [Modelling](../architecture/modelling-architecture.md#one-model-several-engines), [Unity](../research/unity.md), [formats](../research/3d-formats.md) |
| 14 Procedural and AI | [AI modelling](../research/ai-modelling.md), [Modelling](../architecture/modelling-architecture.md) |
| 15 SDK | [Recipes instead of an SDK](../architecture/modelling-architecture.md#recipes-instead-of-an-sdk) |
| 16 Components | [Library](../specifications/component-library.md), [Oslo architecture](../research/oslo-architecture.md) |
| 17 Quality, detail | [Quality](../specifications/quality-and-lod.md) |
| 18 Three.js | [Viewer](../architecture/viewer.md), [rendering](../research/rendering-engines.md), [delivery](../specifications/world-delivery.md) |
| 19 GitHub Pages | [Platform](../research/github-platform.md), [pipeline](../architecture/pipeline.md), [infrastructure](../architecture/infrastructure.md) |
| 20 Repository | [Repository](../architecture/repository.md) |
| 21 AI agents | [AI agents](../architecture/ai-agents.md), [contracts](../specifications/agent-contracts.md) |
| 22 Contributor experience | [Workflow and guides](../community/contribution-workflow.md) |
| 23 Validation | [Validation](../specifications/validation.md) |
| 24 Security | [Security](../architecture/security.md), [asset security](../research/asset-security.md), [privacy](../legal/privacy.md) |
| 25 Terrain | [Terrain](../architecture/terrain-and-environment.md) |
| 26 Pipeline | [Pipeline](../architecture/pipeline.md) |
| 27–28 Capacity, cost | [Capacity and cost](../operations/capacity-and-cost.md), [prices](../research/hosting-pricing.md), [infrastructure](../architecture/infrastructure.md) |
| 29 Licences, copyright | [Licensing](../legal/licensing-strategy.md), [copyright](../legal/copyright.md), [attribution](../legal/attribution.md) |
| 30 History | [Data: time](../architecture/data-architecture.md#time) |
| 31 Governance | [Governance](../community/governance.md) |
| 32 Pilot | [Pilot](../roadmap/oslo-pilot.md) |
| 33 Experiments | [Experiments](../roadmap/proof-of-concepts.md) |
| 34 Roadmap | [Phases](../roadmap/implementation-roadmap.md), [backlog](../roadmap/backlog.md) |
| 35 Decision records | [Index](../decisions/README.md) |
| 36–37 Structure, method | [Index](../README.md), [AGENTS.md](../../AGENTS.md), [handover](../progress/handover.md) |
| 38 Critical evaluation | [Risks](../analysis/risks.md) |
| 39 Final questions | [Executive summary](../analysis/executive-summary.md) |
| 40 First success | [Smallest implementation](../analysis/executive-summary.md#smallest-end-to-end-implementation), [pilot criteria](../roadmap/oslo-pilot.md#success-criteria) |

**Treated only briefly, on purpose:** virtual and augmented reality, multiplayer, weather, seasons, traffic, interiors, AI guides, nationwide operation, historical worlds. They have requirement rows and a data model that does not block them, but no design.
