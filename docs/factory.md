# Using the software factory (developer guide)

Practical guide for humans (and the agents they drive) who ship WeedSpray changes with the factory tooling. Theory and policy live in [software-factory.md](software-factory.md) and [release-factory.md](release-factory.md). This page is the **how**.

Do feature work in a **named Worktrunk worktree**, never on `master` — [worktrunk.md](worktrunk.md) / rule `worktrees` (`wt switch -c …`). After the PR merges, run `just wt-merged branch=…` to update master and delete the feature worktree. Product and safety still win: human confirm before every spray; inject is not confirm; do not invent PX4 params; SIH local `z` is not AGL. See [`GROK.md`](../GROK.md) and [`AGENTS.md`](../AGENTS.md).

## What you get

| Capability | You use it to… |
|---|---|
| **Inner loop** | Catch agent/human mistakes with pytest, ruff, contracts — not more prose |
| **Feature map** | Name what you built (`F1`–`F14`) and what proves it |
| **Verifier / `/runtime-verify`** | Claim “done” with evidence, not vibes |
| **`/promote-correction`** | Turn a repeated mistake into a check the next run cannot miss |
| **Formal / Bombadil** | Optional stronger verification for mission order and UI properties |
| **Release factory** | After a trusted tag/request: batch verify → fix PRs → allowlisted merge |

Nothing here replaces `make check` or FakeVehicle tests. Live `make accept` is grading, not a unit-test substitute.

## Day-to-day loop

1. **Pick feature IDs** from [feature-map.md](feature-map.md) before you start (e.g. `F6` select ≠ `F7` confirm).
2. **TDD for Python** — failing pytest with `FakeVehicle` first, then the fix. Skill: `/python-tdd-check`.
3. **Run the gate:**
   ```bash
   just check   # or: make check — ruff + format --check + pytest
   ```
4. **Verify the claim** — ask the agent for `/runtime-verify` or the `verifier` agent. Attach:
   - `make check` output (required for Python)
   - Feature IDs exercised
   - UI screenshot/recording when the dashboard is in scope
   - `var/last-run.md` only when you actually ran live accept
5. **Ship** — human merge for anything on the [safety deny list](release-factory.md#never-auto-merge-human-required).

Do not open a release-factory batch while the inner loop is red.

## Correcting agents (inner loop first)

When an agent (or a review) finds the same class of bug again:

| Preference order | Action | Skill / agent |
|---|---|---|
| 1 | Make the wrong call hard (types, frozen maps, explicit phases) | domain agent (`mission-backend`, `vision`, …) |
| 2 | Add a deterministic check (failing pytest / ruff / contract assert) | `/promote-correction`, `factory-gardener` |
| 3 | Delete workaround copies so the next agent does not copy them | `factory-gardener` |
| 4 | Short prose in rules/skills/`AGENTS.md` only for judgment calls | after the check exists |

Rule of thumb: if you are about to add another bullet to `AGENTS.md`, stop and promote a check instead ([software-factory.md](software-factory.md)).

Keep Google-style docstrings. Do not leave hack-justification comments that teach the next agent to copy a bad pattern.

## Verification menu

Use the lightest layer that proves the claim.

| Need | Command / skill | Evidence |
|---|---|---|
| Default (Python / contracts) | `make check`, `/runtime-verify` | pytest + feature IDs |
| Dashboard select≠confirm / kill | `/bombadil-ui-fuzz` (ask before install) | property IDs `P1`–`P5` — [bombadil.md](bombadil.md) |
| Mission ordering / failsafe pump-off | `/formal-verify` | TLA+/Lean under `formal/` — [formal-verification.md](formal-verification.md) |
| Live 10-step SITL grade | `/sitl-acceptance` / `make accept` | `var/last-run.md` — [acceptance.md](acceptance.md) |

Invariants to re-check on every mission/UI claim: unconfirmed ids never pulse the pump; select ≠ confirm; pump off on kill / RC loss / Offboard loss / RTL / people-pets hold; no invented PX4 params; SIH hover may honestly be `missing`.

## Invoking factory agents and skills

In Cursor (or the matching adapter), invoke by name. Canonical definitions live under [`.agents/`](../.agents/); see [agent-tooling.md](agent-tooling.md).

### Skills (slash)

| Skill | When |
|---|---|
| `/python-tdd-check` | Any Python change under `src/` or `tests/` |
| `/runtime-verify` | Before claiming a feature done |
| `/promote-correction` | After correcting a recurring agent mistake |
| `/formal-verify` | Extending `formal/` stubs |
| `/bombadil-ui-fuzz` | Dashboard property fuzz (operator approve install) |
| `/release-factory` | Explicit release batch after green inner loop |
| `/sitl-acceptance` | Live accept against SITL when you asked for it |

### Agents (Task / subagent)

| Agent | Role |
|---|---|
| `factory-gardener` | Correction → lint/test/API; clean workarounds |
| `verifier` | Feature-map evidence pack |
| `factory-orchestrator` | Release batches + merge allow/deny |
| Domain workers | `mission-backend`, `vision`, `dashboard`, `sitl-harness`, … |

Example prompts you can paste:

- “Run `/runtime-verify` for `F6`/`F7` — select must not confirm.”
- “Use `factory-gardener`: we keep inventing AGL from local `z`; promote a check.”
- “After tag `vX.Y.Z`, run `/release-factory` with human merge for safety paths.”

## Release factory (outer loop)

Only when you cut a trusted SITL-oriented tag/release **or** explicitly ask to run the release factory.

Pipeline (operator-driven):

1. Inner loop green (`make check` + relevant feature-map verify).
2. `factory-orchestrator` / `/release-factory` plans verify (runtime, optional accept / Bombadil / formal).
3. One fix PR per distinct bug; Python via TDD.
4. Merge policy — **allowlist only**, opt-in per run:

   - **Never auto-merge:** pump / confirm / reject / visit spray, Offboard/failsafe, `bot_files/px4_*` and loop contracts, hardware arm/wiring that enables live power, anything that weakens select≠confirm or invents PX4 params.
   - **May auto-merge (if you enabled it):** dashboard presentation-only, docs typos outside safety contracts, test strengthening, BOM/FAA note refreshes, formal/Bombadil docs with no product behavior change.

Full policy: [release-factory.md](release-factory.md). Default when unsure: human merge. Never silent on real hardware; SITL green is not FAA authorization.

## Map of related docs

| Doc | Read when |
|---|---|
| [software-factory.md](software-factory.md) | Poteto pyramid layers and design intent |
| [feature-map.md](feature-map.md) | Naming features and proof for verify |
| [release-factory.md](release-factory.md) | Triggers, pipeline, auto-merge allow/deny |
| [formal-verification.md](formal-verification.md) | TLA+/Lean scaffolding |
| [bombadil.md](bombadil.md) | UI property fuzz scaffolding |
| [testing.md](testing.md) / [acceptance.md](acceptance.md) | pytest vs live accept |
| [agent-tooling.md](agent-tooling.md) | Where skills/agents/rules live across tools |

## Checklist before you call it done

- [ ] Feature IDs listed; invariants still hold
- [ ] `make check` green for Python scope
- [ ] `/runtime-verify` (or `verifier`) evidence attached
- [ ] Recurring mistakes promoted to checks, not only prose
- [ ] Safety-path diffs waiting on human review — not auto-merge
- [ ] No live accept treated as the only test; no real-hardware factory runs
