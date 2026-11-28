---
name: refresh-bom
description: >-
  Refresh the WeedSpray $500 BOM (bom/current.csv + bom/cap.md) with live
  vendor prices. Use for price checks, cheaper alternatives, or cap gap
  reports. Never checkout; never drop rangefinder or optical flow.
---

# Refresh BOM

## When to use

Operator asks for a BOM, price check, cheaper alternative, or whether the $500 cap still holds. Prefer the `parts` agent for long research.

## Steps

1. Read `bom/current.csv` if present; keep the same categories.
2. Re-open each product URL. Record unit price, stock, and ship-to-US.
3. Replace missing SKUs with the next-cheapest PX4-compatible part. Note substitutions.
4. Recompute line totals and tax/shipping estimate.
5. Keep rangefinder + optical flow + ELRS + PX4 FC + 12V pump even if over cap.
6. Write `bom/current.csv` and `bom/cap.md` (total, gap, cut-last, must-not-cut).
7. Summarize: total, gap vs $500, top 3 cost drivers, UART/voltage conflicts.

## Validate

Every row has a URL. Cap file matches the CSV sum. No checkout. No DJI stack.
