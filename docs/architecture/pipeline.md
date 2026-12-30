# Build and publishing pipeline

Status: **Proposed** ([ADR-0020](../decisions/ADR-0020-contribution-workflow.md), [ADR-0021](../decisions/ADR-0021-validation.md)). Platform facts: [GitHub platform](../research/github-platform.md).

Each municipality has its own repository ([ADR-0015](../decisions/ADR-0015-repository.md)) and runs this pipeline for itself. A **region** is what one such repository publishes.

## Life of a building

```mermaid
stateDiagram-v2
  [*] --> Registered: import footprints, assign ID
  Registered --> Baseline: generate volume
  Baseline --> Claimed: contributor claims
  Claimed --> Baseline: 21 days without activity
  Claimed --> Dossier: research approved
  Dossier --> Modelled: recipe or blend
  Modelled --> InReview: pull request
  InReview --> Modelled: changes requested
  InReview --> Published: merged and built
  Published --> Claimed: improvement
  Published --> Baseline: takedown or revert
```

| # | Step | Who or what | Output |
|---|---|---|---|
| 1 | Import footprints, heights, building points | Maintainer runs builder | Dataset snapshot, licence record |
| 2 | Match and assign IDs | Importer | `registry.json` |
| 3 | Generate terrain and baseline | Builder | Baseline package (release asset) |
| 4 | Find buildings needing work | Generated list | Issues, map overlay |
| 5 | Claim, research, model | Contributor | Building package |
| 6 | Check locally | `vn check` | Report |
| 7 | Isolated export and validation | CI, untrusted zone | Canonical GLB, renders, report |
| 8 | Review and merge | Person | Commit on `main` |
| 9 | Export again from `main`, compress, make levels | CI, isolated | `near`, `mid`, merged far |
| 10 | Update tile index and manifest | Packager | New `world.json` for the region |
| 11 | Publish the region's site; attach packages to its release | Publish job | Live in the viewer |
| 12 | Create the static building page | Main site, daily or by hand | `/b/{id}/` with preview image |
| 13 | Roll back when needed | Maintainer | Previous commit redeployed |

## Three trust zones

```mermaid
flowchart LR
  subgraph Z1[Zone 1: untrusted, no network, no secrets]
    A[Open .blend<br/>export canonical GLB<br/>render previews]
  end
  subgraph Z2[Zone 2: read-only]
    B[Validate GLB<br/>never opens .blend]
    C[Compress, levels, tile index]
  end
  subgraph Z3[Zone 3: may publish]
    D[Copy validated files<br/>deploy]
  end
  A -->|GLB and images only| B --> C --> D
```

The same zones apply **before and after** merge. Review does not make a binary file safe.

## Two kinds of publishing

```mermaid
flowchart LR
  subgraph R[oslo repository]
    M1[Merge building] --> B1[Build in three zones] --> S1[(Oslo site<br/>world.json, assets, records)]
  end
  subgraph V[VirtualNorway repository]
    M2[Merge code] --> B2[Build viewer]
    D[Daily or by hand] --> B2
    B2 --> S2[(virtualnorway.net<br/>viewer, regions.json, building pages)]
  end
  S1 -->|public records| D
  S1 -->|loaded by the visitor's browser| S2
```

| | Municipality repository | `VirtualNorway` |
|---|---|---|
| Publishes | Region manifest, models, terrain, records, downloads | Viewer, `regions.json`, building pages |
| When | On every merge | On code merge, and daily for new building pages |
| Can affect | Only its own region | Everything, so only core maintainers merge |

