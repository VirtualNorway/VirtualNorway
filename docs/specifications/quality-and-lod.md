# Quality classification and runtime detail

Status: **Proposed** ([ADR-0024](../decisions/ADR-0024-quality.md)).

One number cannot describe quality. A beautiful model can stand in the wrong place, and a plain box can be perfectly measured. Five things are kept apart:

| Axis | Question | Set by |
|---|---|---|
| **Completeness** Q0–Q5 | How much of the building is modelled? | Contributor proposes, checks and reviewer confirm |
| **Accuracy** | How far is it from measured data? | Computed |
| **Evidence** | How do we know? | Declared per part, checked against sources |
| **Visual review** | Does it look right? | Reviewer, pass or changes requested |
| **Runtime level** near/mid/far | What is drawn now? | Viewer; says nothing about quality |

## Completeness

| Level | Content | Measurable criteria | Closest CityGML LOD |
|---|---|---|---|
| Q0 | Footprint | Valid outline and anchor | 0 |
| Q1 | Volume | Footprint, one height; generated | 1 |
| Q2 | Volume and roof | Correct roof type; 95% of roof samples within 1.0 m of surface model **[H]** | 2 |
| Q3 | Recognisable facade | Q2 + correct storeys and window bays on every facade visible from public ground; dominant material and colour | 3, simplified |
| Q4 | Detailed | Q3 + recessed openings, cornices, doors, balconies, chimneys; no visible part `not-modelled`; main facade not `ai-assumed` | 3 |
| Q5 | Reference model | Q4 + every visible part `measured`, `verified` or `photo-inferred`; second independent reviewer | 3 |

Changes to the original proposal:

- **Q5 is about evidence, not fame.** "Landmark" is a separate flag that only raises the performance budget. A garage can be Q5; the Opera House can be Q1.
- **Q6 (interior) removed.** Interiors are a separate future content type with other legal and privacy rules, not a higher grade of exterior.
- CityGML numbers rise with detail while game engines count down, so runtime levels are named, never numbered.

## Accuracy (computed)

| Measure | Compared with | Pass | Warning |
|---|---|---|---|
| Position and outline | Reference outline: median distance between edges | ≤ 0.5 m | ≤ 1.0 m |
| Heading | Reference outline | ≤ 0.5° | ≤ 1.0° |
| Top and eaves height | Surface minus terrain model | ≤ 0.5 m | ≤ 1.0 m |
| Roof surface | Surface model samples, trees excluded | 90% ≤ 1.0 m | 80% |

All thresholds **[H]**. The open surface model has 1 m cells, so walls and eaves cannot be judged more finely than this. A contributor with a better source can exceed a threshold by documenting it.

## Evidence rules

- `ai-assumed` is allowed at every level below Q5 but is always displayed.
- An invisible side is modelled plainly and marked, not decorated.
- `authorship: ai-generated` needs the same evidence as hand-made work. The tool used does not affect the grade.

## Runtime levels

| | Near | Mid | Far |
|---|---|---|---|
| Typical switch distance **[H]** | 0–80 m | 80–400 m | Beyond 400 m |
| Triangles, ordinary / landmark | 20,000 / 80,000 | 4,000 / 16,000 | 300 / 2,000 |
| Materials | 2 / 4 | 1 / 2 | Shared per tile |
| Textures | 1024 / 2048 px | 512 / 1024 px | Vertex colour |
| Download | 1 MB / 4 MB | 200 KB / 800 KB | Part of tile |

Whole-scene budgets **[H]**: desktop 500 draw calls, 3 million triangles, 512 MB GPU memory; mobile 200, 750,000, 150 MB. Reasoning and the tests that must confirm them are in [rendering research](../research/rendering-engines.md#performance-budgets) and [POC 14](../roadmap/proof-of-concepts.md).

| Technique | Decision |
|---|---|
| Mesh simplification | Automatic for mid and far, with silhouette error limit; contributor may supply a hand-made mid |
| Baked normal maps from near to mid | Later, if mid looks poor |
| Texture atlases | Per building through the 2-material limit; not across buildings |
| Instancing | Trees, lamps, benches. Not windows: they are cheaper joined into the facade |
| Mesh merging | Far level and baseline, per tile |
| Impostors | Trees only, later |
| Closest "close-up" level | Not separate; near is the maximum |
