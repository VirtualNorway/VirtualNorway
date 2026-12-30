# Repository and storage

Status: repository structure **Accepted** 2026-12-30 ([ADR-0015](../decisions/ADR-0015-repository.md)); file storage rules **Proposed** ([ADR-0009](../decisions/ADR-0009-binary-storage.md)). Limits: [GitHub platform](../research/github-platform.md). Growth model: [capacity](../operations/capacity-and-cost.md).

## Recommendation

One repository for shared code, and one per municipality for buildings. Plain Git, **no Git LFS**, no generated files. The first municipality repository is [`Oslo`](https://github.com/VirtualNorway/Oslo), created by the owner on 2026-12-30. It holds only generated data for the [Røa demo](../research/roa-demo.md) so far, not the layout below. Web addresses need the capital O.

```mermaid
flowchart LR
  subgraph VN[VirtualNorway: shared code]
    TOOLS[tools, schemas,<br/>library, workflows]
    LIST[regions.json]
    VIEW[viewer]
  end
  subgraph REG[One per municipality]
    OSLO[oslo<br/>buildings, registry]
    NEXT[next municipality<br/>when it has a maintainer]
  end
  TOOLS -->|pinned version| OSLO
  TOOLS -->|pinned version| NEXT
  OSLO --> OS[(Oslo site<br/>world.json, assets)]
  NEXT --> NS[(its own site)]
  VIEW --> MAIN[(virtualnorway.net)]
  LIST --> MAIN
  OS -->|read by viewer| MAIN
  NS -->|read by viewer| MAIN
```

In these documents a **region** is the area published by one such repository. Normally that is one municipality.

### Shared repository

```text
VirtualNorway/
  README.md  AGENTS.md  CLAUDE.md  CONTRIBUTING.md
  regions.json        which regions exist and where they are published
  .github/            workflows, including those the regions reuse; CODEOWNERS
  .agents/skills/     agent skills (originals); generated copy in .claude/skills/
  docs/
  schemas/            JSON Schemas, moved from docs/specifications/schemas
  viewer/             TypeScript application, own package.json
  tools/
    vn/               command line, Python standard library only
    kit/              Blender add-on and export script (GPL)
    build/            baseline builder, packager, containers
  library/            components and materials, shared by all regions
  testdata/           tiny synthetic world for tests
  integrations/unity/ later
```

### Municipality repository

```text
oslo/
  README.md  AGENTS.md  CLAUDE.md  CONTRIBUTING.md
  region.json         name, municipality number, frame origin, pinned VirtualNorway version
  .github/            short workflows that call the shared ones; issue forms; CODEOWNERS
  .agents/skills/     copy from the pinned version, also in .claude/skills/
  sources/            checksums and licence copies of the datasets used
  world/
    15/{x}/{y}/
      registry.json
      vnb-xxxxxxxxxx/ one folder per contributed building
```

None of this exists yet. The [backlog](../roadmap/backlog.md) says when each part is made.

### Which repository?

| You want to | Go to |
|---|---|
| Improve or claim a building, correct a fact, report a wrong roof | The municipality |
| Request removal of a building | The municipality; the rights steward covers all of them |
| Add a window type or material | `VirtualNorway`, `library/` |
| Change the viewer, a tool, a rule or an architecture decision | `VirtualNorway` |
| Ask a question | Discussions in `VirtualNorway` |

People rarely need to know: the building panel's "improve this" link and `vn start` pick the repository from `regions.json`.

### Changes from the brief's structure

| Brief | Proposal | Reason |
|---|---|---|
| Everything in one repository | Code separate from buildings | Models stay in history for good, and each town can have its own reviewers |
| `norway/oslo/bjorvika/buildings/` | `15/{x}/{y}/{id}` inside `Oslo` | Neighbourhood borders are disputed and change. A tile never does, still allows checking out one area, and keeps folders small |
| `exports/threejs/`, `exports/unity/` | Nothing | Generated; one GLB serves both |
| `sources.json`, `README.md` per building | Inside `building.json` | One file to keep consistent |
| `blender/generate.py` | `recipe.json` | No contributed code in builds |

People do not browse tiles. `vn find "Thorvald Meyers gate 31"` and the building page's "source" link lead to the right folder, and a generated index per area lists buildings by address.

## Municipal borders

Map tiles do not follow municipal borders, and municipalities merge and split. These rules keep that from breaking anything:

| Situation | Rule |
|---|---|
| Which region owns a building? | The one whose boundary contains its anchor at first import. Boundaries come from Kartverket's [open dataset](../research/dataset-catalogue.md) |
| A tile crosses the border | Both regions publish that tile, each with **only its own** buildings. The viewer shows both, and takes terrain from the region listed first |
| A detailed model replaces a simple one | Only within the same region |
| Two regions create the same ID | Very unlikely with random IDs; the importer also checks the published IDs of all regions |
| Border change or merger | The building's folder and registry row move to the other repository. **ID and link stay the same.** Older history remains in the first repository, linked from the commit |
| Municipality renamed | Only the name in `region.json` and `regions.json` changes |

Automatic checks against neighbours cannot see across a border. Reviewers compare those few buildings by eye.

## Keeping repositories in step

- `region.json` names one exact version of `VirtualNorway`. Workflows, tools, schemas and library all come from it. GitHub allows [workflows in a public repository to be reused by others](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations), fixed to a commit.
- Taking a new version is an ordinary pull request in the municipality, showing before and after renders when geometry changes. One region can wait without blocking the others.
- The viewer supports the current and the previous manifest version, so regions need not update on the same day.
- With one region, the shared files are copied by hand. **Write a sync tool only when a second region exists.**

## What goes where

All of these belong to the municipality repository, except the library, which is shared.

| File | Authority | In Git | Built in CI | Published | Kept long term |
|---|---|---|---|---|---|
| `building.json`, `recipe.json`, `dossier.json` | Source | Yes | – | Record JSON | Git |
| `model.blend`, original textures | Source | Yes, ≤ 25 MB | – | Zip in Releases | Git, Releases |
| `preview.jpg` | Convenience | Yes, ≤ 300 KB | Compared | Page image | Git |
| Registry | Source | Yes | – | Search index | Git |
| Canonical GLB | Derived | **No** | Yes | Releases | Releases |
| Web GLBs, tiles, manifest | Derived | **No** | Yes | Pages | Rebuildable |
| Baseline, terrain | Derived from open data | **No** | On demand | Pages | Releases, versioned |
| Downloaded datasets | External | **No** | Cached | No | Checksum and licence copy in `sources/` |
| Reference photographs | External | **No**, link and credit only | – | No | With the photographer |

## Why not Git LFS

It is the usual answer for `.blend` files, and here it is the wrong one:

- The free allowance is 10 GiB of downloads a month, **paid by the project owner even when a fork or a build does the downloading**. With 2 GiB of files, five complete downloads end the month and LFS stops working for everyone.
- Anyone with a fork can fill the project's storage allowance.
- Removing files from the allowance means recreating the repository.

Plain Git has no such meter. Its cost is permanent history, so the rules are: size cap, submit finished work rather than every save, squash merge, and recipes where possible.

## Growth

The first limit is history from hand-made buildings, not the website. With the [capacity model's](../operations/capacity-and-cost.md) assumptions, one municipality repository holds:

| Repository size | Only `.blend` | 70% recipes | Only recipes |
|---|---|---|---|
| 1 GB (GitHub's ideal) | 76 buildings | 208 | 833 |
| 5 GB (strongly recommended limit) | 379 | 1,042 | 4,167 |

| Stage | Structure | Trigger to move on |
|---|---|---|
| Tools and synthetic tests | `VirtualNorway` only | First permanent registry or real model |
| Pilot, inner Oslo | Plus `Oslo` | At 1 GB, measure clone time and file sizes. At 4 GB, split |
| All of Oslo | Possibly several, for example `Oslo` and `Oslo-West`, divided by whole tiles and listed as separate regions | A part reaches 4 GB again |
| Several cities | One repository per municipality with its own maintainer | – |
| Nationwide | Text in Git, binary files in object storage addressed by hash, fetched by `vn` | More repositories than the maintainers can keep up to date |

**Do not create empty repositories** for municipalities without a maintainer. Each needs permissions, checks and updates. A simple baseline for a place without contributors can be published later without a repository of its own.

### Options rejected

| Option | Reason |
|---|---|
| One repository until 1 GB, then split by tile | Our first proposal. The first real models would stay in the code repository's history, contributors would have to change repository later, and tile ranges mean nothing to people |
| Full copy of the code in each municipality | Every fix must be repeated |
| Git submodules | Well-known source of beginner errors |
| LFS from the start | See above |
| Content-addressed object storage from the start | Needs upload rights and a paid account; breaks ordinary pull requests |
| Releases as primary store | Only maintainers can upload; no review of changes |

## Small downloads

| Contributor | Gets |
|---|---|
| Web developer | `VirtualNorway` only, with `testdata/`. No building files at all |
| One area | `git clone --filter=blob:none --sparse` of the municipality, plus its tile folders; `vn start {id}` does it automatically |
| One building, no Git | Zip from the building page; upload through GitHub's website, which accepts files up to 25 MB |

`vn` is not part of the municipality repository. The Blender kit contains it; others download one file from a `VirtualNorway` release. `vn doctor` warns when it differs from the version in `region.json`.

## Conflicts

Binary files cannot be merged. One building per folder, one claim per building and small pull requests make conflicts rare. If two people still change the same `.blend`, the first merged wins and the second reapplies the work. File locking needs LFS and write access, so it is not used.
