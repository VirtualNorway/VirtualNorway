# Hosting prices

Prices read 2026-12-30. All amounts exclude VAT unless stated. Prices are list prices and can change.

## 1. Summary

| Situation | Cheapest realistic choice | NOK/month |
|---|---|---|
| Site ≤ 1 GB, traffic ≤ about 100 GB/month | GitHub Pages | 0 |
| Assets ≤ 10 GB, any traffic in this comparison | Cloudflare R2 (free tier) | 0 |
| 100 GB of assets | Cloudflare R2: same cost at every traffic level compared (Backblaze B2 is cheaper, NOK 6, at only 100 GB traffic) | 17 |
| 1 TB or more | Hetzner or Backblaze B2; R2 if traffic is unpredictable | 69–183 |
| Azure Blob, with or without Front Door | Only if Azure is needed for other reasons: traffic drives the cost | 775–1,164 at 10 GB / 1 TB |

**The domain is not free.** One Norwegian registrar lists `.net` at NOK 220 to register and NOK 239 per year to renew ([Domeneshop](https://domene.shop/pricelist); whether this includes VAT was not checked).

## 2. Exchange rates

| Pair | Rate | Date | Source |
|---|---|---|---|
| USD/NOK | 9.9826 | 2026-12-29 | [Norges Bank API](https://data.norges-bank.no/api/data/EXR/B.USD.NOK.SP?format=csv&lastNObservations=3&locale=en) |
| EUR/NOK | 10.6435 | 2026-12-29 | [Norges Bank API](https://data.norges-bank.no/api/data/EXR/B.EUR.NOK.SP?format=csv&lastNObservations=3&locale=en) |

Azure prices are taken directly in NOK from Microsoft's API, which currently implies about 9.81 NOK per USD. All others are converted with the rates above.

## 3. Unit prices: storage and traffic

| Provider | Storage per GB-month | Traffic out per GB | Requests | Free or included | Source |
|---|---|---|---|---|---|
| GitHub Pages | – | – | – | 1 GB site, 100 GB/month (soft) | [Limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) |
| Git LFS (overage) | USD 0.07/GiB | USD 0.0875/GiB | – | 10 GiB + 10 GiB | [Calculator](https://github.com/pricing/calculator?feature=lfs), [quota](https://docs.github.com/en/billing/concepts/product-billing/git-lfs) |
| Cloudflare R2 Standard | USD 0.0185 (see note 1) | 0 | Class A USD 4.50/M, class B USD 0.36/M | 10 GB, 1M class A, 10M class B | [R2 pricing](https://developers.cloudflare.com/r2/pricing/) |
| Bunny Storage + CDN | USD 0.01 (one region, HDD) | USD 0.01 Europe/North America; USD 0.005 on the Volume network | 0 | Minimum USD 1/month | [Storage](https://bunny.net/pricing/storage/), [CDN](https://bunny.net/pricing/cdn/) |
| Backblaze B2 | USD 0.00695 | USD 0.01 beyond 3× stored volume | Class A–C free | First 10 GB; traffic up to 3× storage; free through partner CDNs | [B2 pricing](https://www.backblaze.com/cloud-storage/pricing) |
| Hetzner Object Storage | EUR 0.0087 per TB-hour above 1 TB | EUR 1.00 per TB above 1 TB | 0 | Base EUR 6.49/month includes 1 TB + 1 TB | [Hetzner](https://www.hetzner.com/storage/object-storage/) |
| DigitalOcean Spaces | USD 0.02/GiB above 250 GiB | USD 0.01/GiB above 1,024 GiB | – | Base USD 5/month | [Spaces pricing](https://docs.digitalocean.com/products/spaces/details/pricing/) |
| Azure Blob Hot LRS, Norway East | NOK 0.2119 | NOK 0.8535 to 10 TB, then 0.8142 | Reads NOK 0.0464/10,000 | 100 GB traffic/month | [Azure API](https://prices.azure.com/api/retail/prices?currencyCode='NOK'&$filter=serviceName%20eq%20'Storage'%20and%20armRegionName%20eq%20'norwayeast'%20and%20productName%20eq%20'General%20Block%20Blob%20v2'), [bandwidth](https://azure.microsoft.com/en-us/pricing/details/bandwidth/) |
| Azure Blob Hot LRS, West Europe | NOK 0.1923 | same | Reads NOK 0.0422/10,000 | same | same API, `westeurope` |
| Azure Front Door Standard (Europe) | – | NOK 0.8093 to 10 TB, then 0.6377 | NOK 0.0883/10,000 | None; base fee NOK 343.35/month | [Azure API](https://prices.azure.com/api/retail/prices?currencyCode='NOK'&$filter=productName%20eq%20'Azure%20Front%20Door'%20and%20skuName%20eq%20'Standard'), [pricing page](https://azure.microsoft.com/en-us/pricing/details/frontdoor/) |
| AWS CloudFront flat-rate | S3 Stockholm USD 0.023 beyond the plan | 0 within the plan, no overage charges | Included | Free: 100 GB, 1M requests, 5 GB S3. Pro USD 15: 50 TB, 10M requests, 50 GB S3 | [CloudFront](https://aws.amazon.com/cloudfront/pricing/), [S3 price list](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/eu-north-1/index.csv) |

Notes:

1. **R2 is changing price.** Subscriptions started on or after 2027-01-01 pay USD 0.0185. Those started earlier keep USD 0.015 until 2027-03-15 ([R2 pricing](https://developers.cloudflare.com/r2/pricing/)). This document uses 0.0185.
2. **Azure is reported to raise prices in Norway East by 9% from 2027-02-01**, with ordinary block blobs exempt ([Techzine](https://www.techzine.com/news/infrastructure/145049/azure-price-hike-european-workloads-face-up-to-17-percent-price-increase/), [nOps](https://www.nops.io/blog/azure-vm-price-increase-february-2027/)). However, the block blob prices in Microsoft's API carry an end date of 2027-01-31. The price after that is Unverified.
3. Transfer from an Azure origin to Front Door is free ([Front Door pricing](https://azure.microsoft.com/en-us/pricing/details/frontdoor/)).

## 4. Conditions that matter as much as price

| Provider | Condition | Source |
|---|---|---|
| Cloudflare R2 | Production use needs a custom domain on a zone in the same Cloudflare account; `r2.dev` is rate-limited and for development only | [Public buckets](https://developers.cloudflare.com/r2/buckets/public-buckets/) |
| Cloudflare R2 | Requires completing a checkout for an R2 subscription, even for the free tier. Whether a payment card is mandatory is Unverified | [Get started](https://developers.cloudflare.com/r2/get-started/) |
| Cloudflare CDN | May restrict sites serving a disproportionate share of large files without a paid service such as the Developer Platform. This affects "B2 behind Cloudflare" | [Service-specific terms](https://www.cloudflare.com/service-specific-terms-application-services/) |
| Cloudflare Workers static assets | Requests are free and unlimited, but 25 MiB per file, 20,000 files on Free, and no range requests | [Billing and limitations](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/), [limits](https://developers.cloudflare.com/workers/platform/limits/#static-assets) |
| Cloudflare Pages | 25 MiB per file, 20,000 files, 500 builds/month on Free; has preview deployments | [Limits](https://developers.cloudflare.com/pages/platform/limits/) |
| Azure Static Web Apps Free | 100 GB/month, but only 250 MB per environment | [Quotas](https://learn.microsoft.com/en-us/azure/static-web-apps/quotas) |
| Hetzner | Data in Germany or Finland; objects under 64 KB are billed as 64 KB. This is object storage, not a CDN | [Hetzner](https://www.hetzner.com/storage/object-storage/) |

## 5. Formulas

`S` = GB stored, `T` = GB delivered per month, `R` = requests per month. Results in NOK/month.

| Provider | Formula |
|---|---|
| Git LFS | `(max(0, S−10) × 0.07 + max(0, T−10) × 0.0875) × 9.9826` |
| R2 | `(max(0, S−10) × 0.0185 + ceil(max(0, R/1M − 10)) × 0.36) × 9.9826` |
| Bunny (Standard CDN) | `max(1, S × 0.01 + T × 0.01) × 9.9826` |
| Backblaze B2, direct | `(max(0, S−10) × 0.00695 + max(0, T − 3S) × 0.01) × 9.9826` |
| Hetzner | `(6.49 + max(0, S/1000 − 1) × 0.0087 × 744 + max(0, T/1000 − 1) × 1.00) × 10.6435` |
| Azure Blob, direct | `S × 0.2119 + max(0, T−100) × 0.8535 + R/10,000 × 0.0464` (T ≤ 10,335) |
| Azure Blob + Front Door | `343.35 + S × 0.2119 + T × 0.8093 + R/10,000 × 0.0883` (T ≤ 10,000) |

**Assumptions for section 6:** 1 TB = 1,000 GB, with GB and GiB treated as equal in these formulas; average object 1 MB, so `R = T × 1,000`; every request reaches R2; Front Door has a 100% cache hit rate; one storage region; a 744-hour month; uploads and VAT excluded.

## 6. Worked examples (NOK/month)

"–" means the volume exceeds the published limit.

| Stored | Traffic | GitHub Pages | R2 | Bunny | Backblaze B2 | Hetzner | Azure Blob | Blob + Front Door | Git LFS |
|---|---|---|---|---|---|---|---|---|---|
| 1 GB | 100 GB | 0 (at both limits) | 0 | 10 | 10 | 69 | 1 | 425 | 79 |
| 1 GB | 1 TB | – | 0 | 100 | 100 | 69 | 773 | 1,162 | 865 |
| 1 GB | 10 TB | – | 0 | 998 | 998 | 165 | 8,496 | 8,525 | 8,726 |
| 10 GB | 100 GB | – | 0 | 11 | 7 | 69 | 3 | 427 | 79 |
| 10 GB | 1 TB | – | 0 | 101 | 97 | 69 | 775 | 1,164 | 865 |
| 10 GB | 10 TB | – | 0 | 999 | 995 | 165 | 8,498 | 8,527 | 8,726 |
| 100 GB | 100 GB | – | 17 | 20 | 6 | 69 | 22 | 446 | 142 |
| 100 GB | 1 TB | – | 17 | 110 | 76 | 69 | 794 | 1,183 | 928 |
| 100 GB | 10 TB | – | 17 | 1,008 | 975 | 165 | 8,517 | 8,546 | 8,789 |
| 1 TB | 100 GB | – | 183 | 110 | 69 | 69 | 212 | 637 | 770 |
| 1 TB | 1 TB | – | 183 | 200 | 69 | 69 | 985 | 1,373 | 1,557 |
| 1 TB | 10 TB | – | 183 | 1,098 | 767 | 165 | 8,708 | 8,737 | 9,418 |
| 10 TB | 100 GB | – | 1,845 | 1,008 | 693 | 689 | 2,119 | 2,544 | 7,059 |
| 10 TB | 1 TB | – | 1,845 | 1,098 | 693 | 689 | 2,892 | 3,280 | 7,846 |
| 10 TB | 10 TB | – | 1,845 | 1,997 | 693 | 785 | 10,615 | 10,644 | 15,707 |

- Bunny's Volume network roughly halves the traffic part: 10 GB stored with 10 TB delivered is about NOK 500 instead of 999.
- At 10 TB and 1 MB objects, R2 uses exactly its 10 million free reads. Smaller objects add USD 0.36 per extra million: 250 KB objects at 10 TB mean 40 million reads, about NOK 108/month.
- CloudFront Pro with 100 GB in S3 Stockholm would be about NOK 161/month (USD 15 + 50 GB × 0.023) for up to 50 TB and 10 million requests.

## 7. Later: servers and database on Azure (Norway East)

Not needed for a static version 1. Entry prices, 730 hours/month:

| Service | Unit price | NOK/month |
|---|---|---|
| App Service Free F1 | 0 | 0 |
| App Service Basic B1, Linux | NOK 0.1736/hour | 127 |
| App Service Basic B1, Windows | NOK 0.7563/hour | 552 |
| Container Apps, Consumption | USD 0.000024 per vCPU-second active, USD 0.000003 per GiB-second, USD 0.40 per million requests | 0 within the [free grant](https://azure.microsoft.com/en-us/pricing/details/container-apps/): 180,000 vCPU-seconds, 360,000 GiB-seconds, 2M requests |
| PostgreSQL Flexible Server B1ms | NOK 0.2147/hour | 157 |
| PostgreSQL storage | NOK 1.4813/GB-month | 47 for 32 GB |
| Static Web Apps Standard (West Europe) | NOK 88.29/month | 88 |

Source: [Azure Retail Prices API](https://prices.azure.com/api/retail/prices?currencyCode='NOK'&$filter=armRegionName%20eq%20'norwayeast'%20and%20serviceName%20eq%20'Azure%20Database%20for%20PostgreSQL') with the relevant service name. The 2027-02-01 increase may affect these; the exact new prices are Unverified.

## 8. GitHub paid option

GitHub Team costs USD 4 per user/month, about NOK 40 ([pricing](https://github.com/pricing)), and includes 250 GiB LFS storage and 250 GiB LFS traffic ([LFS billing](https://docs.github.com/en/billing/concepts/product-billing/git-lfs)). Buying the same amount as overage on Free would cost about NOK 377/month (240 GiB × (0.07 + 0.0875) × 9.9826). Any minimum number of seats is Unverified.

## 9. Recommendation

1. Start on GitHub Pages with a configurable asset base URL.
2. Move GLB files to Cloudflare R2 when the site approaches 1 GB or traffic approaches 100 GB/month. Up to 10 GB stays free, and traffic never adds a per-GB charge.
3. Choose Hetzner or Backblaze B2 for large source archives (1 TB or more), where storage price dominates.
4. Do not use Azure Blob or Front Door for public asset delivery on cost grounds: at 10 TB/month they cost roughly NOK 8,500 against 0–183 on R2 for up to 1 TB stored.
5. Set a spending limit or budget alert before enabling any paid service.

## 10. Unverified

- Azure block blob prices in Norway East after 2027-01-31.
- Whether R2's free tier needs a payment card.
- Minimum seats for GitHub Team.
- VAT treatment for a Norwegian private person or association at each provider.
- Real delivery speed in Norway: not measured for any provider.
