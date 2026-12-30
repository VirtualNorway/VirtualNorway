# ADR-0002: No backend until a measured need

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Servers cost money, need patching and fail at night.

**Decision drivers:** Cost; reliability; simplicity.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Static files only | Free, robust | GitHub needed to contribute |
| Serverless functions from the start | Uploads and forms possible | Secrets, abuse, billing risk |
| Full backend | Everything possible | Unjustified effort |

## Proposed decision

Run without backend, database or accounts. Add an API only after the triggers in the infrastructure document.

## Consequences

- **Gain:** No operations. Works from any file server.
- **Trade-off:** People without GitHub can only write an e-mail.

## Outstanding

- **Questions:** Real demand from non-GitHub contributors.
- **Validation:** POC 03; count e-mail requests after launch.

## References

- [Infrastructure](../architecture/infrastructure.md)
