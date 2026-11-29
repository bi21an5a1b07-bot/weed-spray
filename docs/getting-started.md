# Getting started

## Requirements

- WSL2 Ubuntu with [mise](https://mise.jdx.dev/walkthrough.html) and Docker
- **Git ≥ 2.43** for [Worktrunk](worktrunk.md) (`wt`); Ubuntu 22.04 needs the git-core PPA (see that doc)
- Host `ffmpeg` (apt) for `make smoke-video`; compose already ships a static ffmpeg for RTSP
- Optional: NVIDIA GPU for later YOLO training (`uv sync --extra yolo`)

mise pins **Python 3.11**, **uv**, **Node 26**, **github-cli 2**, **just**, and **worktrunk** (`wt`) in `mise.toml`. It does **not** install FastAPI/MAVSDK (those are `uv sync`) or React (those are `npm install` in `dashboard/`). Docker is a host daemon, not a mise tool. Day-to-day host commands: `just` (see [cli.md](cli.md)). Worktrees: [worktrunk.md](worktrunk.md).

## Install

```bash
# Prefer a bare worktree container (see docs/worktrunk.md), then enter a worktree:
cd /path/to/weed-spray-worktree/master   # or: wt switch master
mise trust
mise install              # python 3.11, uv, node 26, just, worktrunk, …
just install              # uv sync --extra dev + dashboard npm
wt config shell install   # once per machine so `wt switch` can cd
```

Without mise, the same Python/Node work is `uv sync --extra dev` and `(cd dashboard && npm install)` if those tools are already on PATH. Install Worktrunk separately ([worktrunk.dev](https://worktrunk.dev/)) if you skip mise.

## SITL (software-in-the-loop)

```bash
just sitl                 # default: PX4 SIH + MediaMTX + ffmpeg file RTSP
just apps                 # prints the three host commands below
# just sitl-gz            # opt-in Gazebo gz_x500_lidar_down (issue #19; see sitl.md)
just vision               # injector :8090
just backend              # GCS API  :8000  (just backend-gz with sitl-gz)
just dashboard            # UI       :8080
```

Open http://127.0.0.1:8080

1. Connect
2. Set fence (meters from home)
3. Inject detections (`POST /detections/inject` or wait for harness)
4. Scan (dashboard-first in SITL)
5. Select a subset → Confirm
6. Visit confirmed
7. Kill (pump off)

## Tests

```bash
just test                 # unit + API integration (fake vehicle, no PX4)
just check                # ruff lint + format --check + pytest
just accept               # live 10-step loop.md grade (needs SITL + apps)
```

See [testing.md](testing.md). Commands: [cli.md](cli.md). Function map: [code-reference.md](code-reference.md).

## What not to expect from SIH

PX4 SIH has no downward lidar. Hover AGL is logged as `missing` and accept step 7 **fails** until `DISTANCE_SENSOR` exists. Do not treat GPS / local `z` as AGL.
