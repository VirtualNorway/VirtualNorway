# ADR-0023: Prepare for history, build only the present

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Historical Oslo is a long-term goal but must not slow the start.

**Decision drivers:** No later redesign; no current cost.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Optional lifespan, status, relations | Tiny cost | Unused at first |
| Full timeline model now | Complete | Complexity without users |
| Ignore | Simplest | Painful migration of IDs and links |

## Proposed decision

Uncertain dates in EDTF, new ID for rebuilt buildings, named world states with only `present`. Git history is revision time only.

## Consequences

- **Gain:** `kristiania-1890` can be added as another manifest.
- **Trade-off:** A few unused fields.

## Outstanding

- **Questions:** How to express competing hypotheses.
- **Validation:** Paper test with one demolished building.

## References

- [Data](../architecture/data-architecture.md#time)
