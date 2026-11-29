# Multi-tool agent layout

WeedSpray is used from **Cursor**, **Grok Build**, **Gemini CLI**, **Codex**, and **Claude Code**. Domain content (skills, agents, rules) has a **single source of truth** under [`.agents/`](../.agents/). Each tool gets a thin adapter so it can discover that content without five divergent copies.

Non-negotiables still live in [`AGENTS.md`](../AGENTS.md) / [`GROK.md`](../GROK.md): human confirm before spray; no invented PX4 params; no local-`z`-as-AGL; `make check` after Python; bot_files ingest rules.

## Source of truth

```
.agents/
  skills/<name>/SKILL.md   # workflows
  agents/<name>.md         # subagents / Task specialists
  rules/<name>.md          # shared rule body + globs metadata
```

Grok Bot paste profiles stay in [`agent_prompts/`](../agent_prompts/) (separate from IDE/CLI discovery). Normative Bot contracts stay in [`bot_files/`](../bot_files/). Grok-only ingest/Obsidian notes stay in [`.grok/rules/`](../.grok/rules/).

## What each tool reads

| Tool | Always-on instructions | Skills | Agents / subagents | Rules |
|---|---|---|---|---|
| **Cursor** | `AGENTS.md` (+ project rules) | `.cursor/skills` → `.agents/skills` (also reads `.agents/skills` natively) | `.cursor/agents` → `.agents/agents` | `.cursor/rules/*.mdc` (generated) |
| **Grok Build** | `AGENTS.md`, `GROK.md`, `CLAUDE.md` family; compat scans vendor dirs | `.grok/skills` → `.agents/skills` (also `.agents/skills`) | `.grok/agents` → `.agents/agents` | `.grok/rules/*.md` (native) + compat `.cursor/rules` / `.claude/rules` |
| **Gemini CLI** | `GEMINI.md` + `AGENTS.md` via `.gemini/settings.json` | `.agents/skills` (workspace alias) | `.gemini/agents` → `.agents/agents` | Context files / imported docs (no separate rules dir required) |
| **Codex** | `AGENTS.md` | `.agents/skills` (repo skills path) | `.codex/agents` → `.agents/agents` | Guidance in `AGENTS.md`; no separate project rules tree required |
| **Claude Code** | `CLAUDE.md` → `AGENTS.md` / `GROK.md` (also reads `AGENTS.md`) | `.claude/skills` → `.agents/skills` | `.claude/agents` → `.agents/agents` | `.claude/rules/*.md` (generated, `paths:` frontmatter) |

Root adapter files:

- [`AGENTS.md`](../AGENTS.md) — short always-on gate (Cursor / Codex / shared)
- [`GROK.md`](../GROK.md) — full Grok Build instruction set
- [`CLAUDE.md`](../CLAUDE.md) — Claude entry pointing at AGENTS/GROK
- [`GEMINI.md`](../GEMINI.md) — Gemini entry importing AGENTS/GROK

## Rules generation

Shared rules use Cursor-oriented `globs` in `.agents/rules/`. Adapters:

```bash
uv run python scripts/sync_agent_rules.py          # write .cursor/rules/*.mdc + .claude/rules/*.md
uv run python scripts/sync_agent_rules.py --check  # exit 1 if stale
make agent-rules                                   # same as sync
```

Do **not** hand-edit generated `.cursor/rules/*.mdc` or `.claude/rules/*.md`; change `.agents/rules/` and re-sync.

## Edit checklist

1. Skill or agent change → edit under `.agents/` only.
2. Path-scoped rule change → edit `.agents/rules/`, run `make agent-rules`.
3. Always-on safety / process → update `AGENTS.md` and, if product detail, `GROK.md`.
4. After Python: TDD then `make check`.
