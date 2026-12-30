# ADR-0020: GitHub-native: claim, pull request, automatic report, human review

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Contribution is the product.

**Decision drivers:** Low threshold; short review; no privileged automation.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Issues and pull requests | Built in, free | Git knowledge or web upload |
| Upload site | Easiest for artists | Backend and moderation |
| E-mail | Universal | Manual work |

## Proposed decision

Claims by issue form in the municipality's repository, one building per pull request, committed contact sheet, report in job summary. Blender kit hides Git where possible.

## Consequences

- **Gain:** No server or bot with write access is needed.
- **Trade-off:** GitHub account required.

## Outstanding

- **Questions:** Whether artists manage it.
- **Validation:** POC 11, 15.

## References

- [Workflow](../community/contribution-workflow.md)
