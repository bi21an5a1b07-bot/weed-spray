# Feature map (operator view)

Shared vocabulary for humans and agents — Lauren Tan’s “feature map” idea applied to WeedSpray. Use this when requesting work or verifying behavior (`/runtime-verify`, `verifier` agent). Normative safety: inject is not confirm; unconfirmed ids never pulse the pump.

Ports and processes: [architecture.md](architecture.md). Live grade: [acceptance.md](acceptance.md).

## How to reach the app

| Surface | URL / bind | Start |
|---|---|---|
| Dashboard | `http://127.0.0.1:8080` | `make dashboard` / npm Vite |
| Backend API | `:8000` | `uv run weed-spray` |
| Vision injector | `:8090` | `uv run weed-spray-vision` |
| SITL MAVLink | UDP `14540` | `make sitl` |
| Camera HLS | `/hls/cam/index.m3u8` via Vite → MediaMTX | with `make sitl` |

Nothing leaves localhost/LAN. No cloud in the inner loop.

## Features (user journey)

| ID | Feature | How the operator reaches it | What proves it works |
|---|---|---|---|
| `F1` | Preflight banner | Open dashboard; backend up | Banner loads; text is not legal advice; does not claim FAA auth |
| `F2` | Connect MAVSDK | **Connect** → `POST /api/connect` | State shows MAV up (SITL or FakeVehicle tests) |
| `F3` | Set geofence | Fence N/S/E/W meters → `POST /api/fence` | Fence accepted; home inside |
| `F4` | Scan lawn | **Scan** (dashboard-first or RC-first) | Phase scanning → awaiting confirm; scan height ~2.0 m AGL intent |
| `F5` | See detections | Table + optional overlay from `GET /api/vision/boxes` | Rows appear; injector/YOLO classes only (`dandelion/clover/thistle/mallow`) |
| `F6` | Select detection | Click table row or video box | Row selected; **not** confirmed |
| `F7` | Confirm / reject | **Confirm selected** / **Reject selected** | Confirm events recorded; reject clears spray eligibility |
| `F8` | Visit confirmed | **Visit confirmed** | Only confirmed ids visited; XY at scan height then descend; pulse ~0.75 s; pump off after |
| `F9` | Hover AGL | During visit | Lidar sample in 0.24–0.32 m **or** honest `missing` on SIH (do not fake from local `z`) |
| `F10` | RTL | **RTL** | Return/land path; pump off |
| `F11` | People/pets hold | **People/pets — hold** | Hold; pump off |
| `F12` | Kill | **Kill (pump off)** | Pump commanded off; failsafe logged |
| `F13` | Inject (dev/harness) | Vision/backend inject API | Boxes merge; **does not** confirm or spray |
| `F14` | Live accept grade | `make accept` with processes up | `var/last-run.md` pass/fail per `bot_files/sitl_loop.md` |

## Invariants (always check)

- Unconfirmed ids never call `set_actuator` / pump pulse.
- Select (`F6`) ≠ confirm (`F7`).
- Pump default off; off on kill, RC loss, Offboard loss, RTL, people/pets hold.
- No invented PX4 params; no SIH local-`z`-as-AGL.

## Evidence to attach when verifying

- Unit/integration: `make check` output (required for Python).
- UI: screenshot or short recording of the feature ID exercised.
- Live: `var/last-run.md` table when accept was run.
- State: note mission phase transitions that match [architecture.md](architecture.md) sequence.
