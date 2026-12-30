# ADR-0024: Separate completeness, accuracy, evidence, review and runtime level

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

A single Q0–Q6 scale mixes looks, correctness and fame.

**Decision drivers:** Honest information; measurable.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Five axes | Clear | More to explain |
| Original Q0–Q6 | Simple | Landmark and interior are not quality levels |
| CityGML LOD | Standard | Says nothing on evidence; numbers conflict with game LOD |

## Proposed decision

Q0–Q5 for completeness only. Q5 means fully evidenced. Interiors removed. Runtime levels are near, mid, far.

## Consequences

- **Gain:** A modest garage can reach the top level.
- **Trade-off:** Panel must stay simple: show level and confidence, details on demand.

## Outstanding

- **Questions:** Thresholds.
- **Validation:** POC 05, 06, 10.

## References

- [Quality](../specifications/quality-and-lod.md)
