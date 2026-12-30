# Infrastructure and migration

Status: **Proposed** ([ADR-0002](../decisions/ADR-0002-static-first.md), [ADR-0003](../decisions/ADR-0003-github-pages.md), [ADR-0026](../decisions/ADR-0026-future-infrastructure.md)). Prices: [hosting prices](../research/hosting-pricing.md).

Nothing beyond GitHub is needed until a measured trigger is reached. Each stage changes one thing. Stage 1 can be taken by one [region](repository.md) at a time, because each has its own site and `assetBase`.

```mermaid
flowchart LR
  S0["Stage 0<br/>GitHub Pages only"] --> S1["Stage 1<br/>Pages + object storage<br/>for assets"]
  S1 --> S2["Stage 2<br/>small API for contribution"]
  S2 --> S3["Stage 3<br/>spatial database<br/>and workers"]
```

| Stage | Adds | Trigger, any of | Cost per month **(assets and services)** |
|---|---|---|---|
| 0 | – | Start | NOK 0 |
| 1 | Cloudflare R2 with custom domain for `assetBase` | Per region: site above 800 MB; deploy above 8 minutes. For all sites together: traffic above 70 GB/month for two months | NOK 0 up to 10 GB, about 17 at 100 GB |
| 2 | Contribution API: claims, uploads without GitHub, error reports | Proven demand: more than about 20 reports or contributors a month who cannot use GitHub | About NOK 0–350 |
| 3 | PostgreSQL/PostGIS, build workers | Registry above about 100,000 rows with concurrent edits; full rebuild above 6 hours | From about NOK 500; depends on use |

## Stage 1 in practice

1. Create a bucket and domain, for example `assets.virtualnorway.net`.
2. Upload all the region's hashed files; keep its `world.json` on Pages.
3. Change `assetBase` in that region.
4. Keep Pages copies for one release, then drop them.

No viewer change. Going back means changing the value again.

**Why Cloudflare R2 before Azure Blob and Front Door?** The owner knows Azure well, but outgoing traffic is what a 3D world consumes. For 10 GB stored and 1 TB delivered a month, the listed prices give about NOK 0 on R2, 69 on Hetzner, 101 on Bunny, 775 on Azure Blob and 1,164 with Front Door. At 10 TB, Azure reaches about 8,500. For a hobby budget, that difference decides. Risks to check first: whether the free tier needs a payment card, and the price increase in 2027.

## Stage 2 and 3 on Azure

Here Azure and .NET fit well, because these services handle small requests, not large files.

```mermaid
flowchart TB
  B[Browser] --> CDN[Object storage and CDN<br/>assets]
  B --> API[ASP.NET Core API<br/>Container Apps, scales to zero]
  API --> DB[(PostgreSQL + PostGIS)]
  API --> Q[Queue] --> WK[Export workers<br/>isolated containers]
  API --> GH[GitHub<br/>sources remain in Git]
  WK --> CDN
  API --> OT[OpenTelemetry]
```

| Choice | Reason |
|---|---|
| Container Apps over App Service | Scales to zero; free monthly grant |
| Functions | Alternative for single jobs; not both |
| PostgreSQL + PostGIS | Spatial queries; smallest size about NOK 157 plus storage |
| Git remains authoritative | The database is an index that can be rebuilt. If the service is switched off, nothing is lost |

## Rules

- No service that can bill without a hard limit or alert.
- Every stage can be reversed within a day.
- Backups: All repositories are mirrored to a second provider monthly from stage 0. Releases are copied quarterly. That protects against account loss, the likeliest catastrophic failure.
- Monitoring at stage 0 is the weekly audit workflow plus a free external uptime check.

## Domain setup (documented only)

Pages custom domain with `www` redirect and enforced HTTPS; verify the domain in the GitHub organisation first to prevent takeover. No DNS change has been made.
