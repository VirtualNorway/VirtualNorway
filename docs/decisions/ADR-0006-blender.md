# ADR-0006: Blender 5.2 LTS as modelling application

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Contributors need a free, capable tool with automation. Files must open for years.

**Decision drivers:** Open source; long support; security fixes; reproducible export.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Blender 5.2 LTS | Supported to July 2028 | Not the newest functions |
| Latest Blender | Newest functions | New version every few months; files may not open for others |
| Blender 4.5 LTS | Also reads new files | Support ends July 2027 |

## Proposed decision

Pin 5.2 LTS, patch 5.2.3 or newer. Migrate in one planned step per LTS. Models can also arrive as GLB from other tools if the contributor saves a `.blend`.

## Consequences

- **Gain:** Stable files and a clear guide.
- **Trade-off:** Contributors with only 5.3 must install a second version.

## Outstanding

- **Questions:** Whether to accept 5.3 files with a warning.
- **Validation:** POC 07 repeated with 5.2 LTS; measurements so far used 5.3.1.

## References

- [Blender](../research/blender.md)
- [Standards](../specifications/blender-standards.md)
