# Agent notes (weed-spray)

Follow [`GROK.md`](GROK.md) for this repository. That file is the Grok Build instruction set and wins on product/safety detail. This file is the always-on Cursor / agent entry point.

## Non-negotiables

- Human confirm before every spray. Inject is not confirm. Unconfirmed ids never pulse the pump.
- Do not invent PX4 params. Do not write `COM_RCL_EXCEPT` bit 2 or disable `NAV_RCL_ACT`. Unknown enums stay unknown ([`bot_files/px4_offboard.md`](bot_files/px4_offboard.md)).
- Do not treat local `z` / GPS as AGL. SIH has no lidar; hover samples may log `missing`.
- After Python edits: `make check` (`ruff check` + `ruff format --check` + pytest). Config: `[tool.ruff]` in `pyproject.toml`. **TDD:** failing test first, then code. Live `make accept` is not a unit test.
- New/changed functions get Google-style docstrings; public API also in [`docs/code-reference.md`](docs/code-reference.md).
- Host tools: `mise.toml` (Python 3.11, uv, Node 26, github-cli 2). Packages stay in uv/npm.
- New/changed `bot_files/`: follow [`.grok/rules/bot-files.md`](.grok/rules/bot-files.md) (`scripts/bot_files_delta.py`).
- YOLO classes: `dandelion=0`, `clover=1`, `thistle=2`, `mallow=3`. Never renumber 0/1/2. Never auto-download weed archives.
- Obsidian: follow the vault-root `Grok.md`. Problem/solution inbox is `1 - Rough Notes`.
- Prefer promoting agent corrections into **deterministic checks** (see [`docs/software-factory.md`](docs/software-factory.md)) over growing this file.
- Release factory auto-merge never covers pump/confirm/Offboard/PX4 safety paths ([`docs/release-factory.md`](docs/release-factory.md)).

## Cursor project layout

| Path | Role |
|---|---|
| [`GROK.md`](GROK.md) | Full Build rules, layout, commands, contracts |
| [`AGENTS.md`](AGENTS.md) | This file — short always-on gate |
| [`docs/software-factory.md`](docs/software-factory.md) | Poteto-pyramid factory (inner/outer loop) |
| [`docs/feature-map.md`](docs/feature-map.md) | Operator feature map for verification |
| [`docs/release-factory.md`](docs/release-factory.md) | Release trigger + auto-merge allow/deny |
| [`docs/formal-verification.md`](docs/formal-verification.md) / [`formal/`](formal/) | TLA+/Lean scaffolding |
| [`docs/bombadil.md`](docs/bombadil.md) | UI property fuzz scaffolding |
| [`.cursor/skills/`](.cursor/skills/) | On-demand workflows |
| [`.cursor/agents/`](.cursor/agents/) | Task subagents |
| [`.cursor/rules/`](.cursor/rules/) | Path-glob + factory inner-loop rules |
| [`agent_prompts/`](agent_prompts/) | **Grok Bot** paste profiles — Cursor agents adapt the same jobs to this repo |
| [`bot_files/`](bot_files/) | Normative Bot contracts once copied into this repo |
| [`.grok/rules/`](.grok/rules/) | Existing Grok rules (`bot-files`, `obsidian`) |

Read product/safety specs in [`agent_prompts/_shared/`](agent_prompts/_shared/) and human docs in [`docs/README.md`](docs/README.md).

## Skills (invoke when relevant)

**Build**

- `/python-tdd-check` — failing pytest first, then implement, then `make check`
- `/bot-files-ingest` — process `var/bot_files-pending` / delta output
- `/sitl-acceptance` — live `make accept` against SITL (not a unit-test substitute)
- `/px4-contract-edit` — Offboard / actuator / param doc changes without inventing params

**Factory**

- `/promote-correction` — correction → lint/test/API before new AGENTS prose
- `/runtime-verify` — feature-map verify + `make check`
- `/formal-verify` — TLA+/Lean scaffolding under `formal/`
- `/bombadil-ui-fuzz` — dashboard property fuzz (ask before install)
- `/release-factory` — release-triggered outer loop + merge policy

**Research / bring-up**

- `/refresh-bom` — live $500 BOM refresh
- `/faa-rules-snapshot` — recreational rules note (not legal advice)
- `/hardware-bringup` — wiring + first-flight cards
- `/weed-dataset-survey` — sources/labels; no auto-download

## Agents (delegate via Task)

**Build**

- `mission-backend` — FastAPI GCS, Mission FSM, FakeVehicle tests
- `vision` — injector / code paths for classes
- `sitl-harness` — compose, accept harness, loop contracts
- `bot-files` — ingest Bot contract deltas
- `dashboard` — Vite/React GCS UI (select ≠ confirm)

**Factory**

- `factory-gardener` — promote corrections; clean workarounds
- `verifier` — evidence against feature map
- `factory-orchestrator` — release batches; safety deny-list for auto-merge

**Research**

- `parts` — $500 BOM (writable `bom/`; no checkout)
- `faa` — US hobby rules watcher (writable `faa_current.md`; not legal advice)
- `hardware` — wiring / first-flight (do not arm)
- `weeds` — dataset sources / labeling research (no auto-download)
- `px4` — PX4/MAVLink research (sourced params only)

## Path-glob / factory rules (`.cursor/rules/`)

| Rule | When |
|---|---|
| `bot-files.mdc` | `bot_files/**`, delta script |
| `mission-safety.mdc` | `src/weed_spray/backend/**` |
| `vision-classes.mdc` | `src/weed_spray/vision/**`, `weeds/**` |
| `dashboard.mdc` | `dashboard/**` |
| `px4-contracts.mdc` | `bot_files/px4_*.md`, `px4/**`, vehicle/harness |
| `factory-inner-loop.mdc` | Correcting agents / reviewing agent PRs |

Do not start unless asked: YOLO training, companion Pi image, live accept against PX4, wiki ingest, Gazebo lidar profile, Bombadil/TLC/Lean host installs, release auto-merge outside the allowlist.
