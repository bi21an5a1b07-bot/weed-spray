---
description: PX4 Offboard and actuator contract edits
globs:
  - bot_files/px4_*.md
  - px4/**
  - src/weed_spray/backend/vehicle.py
  - src/weed_spray/harness/**
alwaysApply: false
---

# PX4 contracts

- Skill `/px4-contract-edit`. Prefer sourced values from current PX4 docs + `bot_files/`.
- Do not invent parameters. Do not write `COM_RCL_EXCEPT` bit 2 or disable `NAV_RCL_ACT` without a sourced contract value.
- Offboard: `udpin://0.0.0.0:14540`; setpoint before `start()`; NED z down.
- Pump is Actuator Set 1 — see `bot_files/px4_actuators.md`. Default off; off on every failsafe.
- SIH has no `DISTANCE_SENSOR`; hover AGL may be `missing`. Do not fake AGL from local `z`.
- Do not start Gazebo or live `make accept` unless asked. Unit tests use `FakeVehicle`.
