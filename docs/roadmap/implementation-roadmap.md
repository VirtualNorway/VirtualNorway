# Implementation roadmap

Status: **Proposed**. One experienced developer, spare time, extensive AI use. Assumed pace 8 hours a week **[A]**. Hours are rough estimates, not measurements.

## Phases

```mermaid
flowchart LR
  A["0 Decide"] --> B["1 Prove<br/>pipeline"] --> C["2 First Oslo<br/>scene"] --> D["3 Full cycle"]
  D --> E["4 Public pilot"] --> F["5 Community"] --> G["6 Inner Oslo"] --> H["7 All of Oslo"] --> I["8 More cities,<br/>nationwide, historical"]
```

| Phase | Goal | Hours | About | Platform cost/month |
|---|---|---|---|---|
| 0 Decide | Owner decisions, letters sent | 6–10 | Week 1–2 | NOK 0 |
| 1 Prove pipeline | Export, viewer, coordinates | 25–35 | Week 2–6 | 0 |
| 2 First Oslo scene | Terrain, baseline, one real building | 60–95 | Week 6–16 | 0 |
| 3 Full cycle | Pull request to live site | 28–40 | Week 16–20 | 0 |
| 4 Public pilot | Recipes, church, onboarding, launch | 90–140 | Month 5–9 | 0 |
| 5 Community | Outsiders contribute steadily | 5–8 a week | Month 9–18 | 0 |
| 6 Inner Oslo | Central districts as baseline, several detailed areas | 150–250 | Year 2 | 0–50 |
| 7 All of Oslo | Whole municipality, more maintainers | Not estimated | Year 2–4 | 0–500 |
| 8 Expansion | Cities, nationwide, historical | Not estimated | Later | See [costs](../operations/capacity-and-cost.md) |

Phases 7 and 8 cannot be estimated honestly before phase 5 shows how many people contribute.

### Changes from the brief's thirteen phases

- **Repository and contributor documentation come with the thing they describe**, not as a phase of their own.
- **Unity is checked once, early** (4–6 hours), not built out. A Unity package waits for a user.
- **One detailed building comes before automatic generation at scale**, because it tests the riskier assumption.
- **Nationwide baseline is separate from nationwide detail.** The first is a data job, the second takes a movement.
- **Historical reconstruction can start any time as a local project** once phase 5 works, for example one lost building in the pilot area.

## Phase details

### 0 Decide

| | |
|---|---|
| Deliverables | Answers to the [owner decisions](../analysis/decisions-and-open-questions.md); licence files; letters to Kartverket, OSMF, Snøhetta; second person with organisation access |
| Depends on | This analysis |
| Risks | Waiting for replies. Do not wait: only the public launch depends on them |
| Accepted when | ADRs 0001–0029 are Accepted, changed or rejected |
| Deferred | Lawyer consultation until before phase 4, unless modern buildings are wanted earlier |

### 1 Prove the pipeline

| | |
|---|---|
| Deliverables | POC 07, 02, 08, 14 (synthetic): isolated export, local viewer, Unity check, first benchmark |
| Depends on | Phase 0 decisions on code licence and Blender version |
| Risks | Export differs between systems; container limits |
| Accepted when | A synthetic building goes from `.blend` to screen with one command and matches the test vectors |
| Deferred | Sky, shadows, search, walking |

### 2 First Oslo scene

| | |
|---|---|
| Deliverables | POC 01, 04, 05, 06, 09: data, terrain, baseline, one apartment building at Q3; `oslo` repository, created by the owner before the first permanent registry or model |
| Depends on | Phase 1; own photographs |
| Risks | **Footprint quality**; roof shape from 1 m data; AI slower than hoped |
| Accepted when | Pilot tiles show terrain and all buildings, one replaced by a detailed model |
| Deferred | Roads beyond simple surfaces, water |

### 3 Full cycle

| | |
|---|---|
| Deliverables | POC 10, 03, 11: checks, reports, Pages, building panel, credits, download, revert |
| Depends on | Phase 2; owner approval to publish |
| Risks | Permissions for fork contributions |
| Accepted when | A change from a second account goes live and is reverted, each within 15 minutes |
| Deferred | Claims automation, statistics |

### 4 Public pilot

| | |
|---|---|
| Deliverables | POC 12, 13, 15; ten recipe buildings; church; trees, streets; building pages; walking; Norwegian text; onboarding guides; skills; security and privacy notices |
| Depends on | Phase 3; licences in place; legal questions for the pilot answered |
| Risks | Church takes far longer than planned; scope creep |
| Accepted when | [Pilot success criteria](oslo-pilot.md#success-criteria) are met |
| Deferred | Accounts, search beyond pilot, 3D Tiles |

### 5 Community

| | |
|---|---|
| Deliverables | Regular releases, contribution map, monthly challenge, second maintainer, evaluation set |
| Risks | **Nobody comes**, or too many poor contributions |
| Accepted when | Five people outside the project have merged work in the last 90 days, and two people can publish |
| Stop signal | No outside contribution three months after launch: freeze community tooling |

### 6 Inner Oslo

| | |
|---|---|
| Deliverables | Baseline for central districts, 3D Tiles if needed, assets on object storage if triggered |
| Risks | Footprint licence at larger scale; browser memory; reviewer time |
| Accepted when | A flight from Grünerløkka to Bjørvika runs within budget; modern buildings shown as permitted |

### 7 and 8

All of Oslo needs maintainers more than technology. Another city should start, with its own repository, when a local group with its own maintainer asks for it. Nationwide baseline depends on open footprints, which the new Norwegian data-sharing act may or may not bring.

## Calendar risk

At 4 instead of 8 hours a week every date doubles. If time is short, cut in this order: trees and streets, walking mode, Norwegian text, building pages, church. Never cut: isolation, provenance, credits, revert.
