# GitHub platform: limits and feasibility

Research date: 2026-12-30. Limits are those published on that date unless marked otherwise.
**Measured** = HTTP headers read on 2026-12-30 from `threejs.org`, a GitHub Pages site on a custom domain (`mrdoob.github.io/three.js` redirects to it, `Server: GitHub.com`).
**Inference** = our conclusion, not a published statement. **Unverified** = no reliable source found.

## 1. Verdict

| Question | Answer |
|---|---|
| Can version 1 run on GitHub at no platform cost? | Yes, while the published site is at most 1 GB and traffic stays around 100 GB/month ([Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)). The domain itself costs money (see [hosting-pricing.md](hosting-pricing.md)). |
| Which limit is hit first? | With Git LFS: the 10 GiB/month LFS download quota. Without LFS: the 1 GB Pages site size. (Inference from section 2.) |
| Is Pages technically suitable for GLB? | Yes: correct MIME type, gzip, open CORS, range requests. Weak point: fixed 10-minute cache lifetime. |
| Does the "asset base URL" idea work? | Yes. Pages, R2 or another CDN can serve the same paths. Release downloads cannot be used directly from a browser (no CORS header). |

## 2. Limits

| Area | Limit | Type | Source |
|---|---|---|---|
| Pages: published site | 1 GB | Maximum | [Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) |
| Pages: bandwidth | 100 GB/month | Soft | same |
| Pages: builds | 10/hour; does not apply to custom Actions workflows | Soft | same |
| Pages: deployment | Times out after 10 minutes | Hard | same |
| Pages: request rate | HTTP 429 possible, no number published | Hard | same |
| Pages: artifact | One gzip-compressed tar; tar under 10 GB; no symbolic or hard links | Hard | [Custom workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) |
| Git: file size | Warning above 50 MiB, blocked above 100 MiB, 25 MiB through the browser | Hard | [Large files](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) |
| Git: object size | 1 MB recommended, 100 MB enforced | Mixed | [Repository limits](https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits) |
| Git: repository size | Ideally under 1 GB, under 5 GB "strongly recommended" | Recommendation | [Large files](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) |
| Git: `.git` on disk | 10 GB | Recommendation | [Repository limits](https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits) |
| Git: push | 2 GB | Hard | same |
| Git: directory | 3,000 entries wide, 50 levels deep | Recommendation | same |
| Git: reads | 15 operations/second per repository | Recommendation | same |
| LFS: included (Free, Pro, Free organization) | 10 GiB storage + 10 GiB download per month | Quota | [LFS billing](https://docs.github.com/en/billing/concepts/product-billing/git-lfs) |
| LFS: included (Team) | 250 GiB + 250 GiB | Quota | same |
| LFS: file size | 2 GB (Free/Pro), 4 GB (Team) | Hard | [About LFS](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage) |
| Releases | Under 2 GiB per file, 1,000 files per release, no limit on total size or bandwidth | Hard | [About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) |

GitHub publishes two repository-size recommendations (5 GB and 10 GB). Plan against the stricter one.
GitHub may also throttle or suspend accounts for "significantly excessive" use ([Acceptable Use, section 9](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies)).

## 3. GitHub Pages

| Topic | Finding | Basis |
|---|---|---|
| Permitted use | Not for online businesses, e-commerce or commercial SaaS. Donation buttons and crowdfunding links are permitted. | [Additional product terms](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features#pages) |
| MIME types | Generated from mime-db; no per-repository override | [Creating a Pages site](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site#mime-types-on-github-pages) |
| `.glb` | `model/gltf-binary`, gzip applied. [Horse.glb](https://threejs.org/examples/models/gltf/Horse.glb): 181,808 → 68,939 bytes. [LittlestTokyo.glb](https://threejs.org/examples/models/gltf/LittlestTokyo.glb): 4,133,072 → 3,661,649 bytes | Measured |
| `.ktx2` | `image/ktx2`, not gzipped ([sample](https://threejs.org/examples/textures/ktx2/2d_uastc.ktx2)) | Measured |
| `.wasm`, `.js`, `.json` | Correct types, all gzipped ([sample](https://threejs.org/examples/jsm/libs/basis/basis_transcoder.wasm)) | Measured |
| Brotli | Not returned, although the request offered `gzip, br` | Measured |
| `.blend` | mime-db maps it to `application/x-blender` | [mime-db](https://github.com/jshttp/mime-db/blob/master/db.json) |
| Cache | `Cache-Control: max-age=600` plus ETag on every asset checked | Measured |
| Configurable cache headers | No setting found in the Pages documentation | Unverified as an explicit statement |
| CORS | `Access-Control-Allow-Origin: *`. `OPTIONS` returns 405, so requests that need a preflight fail | Measured |
| Range requests | Supported (`206`). With `Accept-Encoding: gzip` the range applies to the compressed bytes; browsers send `identity` with Range requests ([Fetch standard](https://fetch.spec.whatwg.org/#http-network-or-cache-fetch)) | Measured |
| Deep links | Unknown paths return status 404. A custom [`404.html`](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-custom-404-page-for-your-github-pages-site) can [redirect into the app](https://github.com/rafgraph/spa-github-pages), but the first response is still a 404 | Docs + measured |
| Custom domain | Apex needs A/AAAA or ALIAS/ANAME records; `www` recommended as well. With an Actions workflow, any `CNAME` file is ignored | [Managing a custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) |
| HTTPS | Automatic Let's Encrypt certificate; can be enforced | [HTTPS](https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https) |
| Pull request previews | Not available: the `preview` input is "only in alpha currently and is not available to the public" | [deploy-pages](https://github.com/actions/deploy-pages#inputs-) |
| Privacy | Visitor IP addresses are logged | [What is Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection) |

**Capacity (calculated).** Visits per month ≈ 100 GB ÷ transferred data per cold visit.

| Data per visit | Visits/month at 100 GB |
|---|---|
| 10 MB | 10,000 |
| 25 MB | 4,000 |
| 50 MB | 2,000 |
| 100 MB | 1,000 |

Whether GitHub counts compressed or uncompressed bytes is Unverified.

## 4. Git LFS

| Question | Finding | Source |
|---|---|---|
| Overage price | USD 0.07/GiB-month storage, USD 0.0875/GiB download | [Pricing calculator](https://github.com/pricing/calculator?feature=lfs) |
| Who pays? | Always the repository owner, including downloads from forks and Actions | [LFS billing](https://docs.github.com/en/billing/concepts/product-billing/git-lfs) |
| Over quota, no payment method | Storage: no new pushes; clones get pointer files. Bandwidth: LFS is disabled on the account until the next month | same |
| Versions | Every changed version is stored in full. A 50 MB `.blend` saved 200 times is about 10 GB (calculated) | same |
| Deleting objects | They keep counting after removal from Git; the documented route is to delete and recreate the repository | [Removing LFS files](https://docs.github.com/en/repositories/working-with-files/managing-large-files/removing-files-from-git-large-file-storage) |
| Can fork contributors push LFS objects? | Yes, if the repository network already has LFS objects or they have write access to the root. It counts against the **parent's** quota | [LFS collaboration](https://docs.github.com/en/repositories/working-with-files/managing-large-files/collaboration-with-git-large-file-storage) |
| Source archives | Contain pointers by default; if LFS is included, each download uses quota | [LFS in archives](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-git-lfs-objects-in-archives-of-your-repository) |

**Consequence (inference):** once the repository uses LFS, anyone with a fork can consume the project's storage, and anyone cloning can consume its bandwidth. With 2 GiB of LFS files, five full downloads use up the month.

### LFS together with Pages

- GitHub's documentation says LFS "cannot be used with GitHub Pages sites" ([About LFS](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage)).
- The workaround is `actions/checkout` with `lfs: true` (default `false`, [README](https://github.com/actions/checkout#usage)), then `upload-pages-artifact`. The artifact then holds real files rather than pointers. A [community report](https://discourse.gohugo.io/t/github-pages-git-lfs/34217) says this works; we have not tested it.
- Each such checkout downloads from the owner's LFS quota ([LFS billing](https://docs.github.com/en/billing/concepts/product-billing/git-lfs)). Builds per month ≈ 10 GiB ÷ LFS data fetched per build: 500 MiB gives about 20 builds.
- To reduce this: restrict paths with [`lfs.fetchinclude`/`fetchexclude`](https://github.com/git-lfs/git-lfs/blob/main/docs/man/git-lfs-fetch.adoc), or use sparse checkout, where the action skips its bulk LFS fetch ([source](https://github.com/actions/checkout/blob/main/src/git-source-provider.ts)).

## 5. Releases and raw files

| Channel | Browser use | Suitable for | Basis |
|---|---|---|---|
| Release asset | **No**: no `Access-Control-Allow-Origin`; sent as `application/octet-stream` attachment through a signed, expiring redirect | Downloads of `.blend` packages; build input for Actions | Measured on a [git-lfs release](https://github.com/git-lfs/git-lfs/releases/tag/v3.6.1) |
| `raw.githubusercontent.com` | Works technically: CORS `*`, `max-age=300`, but `application/octet-stream` | Occasional single files, not site delivery | Measured |

- Unauthenticated rate limits on raw downloads were tightened in May 2025 ([changelog](https://github.blog/changelog/2025-05-08-updated-rate-limits-for-unauthenticated-requests/)). The numeric limit is Unverified.
- Only people with write access can manage releases ([About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)), so fork contributors cannot upload `.blend` files there themselves.

## 6. GitHub Actions

| Topic | Value for a public repository on a Free plan | Source |
|---|---|---|
| Minutes | Free and unlimited on standard runners; larger runners are always billed | [Runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners), [pricing](https://docs.github.com/en/billing/reference/actions-runner-pricing) |
| Linux/Windows runner | 4 CPU, 16 GB RAM, 14 GB SSD | [Runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) |
| Concurrency | 20 jobs, of which 5 macOS | [Actions limits](https://docs.github.com/en/actions/reference/limits) |
| Job duration | 6 hours | same |
| Cache | 10 GB per repository; entries unused for 7 days are removed | [Caching](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching#usage-limits-and-eviction-policy) |
| Artifact storage | 500 MB listed for Free. The billing page describes metering for private repositories; whether the figure binds public ones is Unverified | [Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) |
| Artifact retention | 90 days by default, 1–90 for public repositories; Pages artifacts default to 1 day | [Retention](https://docs.github.com/en/organizations/managing-organization-settings/configuring-the-retention-period-for-github-actions-artifacts-and-logs-in-your-organization), [action.yml](https://github.com/actions/upload-pages-artifact/blob/main/action.yml) |
| Prohibited | Using Actions as a CDN or for work unrelated to the repository's project | [Additional product terms](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features#actions) |

## 7. Fork pull requests and security

| Topic | `pull_request` | `pull_request_target` |
|---|---|---|
| Code that runs | The PR's merge commit, controlled by the contributor | The base repository's default branch |
| Token from a fork | Read-only | The base repository's token, can be read/write |
| Secrets | Not available | Available |
| Public repository default | Runs; first-time contributors need approval | **Blocked by default policy** |

Source: [Securely using pull_request_target](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target); approval settings: [Actions settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#controlling-changes-from-forks-to-workflows-in-public-repositories).

Recommended settings:

1. Validate contributions with `pull_request` only. Do not enable `pull_request_target`.
2. Require approval for **all external contributors**. The default stops applying once someone has had a trivial change merged ([warning](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#controlling-changes-from-forks-to-workflows-in-public-repositories)).
3. Give only the deploy job `pages: write` and `id-token: write`, and only from `main` ([deploy-pages](https://github.com/actions/deploy-pages#security-considerations)).
4. Pin actions to a commit SHA and do not use self-hosted runners on the public repository ([Secure use](https://docs.github.com/en/actions/reference/security/secure-use)).
5. Treat `.blend` files as untrusted: they can contain Python scripts. Blender disables automatic execution by default ([Blender manual](https://docs.blender.org/manual/en/latest/advanced/scripting/security.html)); keep it disabled in CI.

### File size and path rules

Push rulesets can block by file size, path and extension, but only for **private or internal** repositories ([About rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets#push-rulesets)). The public repository therefore needs a CI check, made a required status check on `main`. A CI check runs after the push, so it stops the merge, not the upload to the fork.

## 8. Fetching only part of the repository

| Technique | Effect | Source |
|---|---|---|
| `git clone --filter=blob:none` | Fetches commits and trees; file contents on demand. Suits contributors | [GitHub blog](https://github.blog/open-source/git/get-up-to-speed-with-partial-clone-and-shallow-clone/) |
| `git clone --sparse` + `git sparse-checkout` | Limits which folders are in the working copy | [git-clone](https://git-scm.com/docs/git-clone) |
| Shallow (`--depth 1`) | Latest commit only; the default in `actions/checkout` | [checkout](https://github.com/actions/checkout) |
| `GIT_LFS_SKIP_SMUDGE=1` | Leaves LFS files as pointers, so nothing is downloaded | [git-lfs-config](https://github.com/git-lfs/git-lfs/blob/main/docs/man/git-lfs-config.adoc) |

Partial clone plus sparse checkout lets a contributor fetch one district instead of the whole model library. A committed `.lfsconfig` with `lfs.fetchexclude` can do the same for LFS files.

> **Reconciled 2026-12-30.** Two proposals below were changed: the separate model repository is divided **by municipality**, starting with `Oslo` ([ADR-0015](../decisions/ADR-0015-repository.md)), and generated GLB files are **not** committed ([ADR-0009](../decisions/ADR-0009-binary-storage.md)). The `.blend` cap is 25 MB.

## 9. Implications for Virtual Norway

| Content | Recommendation at launch | Move when |
|---|---|---|
| Optimised `.glb`, manifests | Plain Git, published through Pages under a configurable asset base URL | Site approaches 800 MB or traffic 70 GB/month → object storage (R2 is the cheapest match, see [hosting-pricing.md](hosting-pricing.md)) |
| Editable `.blend` | A separate public source repository, plain Git, no LFS, file-size cap enforced in CI (proposal: 50 MB) | Repository approaches 1 GB → split by area, or move to object storage |
| `.blend` packages for download | Release assets, uploaded by maintainers or a workflow on `main` | No published size or bandwidth limit |
| Git LFS | Avoid while on the free quota | Reconsider with a paid Team plan (250 GiB + 250 GiB) |

The thresholds and the 50 MB cap are proposals, not GitHub limits.

Trade-off: `.blend` in plain Git means every version stays in history permanently. That is acceptable only with a size cap and infrequent, finished commits. The benefit is that forks and pull requests work normally with no quota someone else can use up.

## 10. Unverified

- How strictly GitHub enforces the 100 GB soft limit, and whether it counts compressed bytes.
- The numeric rate limits for Pages and `raw.githubusercontent.com`.
- Whether the 500 MB artifact allowance applies to public repositories.
- LFS files delivered through an Actions-built Pages site: community reports only.
- Fork LFS pushes: documented, not tested.
