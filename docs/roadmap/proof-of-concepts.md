# Proof-of-concept programme

Status: **Proposed**. Hours are rough estimates for one experienced developer using AI **[A]**; they are not based on measurements. No experiment has been run. Numbers follow the project brief; the order below is new.

## Order

| Step | POC | Why now | Hours |
|---|---|---|---|
| 1 | [07 Automatic GLB export](#poc-07) | Cheapest test of the core premise: `.blend` in, GLB out, reproducibly and safely | 6–10 h |
| 2 | [02 Local viewer](#poc-02) | Something visible in the first week; fixes coordinates early | 10–14 h |
| 3 | [01 Acquire open data](#poc-01) | **Can change the whole plan.** Footprints decide what the baseline is | 12–16 h |
| 4 | [04 Terrain](#poc-04) | Needed by everything placed on it | 8–12 h |
| 5 | [05 Baseline buildings](#poc-05) | First real Oslo picture | 16–30 h |
| 6 | [14 Browser benchmark](#poc-14) | Synthetic run before the models are built to the wrong budget | 8–12 h |
| 7 | [08 Same model in Three.js and Unity](#poc-08) | Must be known before many models exist | 4–6 h |
| 8 | [06 One detailed building with AI](#poc-06) | Tests the AI premise with one real building | 15–25 h |
| 9 | [09 Replace a baseline building](#poc-09) | Heart of the concept | 4–6 h |
| 10 | [10 Previews and reports](#poc-10) | Needed before anyone else contributes | 10–14 h |
| 11 | [03 GitHub Pages deployment](#poc-03) | Low risk, quick; goes public only with owner approval | 4–6 h |
| 12 | [11 Full contribution cycle](#poc-11) | **The smallest complete demonstration is reached here** | 11–17 h |
| 13 | [12 Recipe and components](#poc-12) | Makes volume possible | 20–30 h |
| 14 | [13 Incremental building](#poc-13) | Only worthwhile when there is something to rebuild | 6–10 h |
| 15 | [15 Independent contributor](#poc-15) | The test that matters most | 10 h plus their time |

Total about 144–218 hours. Steps 1–12, without recipes, incremental builds and outside testers, are the [smallest end-to-end implementation](../analysis/executive-summary.md#smallest-end-to-end-implementation).

```mermaid
flowchart LR
  P07[07 Export] --> P08[08 Unity] ; P07 --> P06[06 Building] ; P07 --> P10[10 Reports]
  P02[02 Viewer] --> P03[03 Pages] ; P02 --> P14[14 Benchmark] ; P02 --> P09[09 Replace]
  P01[01 Data] --> P04[04 Terrain] --> P05[05 Baseline] --> P09
  P01 --> P06 --> P09 --> P11[11 Full cycle]
  P03 --> P11 ; P10 --> P11 --> P13[13 Incremental]
  P06 --> P12[12 Recipe] --> P15[15 Outsider] ; P11 --> P15
```

Every result is written to `docs/research/experiments/poc-NN.md`: method, versions, raw numbers, conclusion, and which ADR changes status. A failed experiment is a valid result.

## POC 01
**Acquire open data.** Obtain lawful terrain, heights, IDs and footprints for the two pilot tiles, and choose the footprint source.

| | |
|---|---|
| Hypothesis | Permissive footprints, corrected with height data and building points, are good enough that OpenStreetMap is not needed. |
| Depends on | None |
| Data | DTM1, DOM1, the open 0.25 m 2022 surface model, building points, Microsoft footprints; OpenStreetMap for private comparison only |
| Approach | Download with checksums and saved licence metadata, only projects marked open. Compare three footprint routes: (a) Microsoft, (b) edges derived from height data, (c) both combined and split by building points. Ask Kartverket in parallel. |
| Effort, cost | 12–16 h; NOK 0 |
| Measure | Share of apartment buildings found; outline error; correct splits between neighbours |
| Success | At least 85% of apartment buildings separated, median outline error ≤ 1.0 m |
| Failure means | Below 60% separated: baseline of whole blocks, or wait for Kartverket, or accept a share-alike layer by owner decision |
| Informs | ADR-0012, ADR-0014 |

## POC 02
**Local viewer.** Show placed objects in correct coordinates.

| | |
|---|---|
| Hypothesis | Region frame with 64-bit placement is stable and simple. |
| Depends on | None |
| Data | Synthetic test world |
| Approach | Vite, TypeScript, Three.js. Load manifest and tile index, place reference blocks, fly and select. Pass coordinate test vectors. |
| Effort, cost | 10–14 h; NOK 0 |
| Measure | Vector error; frame time |
| Success | Vectors within 1 mm, no visible jitter at 1 m distance |
| Failure means | Jitter or mirrored axes that cannot be fixed in the frame design |
| Informs | ADR-0004, ADR-0005, ADR-0011 |

## POC 03
**GitHub Pages deployment.** Prove static hosting end to end.

| | |
|---|---|
| Hypothesis | Pages serves the world well enough with a separate asset base. |
| Depends on | 02 |
| Data | As 02 |
| Approach | Actions workflow with pinned steps. **Test on the project's default Pages address or a private fork first; the owner decides when the domain is connected.** Publish the test world as a region from a second address, and load it through `regions.json`. Then move its assets by changing one value. |
| Effort, cost | 4–6 h; NOK 0 |
| Measure | Load time, headers, cache behaviour, deploy time |
| Success | Deploy under 5 min; a region loads from another address without changes to the viewer |
| Failure means | Pages blocks or corrupts asset types |
| Informs | ADR-0002, ADR-0003, ADR-0015 |

## POC 04
**Terrain.** Generate accurate terrain meshes.

| | |
|---|---|
| Hypothesis | Simplified mesh tiles meet 0.25 m error in about 20,000 triangles. |
| Depends on | 01 |
| Data | DTM1 |
| Approach | Resample to tile frame through proper height conversion, simplify by error, match edges. |
| Effort, cost | 8–12 h; NOK 0 |
| Measure | 95th percentile error, triangles, size, seams |
| Success | ≤ 0.25 m, ≤ 300 KB, no cracks |
| Failure means | Error or size more than twice the target: use height tiles |
| Informs | ADR-0025 |

## POC 05
**Baseline buildings.** Generate all volumes and simple roofs automatically.

| | |
|---|---|
| Hypothesis | Open 1 m heights are enough for volume and roof type. |
| Depends on | 01, 04 |
| Data | Output of 01 and 04 |
| Approach | First try existing tools on one block (roofer; OSM2World and Grand Theft City scripts for private comparison). Write own fitting only if they fail. Merge per tile with feature IDs. |
| Effort, cost | 16–30 h; NOK 0 |
| Measure | Plausible volumes; roof type against 50 hand-labelled roofs; height error |
| Success | 90% plausible, 70% correct roof type |
| Failure means | Roof type below 50%: flat volumes with measured height; roofs become a community task |
| Informs | ADR-0012, ADR-0017 |

## POC 06
**One detailed building with AI.** Model one apartment building from own photographs.

| | |
|---|---|
| Hypothesis | An agent with measured facts and own photos reaches Q3 in under six human hours. |
| Depends on | 01, 07 tools |
| Data | Own photographs, heights |
| Approach | Three attempts on the same building: by hand, free-form agent, agent with facade description. Record everything. |
| Effort, cost | 15–25 h; NOK 0 extra; own AI subscription |
| Measure | Human hours, bay and storey errors, height error, checks passed, `.blend` size |
| Success | Q3 with correct bays; agent route saves at least 30% human time |
| Failure means | Agent route slower than by hand: promote AI as helper, not producer |
| Informs | ADR-0017, ADR-0019 |

## POC 07
**Automatic GLB export.** Export without opening the Blender window.

| | |
|---|---|
| Hypothesis | Export is reproducible across machines. |
| Depends on | None |
| Data | Synthetic model, then 06 |
| Approach | Fixed export script in a container without network. Compare Windows and Linux output, with textures. |
| Effort, cost | 6–10 h; NOK 0 |
| Measure | Hash equality, time, container restrictions |
| Success | Identical or explained differences; under 60 s; container works offline |
| Failure means | Unexplained differences: compare by geometry instead of hash |
| Informs | ADR-0006, ADR-0010, ADR-0022 |

## POC 08
**Same model in Three.js and Unity.** Confirm one GLB serves both.

| | |
|---|---|
| Hypothesis | Canonical GLB imports correctly with glTFast. |
| Depends on | 07 |
| Data | L-shaped reference model, building from 06 |
| Approach | Measure corner positions in both. Compare materials side by side. Test compressed files too. Check that credit text survives. |
| Effort, cost | 4–6 h; NOK 0; Unity Personal |
| Measure | Position and rotation error, visual differences |
| Success | ≤ 1 mm and 0.1°, same materials apart from lighting |
| Failure means | Needs a separate export: revisit profile before building more models |
| Informs | ADR-0008, ADR-0010 |

## POC 09
**Replace a baseline building.** Swap simple for detailed without a hole or overlap.

| | |
|---|---|
| Hypothesis | Hiding by feature ID works in merged geometry. |
| Depends on | 02, 05, 06 |
| Data | As before |
| Approach | Hide list in tile index; simulate slow and failed loading. |
| Effort, cost | 4–6 h; NOK 0 |
| Measure | Visible gaps, neighbour walls, failure behaviour |
| Success | No gap; failure keeps baseline |
| Failure means | Shader approach breaks selection: rebuild tile without the building |
| Informs | ADR-0013 |

## POC 10
**Previews and reports.** Make review possible without Blender.

| | |
|---|---|
| Hypothesis | Fixed renders and numbers are enough for a decision. |
| Depends on | 07 |
| Data | Building from 06 plus five deliberately broken variants |
| Approach | Camera set, contact sheet, job summary, validator. |
| Effort, cost | 10–14 h; NOK 0 |
| Measure | Broken variants caught; review minutes |
| Success | All five caught; review under 20 min |
| Failure means | Reviewers still open `.blend`: improve views |
| Informs | ADR-0021 |

## POC 11
**Full contribution cycle.** Pull request from a fork of `oslo` to live site.

| | |
|---|---|
| Hypothesis | It works without secrets in fork workflows, and without any key shared between repositories. |
| Depends on | 03, 09, 10 |
| Data | Test account or helper with a fork |
| Approach | Connect `oslo` to the shared workflows at a fixed commit. Submit, check, review, merge, publish, revert. Include a harmless file that tries to run a script and reach the network. |
| Effort, cost | 11–17 h, including 3–5 h for the separate repository; NOK 0 |
| Measure | Time per step, permissions, blocked attacks |
| Success | Merge in `oslo` to visible in the viewer ≤ 15 min, with nothing done in `VirtualNorway`; script and network blocked; revert ≤ 15 min |
| Failure means | Report or publishing needs privileged fork workflows: redesign |
| Informs | ADR-0015, ADR-0020, ADR-0022 |

## POC 12
**Recipe and components.** Build several buildings from descriptions.

| | |
|---|---|
| Hypothesis | One building type covers most of the pilot. |
| Depends on | 06 |
| Data | Dossiers for five apartment buildings |
| Approach | Generator for the murgard type with six components. Fix one component and regenerate all. Test shared textures. |
| Effort, cost | 20–30 h; NOK 0 |
| Measure | Hours per building; share needing hand work; size in Git |
| Success | Five buildings, fifth in under 2 h; at most 30% detached |
| Failure means | More than half need hand work: drop recipes, improve Blender kit |
| Informs | ADR-0007, ADR-0017, ADR-0018 |

## POC 13
**Incremental building.** Rebuild only what changed.

| | |
|---|---|
| Hypothesis | Content keys are enough; no build system needed. |
| Depends on | 11 |
| Data | Pilot world |
| Approach | Change one building, one component, one fact. Compare incremental and full output. |
| Effort, cost | 6–10 h; NOK 0 |
| Measure | Files rebuilt, time, equality with full build |
| Success | Only expected files change; results identical |
| Failure means | Hidden dependencies: use an established build tool |
| Informs | ADR-0013, ADR-0021 |

## POC 14
**Browser benchmark.** Find real limits.

| | |
|---|---|
| Hypothesis | Budgets in the specification are roughly right. |
| Depends on | 02; repeat after 12 |
| Data | Synthetic: 100, 1,000, 5,000 baseline and 10, 50, 100, 200 detailed |
| Approach | Scripted camera path in five situations: flight, high overview, street walk, approach to church, slow mobile network. Devices: integrated-graphics laptop, mid-range Android, iPhone. |
| Effort, cost | 8–12 h; NOK 0; borrowed devices |
| Measure | Median and 95th percentile frame time, draw calls, memory, download, crashes |
| Success | Targets met with 50 detailed buildings in view range |
| Failure means | Phones below 20 fps: lower mobile budgets first, 3D Tiles second |
| Informs | ADR-0004, ADR-0013, ADR-0024 |

## POC 15
**Independent contributor.** A stranger succeeds alone.

| | |
|---|---|
| Hypothesis | Documentation is enough. |
| Depends on | 11, 12 |
| Data | Unclaimed pilot building |
| Approach | Recruit three people: one Blender artist, one AI user, one without 3D skills (facts only). Observe, do not help. |
| Effort, cost | 10 h plus their time; NOK 0 |
| Measure | Time to first preview and to pull request, questions asked, drop-out point |
| Success | At least one accepted building; artist and AI user under 8 h each |
| Failure means | All give up: fix onboarding before any promotion |
| Informs | ADR-0019, ADR-0020 |
