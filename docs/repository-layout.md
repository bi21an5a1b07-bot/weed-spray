# Repository layout

```
drone_control/
  compose.yaml              # PX4 SIH + MediaMTX + ffmpeg only
  mise.toml                 # pin python 3.11, uv, node 26, github-cli 2
  pyproject.toml            # uv package + [tool.ruff] + pytest
  GROK.md                   # Grok Build instructions (read this)
  AGENTS.md                 # shared always-on gate (Cursor / Codex / …)
  CLAUDE.md / GEMINI.md     # thin Claude / Gemini entry points
  .agents/                  # SINGLE SOURCE OF TRUTH for skills/agents/rules
    skills/                 # Build + research + factory (incl. formal/bombadil/release)
    agents/                 # Build + research (weeds/px4/parts/faa/…) + factory roles
    rules/                  # shared path-glob rule bodies
  .cursor/ .claude/ .gemini/ .grok/ .codex/
                            # thin adapters (symlinks + generated rules)
  docs/agent-tooling.md     # multi-tool discovery map
  docs/factory.md           # developer guide to factory features
  docs/worktrunk.md         # Worktrunk bare-worktree workflow
  docs/software-factory.md  # Poteto-pyramid factory
  docs/feature-map.md       # operator feature map
  docs/release-factory.md   # release outer loop + merge policy
  docs/formal-verification.md
  docs/bombadil.md
  .config/wt.toml           # Worktrunk project hooks / aliases (committed)
  formal/                   # TLA+ / Lean scaffolding (not in make check yet)
  justfile                  # human-facing recipes (wraps Makefile + helpers)
  Makefile                  # sitl / backend / vision / dashboard / accept / lint / check
  README.md                 # project front door (what, run, safety)
  docs/                     # this documentation
  src/weed_spray/
    __init__.py
    backend/                # FastAPI GCS + MAVSDK
      config.py             # WEED_* settings
      models.py             # HTTP + run-log Pydantic models
      geo.py                # NED ↔ WGS84, lawnmower
      vehicle.py            # MAVSDK wrapper
      mission.py            # scan → confirm → visit FSM
      main.py               # FastAPI routes :8000
    vision/
      classes.py            # dandelion/clover/thistle/mallow
      main.py               # injector :8090
      train.py              # optional YOLO CLI
    harness/
      accept.py             # live loop.md grader
  dashboard/src/            # Vite + React :8080
  tests/
    fakes.py                # FakeVehicle
    conftest.py             # reset injector boxes
    unit/                   # no HTTP PX4
    integration/            # ASGI HTTP + FakeVehicle
  weeds/
    weeds.yaml              # nc=4 names
    inbox/                  # unlabeled + boxed backyard stills
    dataset/images/{train,val}  # promoted copies (gitignored jpgs)
  scripts/
    extract_clip_inbox.py   # 1 fps JPEG dump into inbox
    promote_inbox.py        # boxed inbox → dataset train/val (split by image)
    fetch_inat_inbox.py     # operator-approved CC0/CC-BY iNat fetch
    bot_files_delta.py      # sha256 snapshot vs var/bot_files-state.json
  sitl/
    mediamtx.yml            # RTSP path cam
    summaries/_template.md  # run-log contract
  media/                    # RTSP file (smoke.mp4 gitignored)
  bot_files/                # downloaded Grok Bot contracts
  .grok/rules/bot-files.md  # ingest routing when those files change
  agent_prompts/            # Bot profiles for the Windows Grok Bot app
  var/                      # last-run.md, yolo runs (gitignored)
```

Grok Bot cloud files are **not** this tree until copied into `bot_files/`. Function docs: [code-reference.md](code-reference.md). Commands: [cli.md](cli.md).
