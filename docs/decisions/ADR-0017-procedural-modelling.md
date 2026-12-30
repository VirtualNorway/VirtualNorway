# ADR-0017: Data recipes for regular buildings, no public SDK

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Free code from agents is error-prone and unsafe to run. Many Oslo buildings follow patterns.

**Decision drivers:** Accuracy; safety; editability; little own code.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Recipe (JSON) and small generator | Safe, tiny, repeatable | Limited shapes |
| Python SDK | Expressive | Runs contributed code; large surface |
| Geometry Nodes assets | Visual, artist-friendly | Hard to review; version-sensitive |
| Only hand modelling | No tool work | Slow, heavy history |
| Image-to-3D | Fast look | Not editable or measurable |

## Proposed decision

One recipe type (`murgard`) first. Further types only after ten real buildings. Unusual buildings are modelled in Blender.

## Consequences

- **Gain:** Recipes solve quality, safety and storage together.
- **Trade-off:** Risk of a home-made language; guarded by limits.

## Outstanding

- **Questions:** Whether one type covers the pilot.
- **Validation:** POC 06 and 12.

## References

- [Modelling](../architecture/modelling-architecture.md)
- [AI modelling](../research/ai-modelling.md)
