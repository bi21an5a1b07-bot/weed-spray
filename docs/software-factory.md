# Software factory (initial setup)

WeedSpray’s Cursor Project scaffolding follows Lauren Tan’s “Poteto pyramid” / software-factory model ([AI Engineer CODE 2026 talk](https://ai.engineer/code/2026/talks/lauren-tan)): invest in trust so agents can verify their own work **before** automating an outer loop. This is an **initial** factory setup for a hobby backyard GCS — not SpaceXSI’s Grok Bot scale, and not a license to auto-merge flight or pump changes.

Product and safety still win: [`GROK.md`](../GROK.md), [`AGENTS.md`](../AGENTS.md), [`agent_prompts/_shared/SAFETY.md`](../agent_prompts/_shared/SAFETY.md). Human confirm before every spray. Do not invent PX4 params.

## Poteto pyramid → WeedSpray

| Layer (wide → tip) | What Tan invests in | WeedSpray today |
|---|---|---|
| **Codebase** | APIs / layout that make wrong code hard to write | Mission FSM, frozen class map, `FakeVehicle`, explicit `bot_files/` contracts, named layout under `src/weed_spray/` |
| **Static analysis** | Lints, types, compilers, tests, CI | `make check` (ruff + format --check + pytest), TDD mandatory, dashboard TypeScript build |
| **Verification** | Runtime (+ formal later); evidence over line-by-line review | Feature map + `/runtime-verify`; live `make accept` when asked; Chrome/dashboard checks in [acceptance.md](acceptance.md) |
| **Prose** | Rules, skills, `AGENTS.md` for judgment only | `.cursor/rules`, `.cursor/skills`, this doc — prefer promoting corrections into checks, not endless AGENTS lines |
| **Human review** | Look at verification artifacts last | Operator reviews evidence; **never** auto-confirm spray; flight/pump/safety merges stay human |

## Inner loop (do this first)

When an agent repeats a mistake:

1. Prefer a **deterministic check** (pytest, ruff, contract assert) or an API change that removes the mistake.
2. Clean up old copies of the workaround so the next agent does not learn from them.
3. Only then add or tweak prose (rules/skills/`AGENTS.md`).
4. Strengthen verification (feature map path + evidence) before scaling automation.

Skill: `/promote-correction`. Agent: `factory-gardener`.

Do **not** automate a bad inner loop. If `make check` and FakeVehicle tests are red or missing, do not spin outer-loop fuzz/fix factories.

## Outer loop (scaffolded, not fully automated)

Tan’s Grok Bot outer loop: release → Cursor project → fuzz app as a user → fix PR per bug → auto-merge.

WeedSpray mapping (initial):

| Step | WeedSpray stand-in | Gate |
|---|---|---|
| Trigger | Operator asks, or after a tagged SITL “green enough” run | Never silent on real hardware |
| Exercise | Feature map paths; optional `make accept` / dashboard Chrome | SIH hover may fail honestly |
| Fix | Domain agents (`mission-backend`, `dashboard`, …) open a PR | TDD + `make check` |
| Merge | **Human** for flight, pump, confirm, PX4 contracts | No auto-merge of spray/safety paths |

Agent: `factory-orchestrator` (coordinates; does not auto-merge safety). Agent: `verifier` (produces evidence). Skill: `/runtime-verify`.

## Feature map

Shared operator vocabulary for requests and verification: [feature-map.md](feature-map.md).

## Factory agents and skills

| Kind | Name | Role |
|---|---|---|
| Agent | `factory-gardener` | Turn corrections into lint/tests/API; weed workarounds |
| Agent | `verifier` | Run checks; exercise feature map; collect evidence |
| Agent | `factory-orchestrator` | Outer-loop coordination without weakening confirm |
| Skill | `/promote-correction` | Correction → deterministic check workflow |
| Skill | `/runtime-verify` | Inner-loop verify + optional live accept |

Domain agents (`mission-backend`, `vision`, `sitl-harness`, `dashboard`, research roster) stay the workers. Factory roles are the trust layer around them.

## Explicitly out of scope (for now)

- Auto-merge of PRs that touch pump, confirm, Offboard, or real-hardware paths
- Banning API docstrings (GROK requires Google-style docstrings; ban **workaround justification** comments, not function docs)
- Formal verification (TLA+ / Lean) and Bombadil-style UI property fuzz as default CI
- YOLO training, Gazebo lidar, companion Pi image unless asked

## Operate

1. Read [feature-map.md](feature-map.md) before UI/mission verification work.
2. After correcting an agent: run `/promote-correction` (or delegate `factory-gardener`).
3. Before claiming done: `/runtime-verify` or delegate `verifier`.
4. Only ask `factory-orchestrator` for multi-agent outer-loop batches once the inner loop is green.
