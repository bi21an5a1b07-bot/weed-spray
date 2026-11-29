---
name: formal-verify
description: >-
  Author or extend WeedSpray TLA+/Lean scaffolding under formal/. Use for
  mission ordering invariants (confirm vs pump, failsafe pump-off). Not a
  substitute for pytest; never invents PX4 params or removes human confirm.
---

# Formal verify

## Read

- `docs/formal-verification.md`
- `formal/README.md`
- `formal/tla/Mission.tla`

## Steps

1. State the property in prose tied to `GROK.md` / `bot_files/`.
2. Encode or extend the TLA+ invariant (prefer `InvNoUnconfirmedSpray`, `InvFailsafePumpOff`).
3. Expand `Next` only with behaviors the contracts allow — no auto-confirm, no invented params.
4. If TLC/Lean is installed, run it and attach the output; if not, leave a clear “tools not installed” note.
5. Still keep a failing pytest when the bug is in Python product code.

## Done when

Property is documented, model/proof stub updated, and runtime/unit gates still apply for merges.
