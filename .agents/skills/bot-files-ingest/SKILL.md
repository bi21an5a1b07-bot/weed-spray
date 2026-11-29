---
name: bot-files-ingest
description: >-
  Ingest Grok Bot contract deltas under bot_files/: detect added/changed/removed
  files with scripts/bot_files_delta.py, implement per .grok/rules/bot-files.md
  routing, commit the snapshot, then make check. Use when var/bot_files-pending
  exists, bot_files/ changed, or the operator asks to process a Bot delta.
---

# bot_files ingest

Normative rule file: [`.grok/rules/bot-files.md`](../../../.grok/rules/bot-files.md). Follow it; this skill is the Cursor entry point.

## Detect

```bash
uv run python scripts/bot_files_delta.py
```

- Exit `0` — nothing to do, or first-run baseline was recorded
- Exit `1` — process `added` / `changed` / `removed`

A crontab may set `var/bot_files-pending`. Do not run the cron as a Grok `/loop`.

## Implement by filename

| File | Action |
|---|---|
| `loop.md` / `sitl_loop.md` | Ports, compose images, `accept.py` steps, dashboard routes |
| `sitl_template.md` | `GET /run-log` + `sitl/summaries/_template.md` |
| `px4_actuators.md` | Pump `set_actuator` index/on/off/pulse; no Parachute |
| `px4_offboard.md` | Connect `udpin://0.0.0.0:14540`, scan-then-descend; **do not invent PX4 params** |
| `px4_parameters.md` | Document only; unknown enums stay unknown |
| `weeds_class-map.md` | `dandelion=0 clover=1 thistle=2 mallow=3`; update `classes.py` + `weeds.yaml` + tests |
| `weeds_notes.md` | Labeling rules; do not add classes beyond the map |
| `weeds_sources.md` | `weed-spray-train --list-sources`; **never auto-download** |
| `faa_current.md` | `GET /preflight` reminders only; not legal advice |
| `parts_cap.md` / `parts_current.csv` | Report $ gap; **do not drop TFmini or PMW3901** |
| `hardware_wiring.md` / `hardware_first-flight.md` | `docs/hardware.md`; do not arm hardware |

Unknown new names: read, classify (flight / vision / safety / research), implement or document — do not ignore.

## Still never

- Auto-confirm spray. Inject is not confirm.
- Treat SIH local `z` as AGL.
- Auto-download weed archives.
- Write `COM_RCL_EXCEPT` bit 2 or disable `NAV_RCL_ACT` unless the offboard contract now states a sourced value.

## Finish

```bash
uv run python scripts/bot_files_delta.py --commit
make check
```

TDD still applies for code changes: failing pytest first, then implementation.
