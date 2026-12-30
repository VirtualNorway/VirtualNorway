# ADR-0029: Unity as consumer without its own export

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Unity is a target platform but proprietary.

**Decision drivers:** No dependency; correct import; little maintenance.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Documented GLB import with glTFast | No project code, open package | Manual placement |
| Unity package now | Convenient | Maintenance without users |
| Prefabs or AssetBundles | Native | Version-bound, need Unity to build |
| Unity in CI | Automatic test | Personal licence may not be used with Unity Build Server |

## Proposed decision

Test import manually once per profile change. Offer a small C# package only after requests.

## Consequences

- **Gain:** Core stays free of Unity.
- **Trade-off:** Import errors could appear between manual tests.

## Outstanding

- **Questions:** Direction of axes in a real import; experimental meshopt package.
- **Validation:** POC 08.

## References

- [Unity](../research/unity.md)
