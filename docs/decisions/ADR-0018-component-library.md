# ADR-0018: Shared library that grows from use

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Windows, cornices and materials repeat across Oslo.

**Decision drivers:** Consistency; speed; reuse outside the project.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Grow from real buildings | No waste | Early duplicates |
| Design full library first | Coherent | Months before results |
| Only external libraries | Free | No Norwegian components found |

## Proposed decision

Add a component when a second building needs it. Whole-number versions, never automatic upgrades of hand-made buildings.

## Consequences

- **Gain:** Possibly the most reusable result of the project.
- **Trade-off:** Needs a curator.

## Outstanding

- **Questions:** Sharing textures at runtime.
- **Validation:** POC 12.

## References

- [Specification](../specifications/component-library.md)
- [Oslo architecture](../research/oslo-architecture.md)
