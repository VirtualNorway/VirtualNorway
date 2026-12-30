# ADR-0001: File-based build system with a static viewer

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

The project needs to last decades, cost nothing at first and let strangers contribute.

**Decision drivers:** Longevity; one part-time maintainer; contribution without accounts beyond GitHub; replaceable parts.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Files in Git, build, static site | Simple, inspectable, forkable | No live features |
| Backend with database | Live editing, easy uploads | Hosting, security, operations from day one |
| Extend an existing project | Fast start | None found has an open per-building archive for Oslo |
| Game engine as centre | Rich visuals | Heavy web delivery, ties content to engine |

## Proposed decision

Sources are files in Git. A pipeline builds static assets. The building record, not the viewer, is the lasting product. The generated baseline is disposable.

## Consequences

- **Gain:** Every part can be replaced alone. A fork is a complete copy.
- **Trade-off:** No simultaneous editing, no instant upload.

## Outstanding

- **Questions:** Whether to join forces with worldhood, 3D Model Repository or Grand Theft City.
- **Validation:** POC 11 shows the full cycle.

## References

- [Overview](../architecture/overview.md)
- [Existing solutions](../research/existing-solutions.md)
