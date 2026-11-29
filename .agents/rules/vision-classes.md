---
description: YOLO class map and vision injector constraints
globs:
  - src/weed_spray/vision/**
  - weeds/**
  - tests/**/test_*vision*
  - tests/**/test_*class*
alwaysApply: false
---

# Vision / weeds

- Frozen classes: `dandelion=0`, `clover=1`, `thistle=2`, `mallow=3` (mallow includes ground ivy). Never renumber 0/1/2.
- Turf / crabgrass / plantain / `other_weed` stays unlabeled background — do not invent extra spray classes.
- Never auto-download public weed archives (CC-BY-NC, ShareAlike, custom NC). List sources only unless the operator explicitly approves a fetch.
- Injector merges boxes for the UI; it does not confirm or spray.
- Cite `bot_files/weeds_class-map.md`, `weeds_notes.md`, `weeds_sources.md`. TDD + `make check` for Python changes.
