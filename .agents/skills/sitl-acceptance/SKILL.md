---
name: sitl-acceptance
description: >-
  Run or grade WeedSpray live SITL acceptance (make accept / weed-spray-accept)
  against bot_files/sitl_loop.md. Use when checking the 10-step loop, last-run
  tables, SIH vs Gazebo hover bars, or acceptance docs — not as a substitute
  for unit tests.
---

# SITL acceptance (live)

Normative contract: [`bot_files/sitl_loop.md`](../../../bot_files/sitl_loop.md). Operator runbook: [`docs/acceptance.md`](../../../docs/acceptance.md). Grader: `weed_spray.harness.accept`.

## Two different gates

| Gate | Command | PX4? |
|---|---|---|
| Unit / lint | `make check` | No — `FakeVehicle` only |
| Live accept | `make accept` | Yes — needs SITL + apps |

Do not treat a green accept table as a unit test. Do not skip TDD because accept will come later.

## Bars

| Path | How | Accept bar |
|---|---|---|
| **SIH (default)** | `make sitl` (`compose.yaml`) | Step 7 hover often `missing` / fail — honest SIH (no lidar) |
| **Gazebo (opt-in)** | `make sitl-gz` + `make backend-gz` | Step 7 can pass with real downward lidar sample in 0.24–0.32 m |

Do not start Gazebo unless asked. Do not invent PX4 params to force SIH AGL.

## Processes before accept

All on the operator host (not a Grok Bot VM):

1. `make sitl` — UDP **14540**, RTSP `8554/cam`
2. `uv run weed-spray-vision` — **8090**
3. `uv run weed-spray` — **8000**
4. Dashboard optional for harness; required for Chrome UI checks in `docs/acceptance.md`

Then:

```bash
make accept
# uv run weed-spray-accept --out var/last-run.md
```

## Grade honestly

- Copy real numbers only into summaries / `var/last-run.md`
- Extra pump pulses are defects
- Pump-off on failsafe/kill is a required step
- Unconfirmed ids must never spray
- Hover: SIH may mark missing; do not fake AGL from local `z`

## Never

- Arm or talk MAVLink to real hardware from this skill
- Open UDP toward anything except localhost SITL
- Auto-confirm sprays in the harness path beyond the documented human/harness-as-human confirm step
