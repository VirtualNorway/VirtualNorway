# Executive summary

2026-12-30. Technical decisions are **proposals** awaiting the project owner, except the [repository structure](../decisions/ADR-0015-repository.md) and the [pilot area](../decisions/ADR-0027-pilot.md), which are accepted. Reasons and sources are in the linked documents.

**Virtual Norway is feasible as an open archive of buildings, improved one at a time, with a browser world as its showcase.** It is not unique as "3D Oslo in a browser": that [exists already](../research/existing-solutions.md). The part nobody offers is a permanent, attributed, editable record per building. Build that, and keep everything else small.

Three findings change the original idea:

1. **Do not start with the Opera House or Bjørvika.** Norwegian law lets anyone *depict* buildings, but whether that covers 3D models is untested, and the closest foreign rulings point the wrong way.
2. **Do not build the city from OpenStreetMap footprints.** Kartverket's open footprints have been withdrawn, and replacing OpenStreetMap buildings one by one with CC BY models is the pattern its share-alike guidance protects least.
3. **Do not use Git LFS.** The project owner pays for everybody's downloads, and five full downloads of 2 GiB use up a month.

## Twenty questions

| # | Question | Answer |
|---|---|---|
| 1 | Technically feasible? | **Yes** for Oslo; nationwide baseline depends on open footprints; nationwide hand-made detail is unrealistic. [Risks](risks.md) |
| 2 | First version entirely on GitHub Pages? | **Yes.** 1 GB and about 100 GB a month are enough for the pilot. [Platform](../research/github-platform.md) |
| 3 | Three.js? | **Yes**, with WebGL 2 and without React. [Viewer](../architecture/viewer.md) |
| 4 | Blender files in Git? | **Yes**, plain Git, at most 25 MB each, no LFS. About 76 hand-made buildings per GB of history. [Repository](../architecture/repository.md) |
| 5 | Runtime models in Git? | **No.** Export was reproducible in our test, so CI builds them. [Pipeline](../architecture/pipeline.md) |
| 6 | One GLB for Three.js and Unity? | **Yes**, uncompressed for Unity, compressed for the web. Unity's world root needs one 180° turn, still to be tested. [Modelling](../architecture/modelling-architecture.md) |
| 7 | How do people contribute? | Claim, starter file, model by hand or agent, check, pull request, review, live. [Workflow](../community/contribution-workflow.md) |
| 8 | Which data for Oslo? | Kartverket DTM1, DOM1 and building points, NVDB roads; footprints from permissive sources to be tested. [Geodata](../research/norwegian-open-data.md) |
| 9 | What is automatic? | Terrain, position, height, volumes, probably simple roofs, repetition, export, detail levels, checks |
| 10 | What needs people or AI? | Facades, materials, ornament, landmarks, history. AI proposes, people confirm. [AI research](../research/ai-modelling.md) |
| 11 | A modelling SDK? | **Not now.** One data-driven recipe type for 1890s apartment buildings. [ADR-0017](../decisions/ADR-0017-procedural-modelling.md) |
| 12 | Repository organisation? | One for shared code, one per municipality for buildings, starting with `Oslo`. Stable tile and ID folders inside. [Repository](../architecture/repository.md) |
| 13 | Biggest legal risks? | Protected architecture, share-alike footprints, unlawful reference images. [Copyright](../legal/copyright.md) |
| 14 | Biggest technical risks? | Footprints in closed blocks, unsafe `.blend` files, phone memory, history growth |
| 15 | Operating costs? | **NOK 0 a month** through all of Oslo in our model, plus about NOK 240 a year for the domain. Legal advice comes extra. [Costs](../operations/capacity-and-cost.md) |
| 16 | When more hosting? | At 800 MB, 70 GB a month, or a popular launch. One setting moves the assets. [Migration](../architecture/infrastructure.md) |
| 17 | Owner decisions? | Thirteen; four urgent ones are still open (D1, D2, D4, D5). [List](decisions-and-open-questions.md) |
| 18 | What needs testing? | Footprints, roofs, export across systems, Unity directions, AI time savings, phones, whether strangers contribute |
| 19 | Where first? | Detailed buildings: **Birkelunden, Grünerløkka** (accepted). A map-data demo of **Røa** is already [published](../research/roa-demo.md). [Pilot](../roadmap/oslo-pilot.md) |
| 20 | First ten tasks? | [Backlog](../roadmap/backlog.md#first-ten-engineering-tasks); six need neither Oslo data nor legal answers |

## The design in five sentences

Each building has a permanent ID, a facts file with evidence and rights, and exactly one authoritative model: a small recipe or a `.blend`. Open data produces a simple version of every building, which can be thrown away and regenerated. GitHub opens contributed files only inside an isolated container and passes on nothing but a validated GLB. The viewer reads a manifest, shows the simple city first and swaps in detailed buildings by ID. Agents and people follow the same steps with the same command, and two human approvals keep guesses from becoming facts.

## Smallest end-to-end implementation

**One real apartment building at Birkelunden, contributed through a pull request from a second account, visible on a public page in its real surroundings, and reverted again.**

| Included | Left out |
|---|---|
| Two terrain tiles, all baseline volumes | Trees, water, search, walking |
| One building at Q3 from own photographs | Church, recipes, components |
| Fly, orbit, select, information panel, credits, link | Building pages, translations |
| Download of `.blend` and GLB | Unity package; one import test only |
| Isolated export, checks, report, publish, revert | Claims automation, statistics |

This is steps 1–12 of the [experiment programme](../roadmap/proof-of-concepts.md): roughly 110–170 hours, or three to five months at eight hours a week. The figure is an estimate, not a measurement. It tests every critical assumption except whether strangers contribute, and that is what the next step must find out.

**First move:** send the letters to Kartverket, OSMF and Snøhetta, and in the meantime build tasks 1–6.
