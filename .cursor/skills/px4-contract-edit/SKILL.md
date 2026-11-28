---
name: px4-contract-edit
description: >-
  Edit WeedSpray PX4/Offboard/actuator behavior or docs while citing bot_files
  contracts and never inventing parameters. Use when changing Vehicle/Mission
  flight paths, pump set_actuator, hover AGL, compose SITL pins, or
  px4_*.md / offboard docs.
---

# PX4 contract edits

## Read first

- [`bot_files/px4_offboard.md`](../../../bot_files/px4_offboard.md)
- [`bot_files/px4_actuators.md`](../../../bot_files/px4_actuators.md)
- [`bot_files/px4_parameters.md`](../../../bot_files/px4_parameters.md)
- Mission sequence in [`GROK.md`](../../../GROK.md) Hard rules

## Locked behavior

- Connect: `udpin://0.0.0.0:14540`
- Setpoint **before** `offboard.start()`. NED z is down (`hover` down = `-0.27`)
- Scan at **2.0 m AGL**. Per confirmed id: XY at scan height, then descend to **0.24–0.32 m** (commanded **0.27 m**), pulse, climb, next
- Pump: `set_actuator(1)`, ON=1, OFF=0, ~0.75 s pulse, `finally` off. Off on kill, RC loss, Offboard loss, RTL, people/pets hold, shutdown
- Human confirm required before visit/pulse. Inject is not confirm.

## Never invent

- Do not write `COM_RCL_EXCEPT` bit 2 or disable `NAV_RCL_ACT`
- Unknown enums / params stay unknown — document with a docs URL or leave as open question
- Do not treat `vehicle_local_position.z` or GPS as AGL. SIH has no `DISTANCE_SENSOR`
- Do not drop TFmini-S or PMW3901 to hit the $500 cap; report the dollar gap (`bot_files/parts_cap.md`)

## Workflow

1. Cite the `bot_files/` contract you are implementing or updating.
2. Prefer TDD in `tests/` with `FakeVehicle` for code paths (skill `python-tdd-check`).
3. Keep SITL vs hardware differences explicit (simulated distance vs real UART).
4. If only docs change under `bot_files/`, still follow skill `bot-files-ingest` when the snapshot needs a commit.

## Done when

- Behavior matches the cited contract
- No new unsourced PX4 params
- Python changes pass `make check`
