# ADR-0021: Same checks locally and in CI, on the exported GLB

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Agents and people miss errors, and reviewers have little time.

**Decision drivers:** Early feedback; deterministic; explainable.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| One checker, two places | No surprises | Must run on three systems |
| CI only | Simple | Slow feedback |
| AI judge | Flexible | Unstable, can be fooled |

## Proposed decision

`vn check` with blocking, warning and review levels. AI comments are advisory.

## Consequences

- **Gain:** Review can focus on likeness and rights.
- **Trade-off:** Rules need tuning.

## Outstanding

- **Questions:** Accuracy thresholds.
- **Validation:** POC 10.

## References

- [Validation](../specifications/validation.md)
