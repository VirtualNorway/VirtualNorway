# ADR-0028: Apache-2.0 code, CC BY 4.0 content, GPL for Blender code, DCO

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Reuse must be as free as possible, and inputs have their own terms. Whether Norwegian law lets anyone publish 3D models of protected buildings is unresolved.

**Decision drivers:** Openness; commercial reuse; compatibility; low administration.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Apache-2.0 + CC BY 4.0 | Permissive, patent grant, accepts Norwegian public data | Attribution chains |
| MIT + CC BY 4.0 | Shorter | No patent grant |
| CC BY-SA or ODbL content | Improvements stay open | Hinders games and mixing |
| CC0 everything | Simplest | Loses credit; not possible for derived data |

## Proposed decision

Code Apache-2.0; `bpy` scripts and kit GPL-3.0-or-later; Unity code MIT; models, textures, documentation CC BY 4.0; self-collected facts CC0. DCO sign-off, no CLA. The licence covers contributors' rights, never the architect's. Detailed models only where rights are expired, permitted or reviewed.

## Consequences

- **Gain:** Works in games, teaching and commerce.
- **Trade-off:** Changing content licence later is nearly impossible.

## Outstanding

- **Questions:** Section 31 and 3D; AI-generated work; DRM shops.
- **Validation:** Lawyer review before public launch. **No licence files until the owner approves**.

## References

- [Licensing strategy](../legal/licensing-strategy.md)
- [Copyright](../legal/copyright.md)
- [Attribution](../legal/attribution.md)
