# ADR-0007: One authority per building: recipe or .blend

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Generated models get edited by hand. Two sources would drift apart.

**Decision drivers:** No lost work; editable by artists; small history; safe builds.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| .blend only | Everyone can edit | 13 MB history per building, no mass improvement |
| Python per building | Compact | Runs contributed code |
| JSON only | Safe and small | Cannot express landmarks |
| Hybrid, one authority | Best of both | Needs a clear rule |

## Proposed decision

`model.authority` is `recipe` or `blend`. Switching to `blend` happens once and is final. GLB is always derived.

## Consequences

- **Gain:** Clear ownership; recipes improve in bulk.
- **Trade-off:** Detached buildings miss later improvements.

## Outstanding

- **Questions:** How often recipes need detaching.
- **Validation:** POC 12: at most 30% detached.

## References

- [Modelling](../architecture/modelling-architecture.md)
- [Blender research](../research/blender.md#source-of-truth-options)
