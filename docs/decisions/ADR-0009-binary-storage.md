# ADR-0009: Plain Git with size caps, no Git LFS

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

`.blend` files do not compress across versions. LFS is the common answer.

**Decision drivers:** Forks must work; no metered bill; reviewable changes.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Plain Git with caps | Works everywhere, no quota | History grows forever |
| Git LFS | Small clones | 10 GiB downloads a month paid by owner, exhausted by five full downloads of 2 GiB; forks can fill it |
| Releases | No total limit | Maintainer upload only |
| Object storage | Scales | Accounts, keys, no normal pull request |

## Proposed decision

Commit `.blend` (25 MB cap) and textures to plain Git. Never commit GLB. Publish packages in Releases.

## Consequences

- **Gain:** Ordinary pull requests from any fork.
- **Trade-off:** About 76 hand-made buildings per GB of history, in the municipality's repository.

## Outstanding

- **Questions:** Real file sizes.
- **Validation:** Record sizes from POC 06 and 12 and rerun the capacity model.

## References

- [Repository](../architecture/repository.md)
- [GitHub platform](../research/github-platform.md#4-git-lfs)
