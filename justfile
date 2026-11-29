# Host shortcuts for weed-spray. Run `just` to list recipes.
# Compose details stay in the Makefile; this file is the human-facing entry.
# Host tools: `mise trust && mise install` (pins just, worktrunk/wt, python, uv, node, gh).
# Worktrees: docs/worktrunk.md and .config/wt.toml (https://worktrunk.dev/).

set shell := ["bash", "-eu", "-o", "pipefail", "-c"]

# List recipes (default)
default:
    @just --list

# Sync uv extras + dashboard npm (run after mise install)
install:
    mise run install

# --- Worktrunk (git worktrees) -----------------------------------------------

# List worktrees with Worktrunk status
wt-list:
    wt list

# Show Worktrunk config paths and project identifier
wt-config:
    wt config show

# Create a new branch + worktree (shell integration cds; else cd into the printed path)
# Example: just wt-new branch=feat/my-change
wt-new branch:
    wt switch --create {{branch}}

# Switch to an existing branch worktree
# Example: just wt-switch branch=master
wt-switch branch:
    wt switch {{branch}}

# Remove the current worktree/branch (after merge); confirm with Worktrunk prompts
wt-remove:
    wt remove

# After PR merges: ff-pull master worktree, then remove the feature worktree/branch
# Example: just wt-merged branch=docs/factory-justfile
wt-merged branch:
    #!/usr/bin/env bash
    set -euo pipefail
    master_path="$(git worktree list --porcelain | awk '/^worktree /{p=$2} /^branch refs\/heads\/master$/{print p; exit}')"
    if [[ -z "${master_path}" ]]; then
      echo "error: master worktree not found" >&2
      exit 1
    fi
    git -C "${master_path}" fetch origin
    git -C "${master_path}" pull --ff-only origin master
    wt remove "{{branch}}" -y --foreground

# One-time per machine: shell hook so `wt switch` can change directories
wt-shell-install:
    wt config shell install

# --- SITL / Docker -----------------------------------------------------------

# PX4 SIH + MediaMTX + file RTSP (tears down Gazebo first)
sitl:
    make sitl

# Opt-in Gazebo lidar profile (tears down SIH first; issue #19)
sitl-gz:
    make sitl-gz

# Tear down SIH compose only
sitl-down:
    make sitl-down

# Tear down Gazebo compose only
sitl-gz-down:
    make sitl-gz-down

# Tear down SIH and Gazebo
down:
    make down

# Ensure media/smoke.mp4 exists (ffmpeg testsrc)
smoke-video:
    make smoke-video

# --- Host apps (run each in its own terminal after `just sitl`) --------------

# Print the usual three host commands after SITL is up
apps:
    @echo "SITL up? Then in separate terminals:"
    @echo "  just vision      # injector :8090"
    @echo "  just backend     # GCS API  :8000  (use just backend-gz with sitl-gz)"
    @echo "  just dashboard   # UI       :8080"
    @echo "Open http://127.0.0.1:8080 — Connect → fence → inject → scan → confirm → visit."
    @echo "Teardown: just down"

# FastAPI GCS on :8000 (SIH defaults)
backend:
    make backend

# GCS with offboard AGL + lidar expected (Gazebo only)
backend-gz:
    make backend-gz

# Vision injector on :8090
vision:
    make vision

# Vite dashboard on :8080
dashboard:
    make dashboard

# Production dashboard build (tsc + vite)
dashboard-build:
    npm --prefix dashboard run build

# --- Quality / factory gate --------------------------------------------------

# Ruff check + format --check + pytest + agent-rules check (CI-style)
check:
    make check

# Alias for factory /runtime-verify static gate
verify: check

# Ruff lint
lint:
    make lint

# Ruff format (write)
fmt:
    make fmt

# Pytest only (FakeVehicle; no live PX4)
test:
    make test

# Live 10-step accept → var/last-run.md (needs sitl + apps)
accept:
    make accept

# --- Dataset / training ------------------------------------------------------

# 1 fps unlabeled stills from backyard clip → weeds/inbox/
inbox-frames:
    make inbox-frames

# Copy boxed inbox stills into weeds/dataset/
promote-inbox:
    make promote-inbox

# Print weed image sources (never downloads)
train-sources:
    uv run weed-spray-train --list-sources

# YOLO train (needs uv sync --extra yolo + non-empty dataset)
train:
    uv run weed-spray-train

# --- Agent / bot contracts ---------------------------------------------------

# Regenerate .cursor/.claude rules from .agents/rules
agent-rules:
    make agent-rules

# Fail if generated agent rules are stale
agent-rules-check:
    uv run python scripts/sync_agent_rules.py --check

# Show bot_files/ delta vs last snapshot (exit 1 if pending)
bot-files:
    uv run python scripts/bot_files_delta.py

# Snapshot bot_files/ after you implemented a pending delta
bot-files-commit:
    uv run python scripts/bot_files_delta.py --commit
