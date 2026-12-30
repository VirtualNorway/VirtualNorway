# Building package

Status: **Proposed** ([ADR-0014](../decisions/ADR-0014-identity.md), [ADR-0007](../decisions/ADR-0007-source-of-truth.md)). Schema: [`building.schema.json`](schemas/building.schema.json). Example: [`building.json`](examples/building.json) (fictional).

A building package is everything a contributor touches. One folder, one building, one pull request. It lives in the repository of its municipality, such as `oslo` ([layout](../architecture/repository.md#municipality-repository)).

```text
world/15/17363/9529/vnb-7k3m9q2xwd/
  building.json      facts, rights, placement, sources, credits   (always)
  model.blend        authoritative model when authority = blend
  recipe.json        authoritative model when authority = recipe
  textures/          original textures only, PNG or JPEG
  dossier.json       research evidence (required for Q3 and above)
  preview.jpg        contact sheet, at most 300 KB
  LICENSE.txt        added after licence approval; generated
```

No GLB, no LODs, no Unity files: those are generated ([pipeline](../architecture/pipeline.md)). Only buildings with contributed content have a folder. Baseline buildings exist as registry rows.

## Identity

| Rule | Reason |
|---|---|
| ID is `vnb-` plus 10 random characters from Crockford base32 (no i, l, o, u) | About 10¹⁵ values; readable aloud; carries no meaning that could become wrong |
| IDs are assigned once by the registry import, never by contributors | No duplicates between forks |
| The official building number is an external identifier, not the ID | Planned, medieval and demolished buildings have none, and one structure can carry several |
| An ID is never reused or deleted | Shared links live for decades |
| ID, folder path and link never name the municipality | Borders and names change; the building can [move to another repository](../architecture/repository.md#municipal-borders) and keep its ID |
| The folder path uses the anchor's tile | The anchor never moves, so neither does the folder; one area can be checked out alone |

**Registry.** `world/15/{x}/{y}/registry.json` lists every known building in the tile: ID, building number(s), anchor, first seen, status. It is written only by the import tool.

### Life events

| Event | Result |
|---|---|
| New address, new name, corrected footprint | Same ID, updated fields |
| Building number changed in the register | Same ID; both numbers kept |
| Extension or rebuilt roof | Same ID; new model version |
| Demolished | Same ID, `status: demolished`, `lifespan.to` set; not shown in present-day view |
| Rebuilt on the same site | New ID, relation `replaces` |
| One building becomes two | Two new IDs, relation `splitFrom` |
| Two become one | One new ID, relation `mergedFrom` |
| Parts modelled separately, such as a tower | Child ID, relation `partOf`; use only when parts have different dates or authors |
| Several numbers on one physical structure | One ID per register entry in dense blocks, because owners, dates and facades differ |

### Matching on reimport

1. Same building number → same ID.
2. Otherwise, footprint overlap above 70% in both directions → candidate, same ID.
3. Otherwise → new ID, flagged when within 2 m of an existing building.

Conflicts go to a review list; the importer never merges silently. The 70% threshold is a hypothesis for POC 05.

## Facts and evidence

- Every fact has an [evidence class](../vision/project-vision.md#evidence-classes-p5). Classes other than `ai-assumed`, `manual-approximation` and `artistic` require a source; the schema enforces it.
- `partEvidence` does the same for geometry: volume, roof, main facade, other facades, materials, ornament.
- Two conflicting sourced facts are both kept. The viewer shows the first and marks the conflict.
- Unknown is written as absent, never as a guess.

## Rights status

| `rights.status` | Highest published detail |
|---|---|
| `expired` | Q5 |
| `permission` | As the permission states |
| `ordinary-reviewed` | Q3, after a named reviewer's assessment |
| `massing-only` | Q1 |
| `under-review` | Q1 |
| `blocked` | Not published |

Basis: [copyright policy](../legal/copyright.md#6-conservative-policy-proposed-needs-owner-approval).

## Versioning

The Git commit is the version. The build records the source commit and content hash in the published record, so a downloaded file can always be traced. `schemaVersion` changes only with migration scripts committed in the same pull request.

## Relation to the credit scheme

The [attribution document](../legal/attribution.md) sketches the same information with slightly different field names. This schema is normative; the credit text is generated from `model.creators`, `sources` and `rights.architects`.
