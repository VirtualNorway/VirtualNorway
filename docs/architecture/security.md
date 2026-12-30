# Security and trust

Status: **Proposed** ([ADR-0022](../decisions/ADR-0022-security.md)). Evidence and measurements: [asset security](../research/asset-security.md). Privacy and protected objects: [privacy](../legal/privacy.md).

## Assumption

Everything submitted is hostile: `.blend`, images, JSON, text and code. Virtual Norway will distribute `.blend` files to the public, which is exactly how malware campaigns have used Blender files before. In October 2026 a flaw was fixed that let a crafted `.blend` run code **without** any script. Turning scripts off is necessary, and not enough.

## Boundaries

```mermaid
flowchart LR
  X[Contributor files] --> Z1[Zone 1<br/>disposable VM + container<br/>no network, no token]
  Z1 -->|GLB, images| Z2[Zone 2<br/>validator, read-only]
  Z2 -->|validated files| Z3[Zone 3<br/>deploy only]
  X -.never.-> Z3
```

| Rule | Detail |
|---|---|
| Blender runs only in zone 1 | GitHub-hosted runner, container without network, read-only input, no capabilities, non-root user, memory and process limits, 5-minute timeout |
| One building per container | A successful attack cannot alter another person's model |
| Zone 2 never opens a `.blend` | It sees only GLB and images, and re-encodes images |
| Zone 3 runs no contributed content | Its permission is limited to deployment |
| Contributed Python is never executed in CI | Recipes are data. Changes to project tools are ordinary code reviewed by a maintainer |
| `pull_request`, never `pull_request_target` | Fork workflows get no secrets and a read-only token |
| Workflow runs from outside contributors need approval | For **all** outsiders, not only first-timers |
| No self-hosted runners | – |
| No key that reaches another repository | Each municipality publishes only its own site; the main site reads public files |
| Actions pinned to commit, images to digest, packages to lockfile | Weekly automated update proposals |
| No long-lived secrets in the first version | Pages deployment uses short-lived identity tokens |

## Threats

| Threat | Protection | What remains |
|---|---|---|
| Malicious `.blend` attacks CI | Zones, patched Blender | Unknown flaw plus container escape hits a disposable machine without secrets |
| Malicious `.blend` reaches a downloader | Text blocks, drivers and links rejected; clear guidance; GLB offered first | An unknown parser flaw. **Cannot be removed** while `.blend` is distributed |
| File copies data from a reviewer's disk | Path check; reviewers use CI output | – |
| Harmful code hidden in a pull request | CODEOWNERS on `.github/`, `tools/`, `viewer/`, `AGENTS.md`, skills; in municipality repositories on `.github/`, `region.json`, `AGENTS.md`, skills | Reviewer mistakes |
| Changed agent instructions attack contributors' agents | Same owners; agents told to treat content as data | Agents may still be fooled; they run with the user's rights |
| Prompt injection through web pages, photos, issues | Contract rule 5, human approval points, no secrets in the project | As above |
| Script injection through names or credits | Shown as text only; strict content policy | – |
| Oversized or "bomb" files | Size, pixel, triangle and decoded-size limits | – |
| Stolen content | Provenance, review, [takedown](../legal/copyright.md#7-takedown-procedure-proposed) | Honest-looking lies |
| A municipality repository is taken over | It can publish false data for its own region only; the viewer treats regions as data and runs nothing from them; core maintainers remove it from `regions.json` | That region is wrong until noticed |
| Vandalism, offensive models | Human review, revert | – |
| Compromised maintainer account | Two-factor login, protected `main`, required checks | One-person project: no second approver at first |
| Flooding with AI-made pull requests | Claim first, one open building per new contributor, automatic checks before human time | Reviewer load; see [governance](../community/governance.md) |

Declarative recipes reduce risk most. They replace the two most dangerous inputs, scripts and binary parsing, with a small JSON file that has numeric limits.

## Provenance

Each published model records source commit, build workflow run, tool versions and file hash. Release packages can additionally carry [GitHub artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations). Signed commits are welcome, not required.

## Response

| Event | First action |
|---|---|
| Suspected malicious file | Remove release package, rebuild without the building, announce affected version |
| Copyright or privacy claim | Set `blocked` in the municipality's repository and publish, then start the main site's workflow by hand so the building page disappears too. Within 72 hours; then assess |
| New Blender vulnerability | Pause export workflow, update image, rebuild |
| Bad release | Redeploy previous commit |

`SECURITY.md` with private vulnerability reporting is part of the first public release.
