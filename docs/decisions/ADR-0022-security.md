# ADR-0022: Three trust zones; Blender always isolated

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

A flaw fixed in October 2026 lets a `.blend` run code without scripts. The project distributes such files.

**Decision drivers:** Protect visitors, contributors and publishing rights.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Isolated container on disposable runner | Strong, free | Set-up work |
| Only disable scripts | Easy | Does not stop parser attacks |
| Manual opening by maintainers | None | Endangers private machines |
| Refuse `.blend` | Safest | Ends the open-source goal |

## Proposed decision

Zone 1 exports without network or secrets, before and after merge. Only validated GLB continues. Contributed Python never runs.

## Consequences

- **Gain:** A successful attack reaches nothing valuable.
- **Trade-off:** Risk for downloaders cannot be removed, only reduced.

## Outstanding

- **Questions:** Container limits with Blender.
- **Validation:** POC 07, 11.

## References

- [Security](../architecture/security.md)
- [Asset security](../research/asset-security.md)
