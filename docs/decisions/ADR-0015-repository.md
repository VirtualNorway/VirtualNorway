# ADR-0015: One shared code repository, one model repository per municipality

**Status:** Accepted, 2026-12-30, by the project owner.

**History:** The first draft the same day proposed a single repository, split later by map tile. The owner suggested municipalities, and the draft was revised before acceptance.

## Context

Blender files stay in Git history forever and will outgrow one repository. People think in places, not in map tiles, and reviewers will know their own town.

**Decision drivers:** Small downloads; local ownership; no secrets shared between repositories; shared code fixed in one place.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Everything in one repository | Simplest start | Real models bloat it for good; merge rights cannot be given for one place only |
| One code and one model repository | Small code clone | Must be split again as soon as a second city joins |
| **Code repository plus one per municipality** | Clear names, own maintainers, small clones, a fault stays local | More repositories to set up and keep in step |
| Model repositories by tile range | Never affected by border changes | Means nothing to people |
| Complete copy of code per municipality | Fully independent | Every fix must be copied everywhere |
| Submodules | Linked versions | Common source of beginner errors |

## Decision

- `VirtualNorway` holds the viewer, tools, schemas, shared components, documentation and the list of regions. It never holds real buildings.
- Each municipality gets a repository holding only its buildings and registry. The first is `oslo` (created 2026-12-30 with the name [`Oslo`](https://github.com/VirtualNorway/Oslo)).
- Each municipality repository checks and publishes **its own files to its own Pages site**, using workflows and tools pinned from `VirtualNorway`. The viewer combines the sites.
- Create a municipality repository only when a maintainer is ready. Create `oslo` before the first permanent registry or real model is committed.
- Municipality names never appear in building IDs, folder paths inside a repository, or permanent links.

## Consequences

- **Gain:** Merging in one municipality cannot change another, or the viewer. The 1 GB Pages limit applies per municipality.
- **Gain:** No cross-repository secret. A workflow token [only works in its own repository](https://docs.github.com/en/actions/concepts/security/github_token), so a central build would need one.
- **Trade-off:** Tool updates must be taken into each repository. About 3–5 extra hours for the first one **[A]**.
- **Trade-off:** Contributors must find the right repository. `vn` and the "improve this" link do that for them.
- **Trade-off:** Oslo may need more than one repository later, and map tiles on a border are served by two.

## Outstanding

- **Questions:** Where to split Oslo if it nears 4 GB. Whether GitHub looks at traffic per site or for the whole organisation.
- **Validation:** POC 03 loads a region from another address. POC 11 runs the full cycle in a separate repository without shared secrets.

## References

- [Repository](../architecture/repository.md)
- [Pipeline](../architecture/pipeline.md)
- [GitHub platform](../research/github-platform.md)
