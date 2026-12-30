# ADR-0014: Own permanent building IDs

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Links must survive decades. Official numbers are missing for demolished and planned buildings.

**Decision drivers:** Stability; history; no meaning in ID.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Own random ID | Always available, never wrong | Needs a registry |
| Official building number | Known, open | Gaps and changes |
| OSM ID | Public | Not stable |
| Hash of position | No registry | Changes with corrections |

## Proposed decision

`vnb-` plus 10 characters, assigned only by the importer. Building number is the main match key.

## Consequences

- **Gain:** Works for medieval and planned buildings.
- **Trade-off:** A registry must be maintained.

## Outstanding

- **Questions:** Whether one ID per register entry fits large complexes.
- **Validation:** Second import in POC 05 keeps all IDs.

## References

- [Building package](../specifications/building-package.md#identity)
