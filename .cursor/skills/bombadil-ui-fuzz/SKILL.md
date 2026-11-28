---
name: bombadil-ui-fuzz
description: >-
  Property-based UI fuzz scaffolding for the WeedSpray dashboard using Bombadil
  properties (select≠confirm, kill reachable, no auto-spray). Ask before
  installing Bombadil; never fuzz real hardware.
---

# Bombadil UI fuzz

## Read

- `docs/bombadil.md`
- `docs/feature-map.md`
- `docs/dashboard.md`

## Steps

1. Confirm properties `P1`–`P5` in `docs/bombadil.md` still match product rules.
2. Ensure dashboard (+ backend as needed) on localhost only.
3. Install/run Bombadil **only with operator approval** (new host tool).
4. Map failures to feature-map IDs; open fix PRs via `dashboard` / `mission-backend`.
5. Recurring failure → `/promote-correction`.

## Never

- Arm hardware or MAVLink to a real radio
- Treat a fuzz pass as spray confirmation
- Auto-merge safety/confirm/pump PRs
