# Release-triggered factory (outer loop)

Maps Tan’s release → Cursor project → fuzz → fix PR → auto-merge pattern onto WeedSpray with a hard **safety deny list**. Agent: `factory-orchestrator`. Skill: `/release-factory`.

## Trigger

Operator cuts a “release” for this hobby repo as one of:

- Git tag / GitHub Release on a build they trust for SITL, or
- Explicit “run release factory” request after green inner loop

Never silent on real hardware. Never treat SITL green as FAA authorization.

## Pipeline

1. **Inner loop green** — `make check` (and relevant feature-map verify).
2. **Spin batch** — Cursor project / cloud agents coordinated by `factory-orchestrator`.
3. **Exercise** — `/runtime-verify`, optional `/sitl-acceptance`, optional `/bombadil-ui-fuzz`.
4. **One fix PR per distinct bug** — domain agents; TDD for Python.
5. **Merge policy** — see below.

## Auto-merge policy

### Never auto-merge (human required)

Any PR that touches:

- Pump / `set_actuator` / confirm / reject / visit spray paths
- `src/weed_spray/backend/mission.py`, `vehicle.py` Offboard/failsafe behavior
- `bot_files/px4_*`, `bot_files/loop.md`, `bot_files/sitl_loop.md`, safety contracts
- Hardware arm / first-flight / wiring that enables live power
- Changes that weaken select≠confirm or invent PX4 params

### May auto-merge (when checks green + operator enabled the release factory)

- Dashboard-only presentation bugs that do **not** change confirm/select/kill semantics
- Docs typos outside safety/PX4 contracts
- Test-only strengthening that does not relax asserts
- BOM price refresh (`bom/`) and FAA note refreshes that keep “not legal advice”
- Formal stub / Bombadil harness docs with no product behavior change

Default: if unsure, **human merge**. Auto-merge is opt-in per release factory run, not a standing blank check.

## Evidence

Each fix PR should link feature-map IDs and verification output. Gardener promotes repeats into checks.
