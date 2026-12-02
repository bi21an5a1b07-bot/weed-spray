# CLI, Makefile, justfile, and package scripts

Host tools (Python 3.11, uv, Node 26, github-cli 2, just, worktrunk) are pinned in `mise.toml`. After clone: `mise trust && mise install && mise run install`. Use `mise exec -- gh` to file unexpected SITL accept failures.

Prefer **`just <recipe>`** for day-to-day host work (`just` lists recipes). The [justfile](../justfile) wraps Makefile targets and adds a few human helpers (`apps`, `verify`, `train`, `bot-files`, `wt-*`). Compose project names and SIH/Gazebo teardown order stay defined in the Makefile.

Git worktrees: [Worktrunk](https://worktrunk.dev/) (`wt`) — project config [`.config/wt.toml`](../.config/wt.toml), guide [worktrunk.md](worktrunk.md).

Python entry points are declared in `pyproject.toml` `[project.scripts]`. After `uv sync` they are available as `uv run <name>`.

## Python CLIs

| Command | Module | What it does |
|---|---|---|
| `uv run weed-spray` | `weed_spray.backend.main:run` | FastAPI GCS on `WEED_HTTP_HOST`:`WEED_HTTP_PORT` (default `127.0.0.1:8000`) |
| `uv run weed-spray-vision` | `weed_spray.vision.main:run` | Injector on `127.0.0.1:8090` |
| `uv run weed-spray-accept [--out PATH]` | `weed_spray.harness.accept:main` | Live 10-step `loop.md` grade; writes `var/last-run.md` |
| `uv run weed-spray-train` | `weed_spray.vision.train:main` | Ultralytics train; exit 2 if dataset empty |
| `uv run weed-spray-train --list-sources` | same | Print `bot_files/weeds_sources.md`; never downloads |
| `uv run pytest -q` | pytest | Unit + integration; `FakeVehicle`; no PX4 |
| `uv run ruff check src tests` | ruff | Lint (`[tool.ruff]` in `pyproject.toml`) |
| `uv run ruff format src tests` | ruff | Format in place |
| `make check` | ruff + pytest | Lint, format `--check`, then pytest |
| `uv run python scripts/bot_files_delta.py` | helper | Exit 1 if `bot_files/` added/changed/removed |
| `uv run python scripts/extract_clip_inbox.py` | helper | 1 fps JPEGs from `media/backyard_weeds.MOV` → `weeds/inbox/backyard_weeds/` |
| `uv run python scripts/promote_inbox.py` | helper | Copy boxed inbox stills into `weeds/dataset/` (split by image) |
| `mise run bot-files` | same | Periodic ingest detector |

User crontab (`*/15`) runs `scripts/bot_files_cron.sh` on this WSL box — hash only, no LLM. Snapshot: `var/bot_files-state.json`. Pending delta: `var/bot_files-pending`. Log: `var/bot_files-cron.log`. Cron only runs while WSL is up.

Train flags: `--device` (default `0`), `--epochs` (50), `--imgsz` (640), `--model` (`yolov8n.pt`). Requires `uv sync --extra yolo`.

## justfile

Run from the repo root. `just` (no args) lists recipes with one-line descriptions.

| Recipe | Action |
|---|---|
| `just install` | `mise run install` (uv + dashboard npm) |
| `just wt-list` / `wt-config` / `wt-shell-install` | Worktrunk list / config show / shell hook |
| `just wt-new branch=…` / `wt-switch branch=…` / `wt-remove` | Create, switch, remove worktrees via `wt` |
| `just wt-merged branch=…` | After PR merge: ff-pull `master` worktree + `wt remove` feature branch |
| `just sitl` / `sitl-gz` / `down` | Same as the matching `make` targets |
| `just apps` | Print the three host commands to run after SITL |
| `just backend` / `backend-gz` / `vision` / `dashboard` | Host apps |
| `just check` / `just verify` | CI-style gate (`make check`); `verify` is an alias |
| `just lint` / `fmt` / `test` / `accept` | Same as Makefile |
| `just inbox-frames` / `promote-inbox` | Dataset helpers |
| `just train-sources` / `train` | List sources / YOLO train |
| `just agent-rules` / `agent-rules-check` | Sync / stale-check generated rules |
| `just bot-files` / `bot-files-commit` | `bot_files/` delta detect / snapshot |
| `just dashboard-build` | `npm run build` in `dashboard/` |
| `just smoke-video` | Ensure `media/smoke.mp4` |

## Makefile

Run from the repo root. `.PHONY` targets (also reachable via `just`):

| Target | Action |
|---|---|
| `make sitl` | Build `media/smoke.mp4` if missing (`smoke-video`), then `sitl-gz-down`, then `docker compose -p weed-spray-sih -f compose.yaml up -d` (SIH default) |
| `make sitl-gz` | `sitl-down`, then `docker compose -p weed-spray-gz -f compose.gazebo.yaml up -d` (`gz_x500_lidar_down`) |
| `make sitl-down` | `docker compose -p weed-spray-sih -f compose.yaml down` (SIH only) |
| `make sitl-gz-down` | `docker compose -p weed-spray-gz -f compose.gazebo.yaml down` (Gazebo only) |
| `make down` | Tear down SIH **and** Gazebo (`sitl-down` + `sitl-gz-down`) |
| `make smoke-video` | `ffmpeg` `testsrc` → `media/smoke.mp4` (8 s, 1280×720, 15 fps) |
| `make inbox-frames` | 1 fps unlabeled stills from the backyard clip into `weeds/inbox/` |
| `make promote-inbox` | Copy boxed backyard stills into `weeds/dataset/{train,val}` |
| `make backend` | `uv run weed-spray` (SIH defaults) |
| `make backend-gz` | `uv run weed-spray` with `offboard_agl`, `WEED_LIDAR_EXPECTED=true`, 90 s takeoff wait (`make sitl-gz` only; #19 / #27) |
| `make vision` | `uv run weed-spray-vision` |
| `make dashboard` | `cd dashboard && npm install && npm run dev` |
| `make accept` | `uv run weed-spray-accept --out var/last-run.md` |
| `make test` | `uv run pytest -q` |
| `make lint` | `uv run ruff check src tests` |
| `make fmt` | `uv run ruff format src tests` |
| `make check` | ruff check + format `--check` + pytest |
| `make agent-rules` | Sync `.agents/rules` → vendor adapters |

`make sitl` builds smoke if missing, then tears Gazebo (`sitl-gz-down`), then starts PX4 SIH + MediaMTX + the ffmpeg publisher (`-p weed-spray-sih`). `make sitl-gz` tears SIH (`sitl-down`), then starts opt-in Gazebo + MediaMTX (`sitl/mediamtx-gazebo.yml`: `udp+rtp` + H264 PT 96 `rtpSDP`; `-p weed-spray-gz`; no `cam-bridge`, no smoke.mp4). Compose `name:` / `-p` isolate the stacks so one profile’s `down` cannot tear the other. Both are host-network — do not run together. Backend, vision, and dashboard stay on the host. See [sitl.md](sitl.md). Project AirSim is a spike ([sitl-airsim.md](sitl-airsim.md), issue #66); there is no `make sitl-airsim`.

## Dashboard npm scripts

From `dashboard/`:

| Script | Action |
|---|---|
| `npm run dev` | Vite on `127.0.0.1:8080` (`strictPort`) |
| `npm run build` | `tsc -b && vite build` |
| `npm run preview` | Serve the production bundle on `:8080` |

Vite proxies `/api` → `http://127.0.0.1:8000` (prefix stripped) and `/ws` → `ws://127.0.0.1:8000`.
