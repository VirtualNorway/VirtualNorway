# ADR-0005: TypeScript and Vite, no UI framework at first

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

The brief asks whether React is necessary.

**Decision drivers:** Contributor access; few dependencies; reversible.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Plain TypeScript | No version coupling; adding a framework later is easy | Some manual interface code |
| React around a plain core | Known to owner | Extra dependency for a panel and a menu |
| React Three Fiber | Declarative scenes | Couples React and Three.js versions; streaming lives outside React anyway; hard to remove |

## Proposed decision

No framework. The core exposes commands and events; the interface uses only those.

## Consequences

- **Gain:** React can be introduced for the interface alone.
- **Trade-off:** Owner's React experience is not used at first.

## Outstanding

- **Questions:** When the interface grows beyond about ten views, reconsider.
- **Validation:** POC 02.

## References

- [Rendering engines](../research/rendering-engines.md#framework-plain-typescript-or-react)
