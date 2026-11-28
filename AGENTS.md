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

## Cursor project layout

| Path | Role |
|---|---|
| [`GROK.md`](GROK.md) | Full Build rules, layout, commands, contracts |
| [`AGENTS.md`](AGENTS.md) | This file — short always-on gate |
| [`.cursor/skills/`](.cursor/skills/) | On-demand workflows (TDD gate, bot_files ingest, SITL accept, PX4 contracts) |
| [`.cursor/agents/`](.cursor/agents/) | Task subagents for Build workstreams |
| [`agent_prompts/`](agent_prompts/) | **Grok Bot** paste profiles (research roster). Not Cursor agents — do not merge or duplicate them here |
| [`bot_files/`](bot_files/) | Normative Bot contracts once copied into this repo |
| [`.grok/rules/`](.grok/rules/) | Existing Grok rules (`bot-files`, `obsidian`) — still authoritative for those topics |

Read product/safety specs in [`agent_prompts/_shared/`](agent_prompts/_shared/) and human docs in [`docs/README.md`](docs/README.md). Cite the matching `bot_files/` contract when changing flight, pump, class map, or accept behavior.

## Skills (invoke when relevant)

- `/python-tdd-check` — failing pytest first, then implement, then `make check`
- `/bot-files-ingest` — process `var/bot_files-pending` / delta output
- `/sitl-acceptance` — live `make accept` against SITL (not a unit-test substitute)
- `/px4-contract-edit` — Offboard / actuator / param doc changes without inventing params

## Agents (delegate via Task)

- `mission-backend` — FastAPI GCS, Mission FSM, FakeVehicle tests
- `vision` — injector, class map, weeds dataset (no auto-download)
- `sitl-harness` — compose, accept harness, loop contracts
- `bot-files` — ingest and implement Bot contract deltas

Do not start unless asked: YOLO training, companion Pi image, live accept against PX4, wiki ingest, Gazebo lidar profile.
