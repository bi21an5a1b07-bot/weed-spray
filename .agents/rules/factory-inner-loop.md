---
description: >-
  Software-factory inner loop (Lauren Tan / Poteto pyramid): when correcting
  agents, reviewing agent PRs, or adding AGENTS.md lines — prefer deterministic
  checks and API constraints first.
alwaysApply: false
---

# Factory inner loop

Read `docs/software-factory.md` and `docs/feature-map.md`.

When correcting an agent or reviewing agent-written code:

1. Prefer pytest / ruff / contract asserts or an API change over a new `AGENTS.md` bullet.
2. Clean up workaround copies agents would learn from.
3. Keep required Google-style docstrings; do not add hack-justification comments.
4. Verify with `/runtime-verify` or the `verifier` agent against feature-map IDs.
5. Do not automate outer-loop batches while the inner loop is red.
6. Never weaken spray-confirm, invent PX4 params, or treat SIH local `z` as AGL.
