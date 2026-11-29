# Shared agent configuration (source of truth)

WeedSpray keeps **one** copy of skills, agents, and rule bodies here. Vendor trees (`.cursor/`, `.claude/`, `.gemini/`, `.grok/`, `.codex/`) are thin adapters: symlinks for skills/agents, generated files for rules whose frontmatter differs by tool.

| Path | Role |
|---|---|
| [`skills/`](skills/) | On-demand workflows (`*/SKILL.md`) |
| [`agents/`](agents/) | Task / subagent prompts (`*.md`) |
| [`rules/`](rules/) | Shared path-scoped rule bodies + frontmatter |

## Edit workflow

1. **Skills / agents:** edit under `.agents/skills/` or `.agents/agents/` only. Symlinks pick up changes.
2. **Rules:** edit `.agents/rules/<name>.md`, then run:

```bash
uv run python scripts/sync_agent_rules.py
# optional CI-style check:
uv run python scripts/sync_agent_rules.py --check
```

3. Always-on gate remains root [`AGENTS.md`](../AGENTS.md) → [`GROK.md`](../GROK.md).

Full multi-tool map: [`docs/agent-tooling.md`](../docs/agent-tooling.md).
