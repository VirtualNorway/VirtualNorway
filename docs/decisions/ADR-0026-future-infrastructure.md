# ADR-0026: Object storage first, API second, database last

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Growth must not force a rewrite or a bill.

**Decision drivers:** Traffic price; reversibility; owner skills.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Cloudflare R2 for assets | No traffic charge | Another account; price rises in 2027 |
| Azure Blob and Front Door | Owner experience | About NOK 1,164 against 0 a month at 10 GB and 1 TB |
| Hetzner or Bunny | Low fixed price | Less integrated |
| Self-hosting | Cheap | Operations |

## Proposed decision

Stage 1 R2, or the cheapest equivalent then. Stage 2 and 3 on Azure Container Apps and PostgreSQL if needed. Git stays authoritative.

## Consequences

- **Gain:** Azure is used where it is strong.
- **Trade-off:** Two suppliers.

## Outstanding

- **Questions:** R2 payment card requirement.
- **Validation:** Test second origin in POC 03.

## References

- [Infrastructure](../architecture/infrastructure.md)
- [Prices](../research/hosting-pricing.md)
