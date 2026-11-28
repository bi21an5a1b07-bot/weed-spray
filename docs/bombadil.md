# Bombadil UI property fuzz (scaffolding)

Lauren Tan’s talk cites [Bombadil](https://github.com/antithesisha/bombadil) for property-based UI exploration. WeedSpray scaffolding: properties + skill `/bombadil-ui-fuzz`. **Not** wired into default CI yet.

## Target

Dashboard on `:8080` ([dashboard.md](dashboard.md), feature map [feature-map.md](feature-map.md)).

## Properties to hold

| ID | Property |
|---|---|
| `P1` | Selecting a detection (click row/box) never alone marks it confirmed |
| `P2` | Confirm control is required before visit can spray |
| `P3` | Kill control is always reachable from mission phases that show it |
| `P4` | Preflight banner does not claim FAA / Part 137 authorization |
| `P5` | No UI path auto-pulses the pump without a prior confirm for that id |

## Operate

1. Dashboard + backend up (SITL optional for pure UI state).
2. Follow `/bombadil-ui-fuzz` — install Bombadil only with operator approval (new host tooling).
3. Record failing property IDs; open fix PRs via `dashboard` / `mission-backend`.
4. Promote recurring failures with `/promote-correction`.

## Safety

Fuzz must not arm real hardware or open MAVLink to a real radio. Prefer FakeVehicle / SITL localhost.
