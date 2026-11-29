# Claude Code — weed-spray

Follow [`AGENTS.md`](AGENTS.md) (always-on gate) and [`GROK.md`](GROK.md) (full Build rules). Non-negotiables are listed there; do not weaken them.

## Discovery in this repo

| Kind | Path |
|---|---|
| Instructions | `CLAUDE.md` (this file) → `AGENTS.md` → `GROK.md` |
| Rules | `.claude/rules/` (generated from `.agents/rules/`) |
| Skills | `.claude/skills` → `.agents/skills/` |
| Subagents | `.claude/agents` → `.agents/agents/` |

Shared layout docs: [`docs/agent-tooling.md`](docs/agent-tooling.md). After editing shared rules, run `uv run python scripts/sync_agent_rules.py`.
