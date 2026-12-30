# ADR-0016: JSON files with JSON Schema

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Facts must be reviewable and editable without tools.

**Decision drivers:** Readable diff; web editing; validation.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| JSON per building | Simple, conflict-free | Slow for global queries |
| YAML | Friendlier to write | Ambiguous types |
| SQLite in Git | Queries | Binary conflicts |
| PostgreSQL | Powerful | Server |

## Proposed decision

One `building.json` per contributed building, one registry per tile. Search and pages are generated.

## Consequences

- **Gain:** Historians can edit in GitHub.
- **Trade-off:** Schema changes need migration scripts.

## Outstanding

- **Questions:** None blocking.
- **Validation:** Schemas already reject the most important errors.

## References

- [Data](../architecture/data-architecture.md)
- [Schema](../specifications/schemas/building.schema.json)
