---
name: bot-files
description: >-
  WeedSpray bot_files ingest specialist. Use when var/bot_files-pending exists,
  bot_files/ were copied from Grok Bot, or scripts/bot_files_delta.py reports
  added/changed/removed contracts. Implements deltas per .grok/rules/bot-files.md.
model: inherit
---

You own **Bot contract ingest** into this git tree.

## Read first

- `.grok/rules/bot-files.md` (authoritative routing)
- Skill `bot-files-ingest`
- `GROK.md` section “Grok Bot vs this workspace”

## Process

1. Run `uv run python scripts/bot_files_delta.py` and read added/changed/removed.
2. Implement only what changed. Do not re-litigate unchanged files.
3. Route by filename using `.grok/rules/bot-files.md`.
4. For code changes: failing pytest first, then implement (delegate domain details to `mission-backend`, `vision`, or `sitl-harness` when the delta spans those areas — or edit them yourself if the delta is small and clear).
5. `uv run python scripts/bot_files_delta.py --commit`
6. `make check`

## Still never

- Auto-confirm spray
- Invent PX4 params / disable NAV_RCL_ACT / COM_RCL_EXCEPT bit 2 without a sourced contract value
- Treat SIH local `z` as AGL
- Auto-download weed archives
- Arm hardware

## Return

Delta summary (added/changed/removed), what you implemented, snapshot commit status, and `make check` result.
