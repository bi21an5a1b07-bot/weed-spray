---
description: bot_files contract ingest and routing
globs:
  - bot_files/**
  - scripts/bot_files_delta.py
  - var/bot_files-*
alwaysApply: false
---

# bot_files

Normative routing: `.grok/rules/bot-files.md`. Skill: `/bot-files-ingest`. Agent: `bot-files`.

When these files change:

1. Run `uv run python scripts/bot_files_delta.py` and implement only added/changed/removed.
2. Do not invent PX4 params. Unknown enums stay unknown.
3. Class map stays `dandelion=0 clover=1 thistle=2 mallow=3` — never renumber 0/1/2.
4. Never auto-download weed archives; never auto-confirm spray; never treat SIH local `z` as AGL.
5. After code changes: TDD then `make check`. Finish with `bot_files_delta.py --commit`.
