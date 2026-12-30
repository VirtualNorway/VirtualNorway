# ADR-0019: Staged contracts, command line and skills for any agent

**Status:** Proposed, 2026-12-30. Awaiting project owner.

## Context

Contributors use different agents and pay for them.

**Decision drivers:** Provider independence; resumable; safe; cheap.

## Alternatives

| Alternative | For | Against |
|---|---|---|
| Contracts, `vn` commands, one agent | Works everywhere | Less automation |
| Many specialised agents | Parallel | Costly, tool-specific |
| MCP servers | Convenient in some tools | Blender servers run arbitrary code; more to maintain |
| Central AI service | Uniform | Project pays |

## Proposed decision

Seven stages with file outputs and two human approvals. `AGENTS.md` is canonical, `CLAUDE.md` imports it, skills in `.agents/skills`.

## Consequences

- **Gain:** People can follow the same path without AI.
- **Trade-off:** Humans must actually check.

## Outstanding

- **Questions:** Skill quality across providers.
- **Validation:** POC 06, 15.

## References

- [AI agents](../architecture/ai-agents.md)
- [Contracts](../specifications/agent-contracts.md)
