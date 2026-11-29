---
description: Mission FSM spray confirm and pump safety
globs:
  - src/weed_spray/backend/**
  - tests/**/test_*mission*
  - tests/**/test_*backend*
alwaysApply: false
---

# Mission / backend safety

- **Inject is not confirm.** Unconfirmed detection ids never pulse the pump.
- Pump: `set_actuator(1)`, ON=1, OFF=0, ~0.75 s pulse, always off in `finally` and on kill / RC loss / Offboard loss / RTL / people-pets hold.
- Scan at 2.0 m AGL; spray hover commanded 0.27 m (band 0.24–0.32 m). NED z is down.
- Connect `udpin://0.0.0.0:14540`. Setpoint before `offboard.start()`.
- Do not invent PX4 params (`COM_RCL_EXCEPT` bit 2, disable `NAV_RCL_ACT`, etc.).
- Do not treat GPS / `vehicle_local_position.z` as AGL. SIH has no lidar.
- TDD with `FakeVehicle` — no live PX4. Google-style docstrings; public API → `docs/code-reference.md`.
- Cite `bot_files/px4_offboard.md` and `bot_files/px4_actuators.md` when changing flight or pump behavior.
