---
name: release-factory
description: >-
  Run WeedSpray’s release-triggered outer loop: verify/fuzz, open fix PRs,
  apply auto-merge allowlist. Never auto-merge pump/confirm/Offboard/PX4
  safety paths. Use after a release tag or explicit operator request.
---

# Release factory

## Read

- `docs/release-factory.md`
- `docs/software-factory.md`
- Agent `factory-orchestrator`

## Steps

1. Confirm inner loop green (`make check` for Python scope).
2. Plan verify suite: `/runtime-verify`, optional `/sitl-acceptance`, optional `/bombadil-ui-fuzz`, optional `/formal-verify`.
3. For each bug: one PR, domain agent, TDD when Python.
4. Classify merge:
   - **Deny list** (human): pump, confirm/reject/visit spray, Offboard/failsafe, `bot_files/px4_*` / loop contracts, live hardware enablement
   - **Allow list** (opt-in auto-merge): see `docs/release-factory.md`
5. If unsure → human merge.

## Never

- Silent real-hardware runs
- Auto-confirm spray
- Automating a red inner loop
