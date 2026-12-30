# Handover

State on 2026-12-30: inception analysis written, no production code, no licence, nothing published. ADR-0015 is Accepted; all other decisions are Proposed.

The owner accepted one repository per municipality on 2026-12-30 ([ADR-0015](../decisions/ADR-0015-repository.md)): shared code here, buildings in `oslo` and later others. **The `oslo` repository does not exist yet**; the owner creates it before the first permanent registry or real model.

## Next

1. Owner answers [D1–D5](../analysis/decisions-and-open-questions.md#decisions-needed).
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
| OpenStreetMap baseline plus individual replacements | Licence risk, [ADR-0012](../decisions/ADR-0012-baseline-footprints.md) |

## How the evidence was made

- Seven research packages, six by separate agents that read primary sources. Page contents were partly read through a summarising tool, so check exact wording before quoting law or terms.
- Own measurements: coordinates ([script](../research/evidence/projection_check.py)), Blender export ([method](../research/blender.md#measurements)), HTTP headers ([platform](../research/github-platform.md)).
- **Not tested:** anything in Unity, any real Oslo dataset beyond sampled points, Microsoft footprint quality, containers, phones.
- Limits, prices and versions are from 2026-12-30. Recheck before relying on them.

## Checks to rerun after changes

Links resolve; examples validate against schemas; no document presents a proposal as accepted; [traceability](../requirements/traceability.md) complete.
