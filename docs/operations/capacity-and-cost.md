# Capacity and cost

Status: **estimates**. Almost every input is an assumption until the experiments deliver measurements. Tables come from [`capacity_model.py`](../research/evidence/capacity_model.py); change its constants and rerun. Platform limits and prices are sourced in [GitHub platform](../research/github-platform.md) and [hosting prices](../research/hosting-pricing.md).

## Conclusions

1. **Git history of hand-made buildings is the first limit**, at about 76 buildings per GB. The website itself has room for roughly 900 detailed buildings.
2. **Recipes postpone that limit about elevenfold**, because a description is small.
3. **Popularity, not size, can break free hosting early**: 100 GB a month is 4,000 visits of 25 MB.
4. **Hosting stays cheap at any realistic size** if outgoing traffic is free. It does not on Azure.
5. **Review hours are scarcer than money.** 2,000 buildings at 20 minutes each are 670 hours.

## Assumptions per detailed building

| Item | Value | Basis |
|---|---|---|
| `.blend` | 1.5 MB | **[A]**; an untextured test model was 0.1 MB compressed |
| Original textures | 4 MB | **[A]** |
| Contact sheet and JSON | 0.3 MB | **[A]** |
| Versions over its life | 4 (textures 1.5) | **[A]** |
| History, hand-made / recipe | 13.2 MB / 1.2 MB | Calculated |
| Near, mid | 0.6 MB, 0.15 MB | **[A]**, budgets are 1 and 0.2 |
| Canonical GLB (Releases) | 3 MB | **[A]** |
| Baseline building in tile | 4 KB, 100 triangles | **[A]** |
| Terrain per tile | 0.25 MB, 20,000 triangles | Target |
| Tile | 0.373 km², 500 buildings per km² in the city | Area calculated, density **[A]** |
| Share made by recipe | 70% | **[A]** |

Formulas: `source = detailed × (0.3 × 13.2 + 0.7 × 1.2) MB`; `web = detailed × 0.755 + buildings × 0.004 + tiles × 0.25 MB`.

## Growth

| Buildings | Detailed | Tiles | Source, 70% recipes | Source, all hand-made | Web files | Canonical GLB |
|---|---|---|---|---|---|---|
| 10 | 5 | 1 | 24 MB | 66 MB | 4 MB | 15 MB |
| 100 | 20 | 1 | 96 MB | 264 MB | 16 MB | 60 MB |
| 1,000 | 100 | 5 | 480 MB | 1.3 GB | 81 MB | 300 MB |
| 10,000 | 500 | 54 | 2.4 GB | 6.6 GB | 431 MB | 1.5 GB |
| 100,000 | 2,000 | 536 | 9.6 GB | 26.4 GB | 2.0 GB | 6.0 GB |
| 1 million | 10,000 | 27,000 | 48 GB | 132 GB | 18 GB | 30 GB |
| 5 million | 25,000 | 890,000 | 120 GB | 330 GB | 262 GB | 75 GB |

Preview images are inside the source figures. Metadata is about 5 KB per detailed building and 0.2 KB per registry row: 1 GB for five million, which is where files should give way to a database. Unity needs no storage of its own; it uses the canonical GLB.

**If every building were detailed**, 100,000 buildings would need 75 GB of web files and, at two hours each, 200,000 human hours. Full manual detail for Oslo is not a plan. The design must stay good with 2% detailed.

## When does something break?

| Limit | Reached at | Action |
|---|---|---|
| Git history 1 GB in one municipality | About 76 hand-made, 208 mixed | Measure clone time; split at 4 GB ([growth](../architecture/repository.md#growth)) |
| Traffic 70 GB/month, all sites together | 2,800 visits at 25 MB | Assets to object storage |
| Site 800 MB in one region | About 900 detailed, or about 15,000–20,000 buildings with 5% detailed | Same |
| One detail level per tile | View over more than about 75 tiles | 3D Tiles |
| Full rebuild over 6 hours | About 7,000 detailed at 60 s and 20 jobs | Persistent build store |
| Files as registry | About 100,000 rows edited by several people | Database |

## Browser load by situation

Calculated from the assumptions above, before shadows, which can double draw calls. **[H]** throughout.

| Situation | Loaded | Triangles | Draw calls | Download | Risk |
|---|---|---|---|---|---|
| Flying over the city | 25 tiles, 10 near, 40 mid | 1.3 million | 110 | 37 MB, spread | Download speed |
| High over all of Oslo | About 400 tiles | 16 million | 800 | 400 MB | **Fails.** Needs coarser levels |
| Walking a detailed street | 4 tiles, 25 near, 40 mid | 0.8 million | 98 | 25 MB | About 150 MB texture memory: too close for phones |
| Approaching the church | As above plus landmark | 0.9 million | 102 | +4 MB | None expected |
| Dense detailed neighbourhood | 9 tiles, 50 near, 100 mid | 1.8 million | 218 | 54 MB | Phones need fewer near models |
| Mobile, first view | 2–4 tiles, 3 mid | 0.17 million | 11 | 2.5–4.5 MB | About 2–4 s at 10 Mbit/s |

The pilot covers two tiles, so the failing case does not occur there. [POC 14](../roadmap/proof-of-concepts.md#poc-14) defines the measured version of this table: scripted path, three device classes, median and 95th percentile frame time, memory, download.

## Contributor computing

| Task | Need |
|---|---|
| Recipe building | Any computer that runs Blender; seconds per build |
| Hand-made building | Ordinary Blender computer |
| Export | About 2.5 s measured for an untextured model; assumed 60 s with textures, levels and images |
| AI | Own subscription. A New York study reports about USD 1.6–20 per building; Oslo unknown |

## Cost per stage

NOK per month without VAT. Visits are assumptions. "Azure" shows the same load on Blob storage plus Front Door.

| Stage | Visits × MB | Platform chosen | **Cost** | Azure |
|---|---|---|---|---|
| Proof of concept | 100 × 10 | Pages | **0** | 344 |
| City block | 500 × 15 | Pages | **0** | 349 |
| Neighbourhood (pilot) | 3,000 × 25 | Pages | **0** | 404 |
| Central Oslo | 5,000 × 25 | R2 free tier | **0** | 445 |
| All of Oslo | 20,000 × 40 | R2 free tier | **0** | 998 |
| Several cities | 100,000 × 40 | R2 | **about 2** | 3,600 |
| Nationwide | 500,000 × 40 | R2 | **about 155**, plus API and database about 350 | 15,000+ |

Add the domain, about NOK 240 a year.

| Cost type | First version | Later |
|---|---|---|
| Git, Actions, Releases, Pages | 0 for public repositories on standard runners | 0; GitHub Team about NOK 40 per user if wanted |
| Git LFS | Not used | Not used |
| Database, application | 0 | PostgreSQL from about NOK 204 with 32 GB; Container Apps within free grant at low use |
| Background processing | 0 (Actions) | Container Apps jobs by use |
| Monitoring, backup | 0 (free check, Git mirror) | Storage only, tens of NOK |
| AI inference | 0 for the project | Contributors. If the project paid for 2,000 buildings: about NOK 32,000–400,000, which confirms the decentralised model |
| Legal advice | One-off before public launch | Quote needed; probably the largest single cost |

## Can the first version be free?

**Yes**, apart from domain and possibly legal advice. The conditions: no LFS, no committed GLB, assets behind a base URL, and no paid service without a hard limit.
