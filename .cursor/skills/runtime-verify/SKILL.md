---
name: runtime-verify
description: >-
  Verify WeedSpray work against docs/feature-map.md: make check / FakeVehicle
  tests first, then optional live accept or dashboard evidence. Use before
  claiming a feature done or before an outer-loop factory batch.
---

# Runtime verify

## Steps

1. Open [`docs/feature-map.md`](../../../docs/feature-map.md). List feature IDs this change claims.
2. **Unit / static (default):**
   ```bash
   make check
   ```
   Python tests must use `FakeVehicle` — no live PX4 required for this step.
3. **Invariants:** select ≠ confirm; unconfirmed never spray; pump off on failsafes; SIH hover may be `missing`.
4. **Live (only if asked and processes are up):** follow `/sitl-acceptance` / `docs/acceptance.md`; save `var/last-run.md`.
5. **UI evidence (when dashboard claim):** exercise the feature ID; note screenshot/recording path if available.

## Do not

- Use live accept as the only test
- Auto-confirm sprays
- Fake AGL from local `z` on SIH

## Output

Feature IDs, commands, results, evidence paths, gaps.
