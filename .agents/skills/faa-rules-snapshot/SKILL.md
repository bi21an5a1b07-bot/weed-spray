---
name: faa-rules-snapshot
description: >-
  Refresh WeedSpray US hobby recreational / spraying notes with primary-source
  URLs (bot_files/faa_current.md). Not legal advice. Use for “is this legal,”
  Part 107, or vinegar vs herbicide questions.
---

# FAA rules snapshot

## When to use

Operator asks legality, Part 107, Roundup/herbicide, TRUST/registration, or a periodic rules check. Prefer the `faa` agent for the full watch.

## Steps

1. Re-open FAA recreational UAS pages; note the date.
2. Check registration threshold vs expected AUW from `bom/current.csv` if present.
3. Pesticide/aircraft: household vinegar on own lawn → document what you found. Commercial herbicide → stop and escalate (different project).
4. Update `bot_files/faa_current.md`. Keep “not legal advice.”
5. List software controls that must remain: RC in hand, human confirm, geofence, pump off on failsafe.

## Validate

Every requirement has a primary URL. No forum-only claims. Do not file FAADroneZone accounts.
