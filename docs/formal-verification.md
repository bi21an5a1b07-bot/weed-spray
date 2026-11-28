# Formal verification

Scaffolding for TLA+ and Lean under [`formal/`](../formal/). Part of the software-factory verification layer ([software-factory.md](software-factory.md)). Skill: `/formal-verify`.

## When to use

- Mission ordering bugs that one happy-path recording misses (confirm vs inject vs pump).
- Failsafe pump-off across interleaved events.
- Optional numeric proofs (Lean) for hover band / pulse bounds.

## When not to use

- Ordinary Python bugs → pytest + `FakeVehicle` first (`/python-tdd-check`).
- Live SITL accept → `/sitl-acceptance`.
- Inventing PX4 params or removing human confirm — forbidden.

## Status

| Piece | State |
|---|---|
| `formal/tla/Mission.tla` | Stub invariants; expand Next before TLC |
| `formal/lean/` | Placeholder README only |
| `make check` | Does **not** run TLC/Lean yet |

## Evidence

Attach TLC counterexample or Lean error/output when claiming a formal result. Pair with feature-map IDs from [feature-map.md](feature-map.md).
