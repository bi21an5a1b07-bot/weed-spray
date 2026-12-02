# GROK.md — weed-spray

Instructions for Grok Build in `/home/behmann/src/grok/drone_control`. This is a **personal hobby** backyard PX4 spot-spray GCS, not Axon work.

Product spec: [`agent_prompts/_shared/PROJECT.md`](agent_prompts/_shared/PROJECT.md). Safety: [`agent_prompts/_shared/SAFETY.md`](agent_prompts/_shared/SAFETY.md). How the code works: [`docs/README.md`](docs/README.md). Do not duplicate those files here; follow them.

## What this repo is

Laptop ground station for a US-hobby backyard quad. PX4 over MAVLink. Scan the lawn, human confirms weeds, then hover ~0.27 m AGL (S500/gz x500 gear ~0.22 m + ~2 in) and pulse a 12 V vinegar/salt pump. **SITL first** (Docker SIH on this WSL box). Hardware later.

Python 3.11 + TypeScript dashboard, tools via [mise](https://mise.jdx.dev/walkthrough.html). **No ROS. No cloud in the inner loop.** Localhost/LAN only.

## Hard rules

**Never**

- Auto-confirm a spray. Inject is not confirm. Unconfirmed ids never pulse the pump.
- Arm, Offboard, or pulse a pump on **real** hardware from this agent unless the operator is on the RC and asked for that step.
- Invent PX4 parameters. Do not write `COM_RCL_EXCEPT` bit 2 or disable `NAV_RCL_ACT`. Unknown enums stay unknown ([`bot_files/px4_offboard.md`](bot_files/px4_offboard.md)).
- Treat GPS / `vehicle_local_position.z` as AGL. SIH has no `DISTANCE_SENSOR`; hover samples log `missing` and accept step 7 **fails**.
- Renumber YOLO classes 0/1/2. Map: `dandelion=0`, `clover=1`, `thistle=2`, `mallow=3` (mallow includes ground ivy). Turf/crabgrass/plantain/`other_weed` is unlabeled background.
- Auto-download public weed archives (licenses: CC-BY-NC, ShareAlike, custom NC).
- Drop TFmini-S or PMW3901 to hit the $500 cap. Report the dollar gap (`bot_files/parts_cap.md`, ~$815).
- Treat `GET /preflight` or SITL as FAA/Part 137 authorization. Not legal advice.
- Catch-and-pass around pump-off without logging.
- Add production behavior without a **failing test written first** (no implement-then-backfill). Live `make accept` is not that test.
- Ship a new or changed function, method, or class without a **function-level docstring** (purpose, args, return, non-obvious constraints). Comments are not a substitute.

**Always**

- **Test-driven development** on every code change: (1) write a pytest that fails for the right reason, (2) write the minimum code to pass, (3) refactor, (4) `make check`. Python tests use `FakeVehicle` — **no live PX4**. Do not skip this because the change is “just a hover number” or because SITL UAT will come later.
- **Function-level documentation** on every new or changed code unit. Python: Google-style docstrings (module, class, public and non-trivial private functions) matching `src/weed_spray/backend/`. Update [`docs/code-reference.md`](docs/code-reference.md) when a public API, CLI, or setting changes. Do not leave “what this does” only in the commit message.
- Pump: `set_actuator(1)`, ON=1, OFF=0, 0.75 s app pulse, `finally` off. Off on kill, RC loss, Offboard loss, RTL, people/pets hold, shutdown.
- Scan at **2.0 m AGL**. Per confirmed id: XY at scan height, **then** descend to **0.24-0.32 m** (commanded **0.27 m**, gear + ~2 in), pulse, climb, next.
- Offboard: bind `udpin://0.0.0.0:14540`. Setpoint **before** `offboard.start()`. NED z is down (`hover` down = `-0.27`).
- RC in the pilot's hands whenever motors can spin (hardware). SITL may be dashboard-first.
- Cite `bot_files/` when changing flight, pump, class map, or accept behavior.
- Install host language tools with **mise** (`mise.toml`). Do not brew/nvm/apt a second Python or Node for this repo.
- Obsidian: read the vault-root `Grok.md` first and follow it (Odysseas Zettelkasten). Problem/solution captures go in `1 - Rough Notes` (inbox). Do not skip to `6 - Wiki` unless extracting a reusable claim. Do not mention internal tooling in vault notes. Do not recreate `wiki/concepts/` trees.

## Grok Bot vs this workspace

Grok **Build** writes this git repo. Grok **Bot** VMs have a separate `/workspace`. Bot contracts only affect this tree after the operator copies them into [`bot_files/`](bot_files/). Do not assume Bot files are already here.

A **user crontab** (not Grok) hashes `bot_files/` every 15 minutes: `scripts/bot_files_cron.sh`. Unchanged ticks only append `var/bot_files-cron.log`. A delta writes `var/bot_files-pending` for a later Grok session. Do not run this check as a Grok `/loop`.

```bash
uv run python scripts/bot_files_delta.py          # exit 1 if added/changed/removed
uv run python scripts/bot_files_delta.py --commit # after you implemented the delta
crontab -l                                        # should list bot_files_cron.sh
```

How to ingest a pending delta: [`.grok/rules/bot-files.md`](.grok/rules/bot-files.md). First run with no `var/bot_files-state.json` records a baseline. After ingest: `make check`.

## Layout

| Path | Role |
|---|---|
| `src/weed_spray/backend/` | FastAPI GCS `:8000`, MAVSDK `Vehicle`, `Mission` FSM |
| `src/weed_spray/vision/` | Injector `:8090` + optional `weed-spray-train` |
| `src/weed_spray/harness/accept.py` | Live `loop.md` grader |
| `dashboard/src/` | Vite React UI `:8080` (`/api` and `/ws` proxied) |
| `tests/` | pytest + `FakeVehicle` — **no live PX4** |
| `compose.yaml` | PX4 SIH + MediaMTX + ffmpeg only |
| `bot_files/` | Normative Bot contracts |
| `.agents/` | Shared skills/agents/rules (Cursor/Claude/Codex/Gemini/Grok adapters) — [`docs/agent-tooling.md`](docs/agent-tooling.md) |
| `mise.toml` | Pin Python 3.11, uv, Node 26, github-cli 2 |
| `docs/` | Human docs; [`docs/code-reference.md`](docs/code-reference.md) for functions |

## Dev tools (mise)

[`mise.toml`](mise.toml) is the pin file. Walkthrough: https://mise.jdx.dev/walkthrough.html

```bash
mise trust && mise install    # python@3.11, uv@latest, node@26, github-cli@2
mise run install              # uv sync --extra dev + dashboard npm
```

| Layer | Tool | Do |
|---|---|---|
| Host runtimes | Python 3.11, uv, Node 26, github-cli 2 | `mise install` only |
| Python packages | FastAPI, MAVSDK, pytest, Ruff | `uv sync --extra dev` (`pyproject.toml`) |
| Dashboard packages | React, Vite | `npm --prefix dashboard install` |
| YOLO (optional) | ultralytics | `uv sync --extra yolo` — not mise; dataset is empty |
| Sim / video | Docker, host ffmpeg | apt/Docker — **not** mise |

Do not add FastAPI, Ruff, or npm packages to `[tools]` in `mise.toml`. Do not install a second Node via nvm for this project. Prefer `mise exec -- …` or `mise run <task>` when the shell is not mise-activated.

## Commands

```bash
mise trust && mise install && mise run install
make sitl                 # PX4 SIH + RTSP file loop (Docker)
make sitl-gz              # opt-in Gazebo gz_x500_lidar_down (#19 closed; WSL)
make sitl-gz-down         # tear down Gazebo compose only
make down                 # tear down SIH and Gazebo compose
uv run weed-spray-vision  # :8090
uv run weed-spray         # :8000
(cd dashboard && npm run dev)  # :8080

make check                # ruff check + ruff format --check + pytest
mise run check            # same, under mise env
make lint / make fmt
make accept               # live loop.md grade (needs SITL + apps)
mise run accept           # same
```

Python gate after every Python edit. **TDD order is mandatory:** failing pytest first (run it; see red), then implementation (see green), then:

```bash
uv run ruff check --fix src tests
uv run ruff format src tests
uv run pytest -q
```

Ruff config is `[tool.ruff]` in `pyproject.toml`. Do not disable a rule to hide a bug; fix the code or add a targeted `# noqa: CODE` with a reason.

## Contracts (normative)

| File | Do not violate |
|---|---|
| `bot_files/loop.md` / `sitl_loop.md` | Ports and 10 accept steps |
| `bot_files/px4_actuators.md` | Actuator Set 1 = pump |
| `bot_files/px4_offboard.md` | Sequence; params not to invent |
| `bot_files/sitl_template.md` | `GET /run-log` JSON |
| `bot_files/weeds_class-map.md` | `nc=4`; never renumber 0/1/2 |

Default SIH compose images stay exactly: `px4io/px4-sitl` (`PX4_SIM_MODEL=sihsim_quadx`), `bluenviron/mediamtx`, `mwader/static-ffmpeg:7.1` (binary is `/ffmpeg`). `network_mode: host`. One vehicle.
Opt-in Gazebo profile (`compose.gazebo.yaml` / `make sitl-gz`): `px4io/px4-sitl-gazebo` + `gz_x500_lidar_down` (repo lidar+cam overlay) + MediaMTX `udp+rtp://127.0.0.1:5600` with H264 PT 96 `rtpSDP` → `8554/cam`. Distinct compose project `weed-spray-gz`. Do not start Gazebo on the shared bot VM. Offboard lidar AGL hold shipped via [#19](https://github.com/bi21an5a1b07-bot/weed-spray/issues/19) (`make backend-gz`); do not invent PX4 params.

## SITL vs hardware

- RTSP is a **file** loop (`rtsp://127.0.0.1:8554/cam`), not Gazebo RTP, not `/dev/video` (WSL has no USB camera).
- Injected boxes are the v1 detect pass. Live YOLO on RTSP is later, after labeled `weeds/dataset/`.
- Companion on hardware: Pi 4 USB CDC to Kakute H7 Mini, **VBUS cut**, not UDP 14540 on the Kakute. Maiden: pump lead **open**.

## Do not start unless asked

YOLO training, companion Pi image, live `weed-spray-accept` against PX4, wiki ingest, Gazebo lidar profile, Unreal / Project AirSim (spike only: [`docs/sitl-airsim.md`](docs/sitl-airsim.md), issue #66).

## Docs to open first

1. [`docs/README.md`](docs/README.md)
2. [`docs/architecture.md`](docs/architecture.md) / [`docs/safety.md`](docs/safety.md)
3. The `bot_files/` contract for the subsystem you are touching
