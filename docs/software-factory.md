# Software factory

WeedSpray’s Cursor Project scaffolding follows Lauren Tan’s “Poteto pyramid” / software-factory model ([AI Engineer CODE 2026 talk](https://ai.engineer/code/2026/talks/lauren-tan)): invest in trust so agents can verify their own work **before** automating an outer loop. Hobby backyard GCS — not SpaceXSI scale. Product and safety still win: [`GROK.md`](../GROK.md), [`AGENTS.md`](../AGENTS.md), [`agent_prompts/_shared/SAFETY.md`](../agent_prompts/_shared/SAFETY.md). Human confirm before every spray. Do not invent PX4 params.

**Developer how-to:** [factory.md](factory.md) (day-to-day loop, skills, verify menu, release checklist).

## Poteto pyramid → WeedSpray

| Layer (wide → tip) | What Tan invests in | WeedSpray |
|---|---|---|
| **Codebase** | APIs / layout that make wrong code hard to write | Mission FSM, frozen class map, `FakeVehicle`, `bot_files/` contracts |
| **Static analysis** | Lints, types, compilers, tests, CI | `make check` (ruff + format --check + pytest), TDD, dashboard TS build |
| **Verification** | Runtime + formal + UI property fuzz | Feature map + `/runtime-verify`; [formal-verification.md](formal-verification.md); [bombadil.md](bombadil.md); live accept when asked |
| **Prose** | Rules, skills, `AGENTS.md` for judgment only | `.agents/rules`, `.agents/skills` (vendor adapters under `.cursor/` etc.) — promote corrections into checks |
| **Human review** | Look at verification artifacts last | Always for spray/safety; see [release-factory.md](release-factory.md) deny list |

## Inner loop (do this first)

When an agent repeats a mistake:

1. Prefer a **deterministic check** (pytest, ruff, contract assert) or an API change that removes the mistake.
2. Clean up old copies of the workaround so the next agent does not learn from them.
3. Only then add or tweak prose (rules/skills/`AGENTS.md`).
4. Strengthen verification (feature map / formal / Bombadil) before scaling automation.

Skill: `/promote-correction`. Agent: `factory-gardener`.

Do **not** automate a bad inner loop.

## Outer loop (release factory)

Tan: release → Cursor project → fuzz as user → fix PR → auto-merge.

WeedSpray: [release-factory.md](release-factory.md) — auto-merge **allowlist only**; **never** auto-merge pump/confirm/Offboard/PX4/loop safety paths. Skill: `/release-factory`. Agent: `factory-orchestrator`.

## Feature map

[feature-map.md](feature-map.md)

## Factory agents and skills

| Kind | Name | Role |
|---|---|---|
| Agent | `factory-gardener` | Turn corrections into lint/tests/API |
| Agent | `verifier` | Feature-map evidence |
| Agent | `factory-orchestrator` | Release batches + merge policy |
| Skill | `/promote-correction` | Correction → check |
| Skill | `/runtime-verify` | Feature-map + `make check` |
| Skill | `/formal-verify` | TLA+/Lean scaffolding under `formal/` |
| Skill | `/bombadil-ui-fuzz` | Dashboard property fuzz scaffolding |
| Skill | `/release-factory` | Release-triggered outer loop |

Domain + research agents remain the workers (`mission-backend`, `vision`, `weeds`, `px4`, `dashboard`, …).

## Docstring / comment policy

Keep Google-style **docstrings** (GROK). Ban **workaround justification** comments that teach agents to copy hacks — not API docs.

## Operate

1. Read [feature-map.md](feature-map.md) before UI/mission verification.
2. After correcting an agent: `/promote-correction` or `factory-gardener`.
3. Before claiming done: `/runtime-verify` (add `/formal-verify` / `/bombadil-ui-fuzz` when relevant).
4. Release batches: `/release-factory` / `factory-orchestrator` only when inner loop is green.
