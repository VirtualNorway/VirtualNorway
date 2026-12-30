# Handover

State on 2026-12-30: inception analysis written and pushed; [Røa demo](https://virtualnorway.net/) live as an experiment ([results](../research/roa-demo.md), [code](../../demo/README.md)); no production code, no project licence. The owner connected virtualnorway.net to the demo on 2026-12-30; `www` is not set up. ADR-0015 and ADR-0027 are Accepted; all other decisions are Proposed.

The owner accepted one repository per municipality on 2026-12-30 ([ADR-0015](../decisions/ADR-0015-repository.md)): shared code here, buildings in [`Oslo`](https://github.com/VirtualNorway/Oslo) and later others. `Oslo` exists and publishes the demo's data. It has no registry or real models yet.

The demo's map is split into tiles, and more of Oslo is added [by naming new tiles](../../demo/README.md#add-more-of-oslo). `.local/left-out.geojson` in the maintainer's copy of `Oslo` is needed for every build and is not in Git.

Setra borettslag has [simplified facades from a recipe](../research/roa-demo.md#a-simplified-model-from-a-recipe). The owner approved publishing them on 2026-12-30. The architects have not been asked, and parts of numbers 68 and 84 are guessed.

About 60 more buildings have [colours from drone photos](../research/roa-demo.md#colours-from-drone-photos-and-røa-x), and Røa X and the [planned Røa tunnel](../research/roa-demo.md#a-planned-tunnel) are added. The owner approved publishing them on 2026-12-30; the architects have not been asked. The tunnel route is undecided: check it again after the comment period ends on 4 January 2027.

## Next

1. Owner answers [D1, D2, D4 and D5](../analysis/decisions-and-open-questions.md#decisions-needed).
2. Record each answer in its decision record: status, name, date.
3. Add licence files only after D2.
4. Start with [tasks 1–6](../roadmap/backlog.md#first-ten-engineering-tasks); they depend on no outside answer.

## Traps found during research

| Trap | Detail |
|---|---|
| Høydedata answers requests for **restricted** projects too | Use only projects marked `TILGANG = 1`, or national DTM1/DOM1 |
| "NN2000" is ambiguous since 14 October 2026 | Store EPSG:5941 or 11394 |
| GeoJSON heights are ellipsoidal | About 39 m from NN2000 in Oslo |
| Blender ends with exit code 0 after Python errors and missing files | Use `--python-exit-code` and check output |
| `--offline-mode` does not block network access from scripts | Block it outside Blender |
| A `.blend` can pull in images from anywhere on the disk at export | Check paths |
| glTF optimisers drop names, `extras` and feature IDs | Verify after each step |
| Unity glTFast lacks `KHR_meshopt_compression` and WebP | Use the `EXT_` variant and KTX2 |
| `BatchedTilesPlugin` conflicts with building selection | Do not combine |
| Three.js r188 is newer than some add-ons allow | Check ranges before pinning |
| Pages addresses distinguish upper and lower case | `/Oslo/`, never `/oslo/` |
| Kartverket's height service fails with parallel requests | Fetch one file at a time |
| Building status and type codes | Look them up in Geonorge's code list; do not guess |
| OpenStreetMap baseline plus individual replacements | Licence risk, [ADR-0012](../decisions/ADR-0012-baseline-footprints.md) |

## How the evidence was made

- Seven research packages, six by separate agents that read primary sources. Page contents were partly read through a summarising tool, so check exact wording before quoting law or terms.
- Own measurements: coordinates ([script](../research/evidence/projection_check.py)), Blender export ([method](../research/blender.md#measurements)), HTTP headers ([platform](../research/github-platform.md)).
- **Not tested:** anything in Unity, Microsoft footprint accuracy against reality, containers, real phones.
- Limits, prices and versions are from 2026-12-30. Recheck before relying on them.

## Checks to rerun after changes

Links resolve; examples validate against schemas; no document presents a proposal as accepted; [traceability](../requirements/traceability.md) complete.
