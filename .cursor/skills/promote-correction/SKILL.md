---
name: promote-correction
description: >-
  Turn an agent correction into a deterministic WeedSpray check (pytest, ruff,
  contract) or API change before adding AGENTS.md/prose. Use whenever fixing a
  recurring agent mistake or review comment about agent-written code.
---

# Promote a correction (Poteto pyramid)

From Lauren Tan: whenever you correct an agent, make it a deterministic check — or eliminate the problem in the API — instead of another line in `AGENTS.md`.

## Order of preference

1. **Codebase / API** — make the wrong call hard or impossible (types, frozen maps, explicit phases).
2. **Static analysis** — failing pytest first (TDD), or ruff/CI assert with a clear message.
3. **Clean copies** — remove workarounds the next agent would copy.
4. **Prose last** — short rule/skill/`AGENTS.md` only for true judgment calls.

## WeedSpray constraints

- Keep Google-style docstrings (required). Do not “ban comments” wholesale.
- Do remove *hack justification* comments that teach copying a bad timer/pattern.
- Never weaken human spray confirm. Never invent PX4 params. Never treat local `z` as AGL.
- After Python edits: `make check`.

## Done when

- A check fails without the fix and passes with it (or the API no longer allows the mistake)
- Old copies are gone or listed as follow-ups
- Prose (if any) is minimal and points at the check