**Neither repository can write to the other.** A workflow's token [is limited to its own repository](https://docs.github.com/en/actions/concepts/security/github_token). Triggering a central build would need a stored key in every municipality, which the [security rules](security.md) forbid. Reading each other's public files needs no key, and Pages [allows files to be loaded from another address](../research/github-platform.md#3-github-pages).

What follows from this:

- A merged building is visible in the viewer without any action in `VirtualNorway`.
- Its permanent link works at once: until the static page exists, the 404 page opens the viewer, which looks the ID up in each region. The page with its preview image for sharing follows within about a day.
- Scheduled runs [can be delayed, and stop after 60 days without activity in the repository](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). The same workflow can always be started by hand.
- Regions keep GitHub's own address, for example `https://virtualnorway.github.io/Oslo/`. It does not show in the visitor's address bar, no DNS entry is needed, and files from a region cannot run as part of the main site. **[H]**, tested in [POC 03](../roadmap/proof-of-concepts.md#poc-03).

## Workflows

The building workflows are written once in `VirtualNorway` and called from each municipality at a fixed commit. The municipality's own workflow files only say when to run and with which rights.

| Workflow | Trigger | Rights | Content |
|---|---|---|---|
| `check` | Pull request | Read-only, no secrets; approval required for all outside contributors | Zones 1 and 2 for changed buildings |
| `publish` | Push to `main` | Zone 3 job only: deploy the region's Pages | Incremental build, deploy |
| `package` | After publish | Write releases, separate job | `.blend` and canonical GLB zip per changed building |
| `baseline` | Manual | Write releases | New baseline version from open data |
| `audit` | Weekly | Read-only | Full rebuild, hash comparison, link and size budget check |

`VirtualNorway` has two of its own: `code-check` for pull requests (viewer, tools and schema tests on `testdata/`), and `site`, which publishes the viewer, `regions.json` and building pages after a merge, daily, or by hand.

## Incremental building

A build step's key is the hash of everything that can change its result:

`key = hash(source files + library versions used + tool image digest + build settings)`

Library, tools and settings come from the `VirtualNorway` version pinned in `region.json`. Changing that version is what triggers the larger rebuilds below.

| Change | Rebuilt |
|---|---|
| One building | That building, its tile's far level and index, manifest |
| Library component version | Recipe buildings that opt in; nothing else |
| Shared material (once shared at runtime) | The material file only |
| Export settings or Blender version | Everything, as a planned release |
| Terrain or baseline dataset | Affected tiles |
| Facts or credits only | Record, page, index |

**Where do unchanged results come from?** From the GitHub Actions cache, keyed as above. Cache entries disappear after seven unused days, which is fine: they can always be rebuilt from source. At an assumed one minute per building and 20 parallel jobs, 500 detailed buildings rebuild in about 25 minutes. When that hurts, results move to object storage with the same keys.

```mermaid
flowchart LR
  SRC[Changed files] --> KEYS[Compute keys]
  KEYS --> HIT{In cache?}
  HIT -->|yes| REUSE[Reuse GLB]
  HIT -->|no| BUILD[Zones 1 and 2]
  BUILD --> STORE[Store by key]
  REUSE & STORE --> TILE[Rebuild affected tiles]
  TILE --> MAN[Write world.json last]
  MAN --> DEP[Deploy whole site as one unit]
```

**Generated GLBs are not committed to Git.** Export was byte-identical in our test on one machine, so the source is enough. Committing both would double history and allow the two to disagree.

## Publishing

- GitHub Pages replaces a region's whole site in one step, so visitors never see half a release.
- Pages caches everything for ten minutes and this cannot be changed. Hashed file names make that harmless for assets. During a switch, an old `world.json` could point to files that were just removed, so the publisher **keeps the files of the previous release** as well.
- Rollback is redeploying an earlier commit of that region. Other regions are untouched. Published files are derived, so nothing else needs restoring.
- Once a region's assets live on object storage: upload new hashed files first, then replace `world.json`.

## Previews before merge

GitHub Pages has no public preview deployments. Instead:

1. The contributor sees the building in the local viewer (`vn preview`).
2. The committed contact sheet shows before and after in the pull request.
3. CI attaches the complete render set and the GLB as an artifact.
4. A reviewer can run `vn preview --pr 123`, which downloads that validated GLB, **not** the `.blend`.

## Local development

| Who | Needs | Command |
|---|---|---|
| Web developer | Node.js | `npm run dev`; uses the small test world in `VirtualNorway`, or live regions through `regions.json` |
| Blender artist | Blender | Kit buttons: get, check, preview |
| Agent user | Blender, Git, agent | `vn` commands |
| Data maintainer | Python, GDAL, container runtime | `vn world build` |

`vn preview` serves a prebuilt viewer from the last release, so modellers never need Node.js.
