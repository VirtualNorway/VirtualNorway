# Community and governance

Status: **Proposed**. Evidence on comparable projects: [existing solutions](../research/existing-solutions.md#community-lessons).

## Expectation

Plan for **one to five active people, not hundreds.** The 3D Model Repository collected 141 models from 41 people in about nine years, 40% of them by one person. FlightGear's scenery has 8,872 models. The likely differences: FlightGear shows contributions to every user automatically, reuses models widely and accepts very small contributions. Those three are design requirements here.

## Roles

| Role | Can | How |
|---|---|---|
| Contributor | Submit | First pull request or fact |
| Reviewer | Approve buildings in an area | Three accepted buildings and an invitation |
| Municipality maintainer | Merge buildings in that municipality's repository | Sustained reviewing |
| Core maintainer | Merge tools, workflows, publish | Invitation by core maintainers |
| Rights steward | Decide rights status, handle takedowns | Named person; owner at first |
| Owner | Final decision, domain, organisation | Project owner, until a different structure is agreed |

CODEOWNERS requires a core maintainer for `.github/`, `tools/`, `viewer/`, `schemas/`, `AGENTS.md` and skills. Municipality repositories contain no code, so their maintainers can merge buildings without any right to change tools or the viewer. A new municipality repository is created when someone is ready to maintain it.

## Decisions

- Small changes: one approving maintainer.
- Architecture, licences, data sources, quality rules: an [ADR](../decisions/README.md) open for comment for at least seven days.
- Disagreement: discussion, then core maintainers, then the owner. Give reasons in writing.
- How a building looks: sourced evidence beats opinion. With equal evidence, the current version stays.

## Protecting reviewer time

Review is the scarcest resource, and AI increases submissions faster than reviewers.

1. No human review until automatic checks pass.
2. New contributors have one open building at a time.
3. The contributor states which checks they made themselves.
4. Unreviewed work is not left silent: a reply within seven days, even if it is only "in the queue".
5. Low-effort bulk submissions are closed with a link to the guide.

## Recognition

- Name on the building panel, permanent page and inside the GLB.
- Component authors credited wherever the component is used.
- Researchers, photographers and reviewers credited, not only modellers.
- Release notes list everyone. No rankings by number of buildings: they reward quantity over care.
- "Building ownership" is avoided as a term. People are *credited*, and anyone may improve a building.

## Conduct and moderation

Adopt the [Contributor Covenant](https://www.contributor-covenant.org/) with a named contact before public launch. Two people should be able to handle reports; one of them may be from outside the project. Residents' privacy requests are always handled without public debate.

## Finding contributors

| When | Action |
|---|---|
| Before launch | Talk to 3D Model Repository, worldhood and Grand Theft City; ask five Blender artists to try the kit |
| Launch | Local angle: "Is your building here?" to residents, Murbyen Oslo, local history group |
| First year | Monthly challenge on one street; one modelling evening; one course or thesis with a university |
| Later | Schools, architects, technology meetups |

Good first tasks must exist before any promotion.

## Money

- GitHub Sponsors or similar after launch, with public use of funds: domain, storage, legal advice.
- Pages permits donation links but not commercial services.
- No paid placement or paid priority for buildings.

## Continuity

| Risk | Action | When |
|---|---|---|
| Owner unavailable | Second organisation owner and written access list for domain and GitHub | Before public launch |
| GitHub account lost | Monthly mirror to another provider | From first release |
| Legal responsibility on one person | Consider an association (*forening*) or a host organisation | When money or several maintainers arrive |
| Project ends | Everything needed to continue is in Git and Releases; licences allow it | From day one |
