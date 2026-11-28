# Formal verification scaffolding

Experimental layer of the Poteto pyramid ([Lauren Tan / AI Engineer CODE 2026](https://ai.engineer/code/2026/talks/lauren-tan)). Runtime verification (`docs/feature-map.md`, `/runtime-verify`) stays primary. These stubs exist so agents can grow TLA+ / Lean checks without inventing product behavior.

## Layout

| Path | Tool | Intent |
|---|---|---|
| `formal/tla/` | TLA+ / TLC | Mission FSM properties across orderings |
| `formal/lean/` | Lean 4 | Algorithm / numeric invariants (hover band, pulse timing) when worth a proof |

Skill: `/formal-verify`. Do not treat a green formal model as authorization to auto-confirm spray or invent PX4 params.

## First properties to model (TLA+)

See `formal/tla/Mission.tla` comments:

1. Unconfirmed detection ids never enter `pump_on`.
2. Inject does not set `confirmed`.
3. Kill / RC loss / Offboard loss / RTL / people-pets → `pump_off`.
4. Visit only after at least one confirm for that id.

## Lean (later)

Placeholder only (`formal/lean/README.md`). Candidates: hover band 0.24–0.32 m math, pulse duration bounds — not PX4 param invention.

## Run (when tools installed)

Not part of `make check` yet. Operator installs TLC / Lean locally or in CI when ready. Prefer documenting the command here over adding heavy CI deps without an ask.
