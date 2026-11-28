---
name: weed-dataset-survey
description: >-
  Survey public weed image sources and labeling rules for WeedSpray classes
  (dandelion/clover/thistle/mallow). Never auto-download archives; never
  renumber YOLO 0/1/2. Prefer the weeds agent for long research.
---

# Weed dataset survey

## Steps

1. Confirm classes: `dandelion=0`, `clover=1`, `thistle=2`, `mallow=3`. Grass is background.
2. Search/update public sources in `weeds/sources.md` / `bot_files/weeds_sources.md` — licenses required.
3. Estimate usable lawn/close-up images per class; note flower-only vs leaf gaps.
4. Refresh labeling notes (`weeds/notes.md`); do not add classes beyond the map.
5. If operator attached images: classify as class / `not_target` / `unsure` — not a spray decision.

## Never

Auto-download bulk archives. Renumber 0/1/2. Treat labeling help as confirm.
