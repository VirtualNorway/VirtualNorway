# ADR-0003: GitHub Pages for the first version, assets behind a base URL

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Pages allows 1 GB per site, about 100 GB traffic a month and deployments up to 10 minutes. Headers cannot be configured.

**Decision drivers:** Zero cost; custom domain; same place as the code.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| GitHub Pages | Free, integrated, correct GLB type and gzip | 1 GB, fixed 10-minute cache, no previews |
| Cloudflare Pages or Workers assets | Previews, no traffic charge | 25 MiB per file, 20,000 files, second account |
| Azure Static Web Apps Free | Known to owner | 250 MB limit |
| R2 from the start | No size problem | Extra account; not needed yet |

## Proposed decision

Use Pages: the viewer on the project's domain, and one site per municipality repository for its assets ([ADR-0015](ADR-0015-repository.md)). All asset links go through `assetBase`. Move a region's assets to object storage at 800 MB, or when all sites together reach 70 GB/month.

## Consequences

- **Gain:** Fits the pilot many times over: roughly 900 detailed buildings per region by our model.
- **Trade-off:** A viral day could exceed the soft limit.

## Outstanding

- **Questions:** How strictly GitHub enforces traffic; owner approval before connecting the domain.
- **Validation:** POC 03.

## References

- [GitHub platform](../research/github-platform.md)
- [Prices](../research/hosting-pricing.md)
