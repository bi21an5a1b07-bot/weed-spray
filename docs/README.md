# weed-spray documentation

Laptop ground station for a backyard PX4 quad that finds dandelion, clover, thistle, and mallow and, after a human confirm, hovers 6–12 inches AGL and pulses a 12 V household vinegar/salt pump.

Start at the repo [`README.md`](../README.md). Normative product rules live in `agent_prompts/_shared/` and Grok Bot contracts in `bot_files/`. Grok Build session rules: [`GROK.md`](../GROK.md). This folder explains how the **code** implements those rules.

| Doc | Contents |
|---|---|
| [Getting started](getting-started.md) | mise, install, SITL, dashboard, tests |
| [Architecture](architecture.md) | Processes, ports, mission sequence |
| [HTTP API](api.md) | Backend `:8000` and vision `:8090` |
| [SITL](sitl.md) | Docker SIH (default) + opt-in Gazebo `sitl-gz`, RTSP, accept |
| [AirSim spike](sitl-airsim.md) | Issue #66: inventory vs Project AirSim; keep SIH/Gazebo |
| [Acceptance testing](acceptance.md) | Live SITL 10-step make-accept; SIH vs gz bars |
| [Acceptance testing (AWS)](acceptance-aws.md) | Remote EC2 operator host SITL UAT ($10/mo cap) |
| [Vision](vision.md) | Frozen classes, injector, training |
| [Hardware](hardware.md) | Kakute / Pi / pump mapping |
| [Safety](safety.md) | Confirm, RC, failsafes, FAA notes |
| [Testing](testing.md) | Ruff, pytest, live `weed-spray-accept` |
| [Code reference](code-reference.md) | Every module and function |
| [CLI, justfile, and Makefile](cli.md) | `just` recipes, `uv run` entries, `make` targets |
| [Dashboard](dashboard.md) | Vite UI on `:8080` |
| [Repository layout](repository-layout.md) | Tree of the git repo |
| [Agent tooling](agent-tooling.md) | Shared `.agents/` layout for Cursor / Grok / Gemini / Codex / Claude |
| [Environment](environment.md) | `WEED_*` settings |
| [Worktrunk](worktrunk.md) | Bare clone worktrees via `wt` (`.config/wt.toml`) |
| [Factory (developer guide)](factory.md) | How to use inner/outer loop, skills, and verify |
| [Software factory](software-factory.md) | Poteto-pyramid Cursor factory |
| [Feature map](feature-map.md) | Operator features for agent verification |
| [Release factory](release-factory.md) | Release trigger + auto-merge allow/deny |
| [Formal verification](formal-verification.md) | TLA+/Lean scaffolding (`formal/`) |
| [Bombadil UI fuzz](bombadil.md) | Dashboard property-fuzz scaffolding |

Repo root: `/home/behmann/src/grok/drone_control`.
