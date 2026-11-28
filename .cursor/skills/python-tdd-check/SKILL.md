---
name: python-tdd-check
description: >-
  Run WeedSpray Python TDD: write a failing pytest first (FakeVehicle, no live
  PX4), implement the minimum fix, then make check (ruff + format --check +
  pytest). Use after any Python edit under src/ or tests/, or when adding
  docstrings/public API that need docs/code-reference.md updates.
---

# Python TDD + make check

## When to use

Any change under `src/weed_spray/` or `tests/`. Also when a public API, CLI, or setting changes (update `docs/code-reference.md`).

## Rules

- **Failing test first.** Write or extend a pytest that fails for the right reason. Run it and see red. Live `make accept` is not that test.
- Use `FakeVehicle` / existing fakes — **no live PX4**, no Docker SIH in unit tests.
- Implement the minimum code to pass. Refactor only after green.
- Every new or changed function/method/class gets a **Google-style docstring** (purpose, args, return, non-obvious constraints). Match `src/weed_spray/backend/`.
- Do not disable Ruff rules to hide bugs; fix the code or add a targeted `# noqa: CODE` with a reason.

## Commands

```bash
# After the red test exists:
uv run pytest -q path/to/test_file.py -k test_name

# Full gate (required before done):
make check
# same as: uv run ruff check src tests
#          uv run ruff format --check src tests
#          uv run pytest -q
```

To auto-format before the check gate:

```bash
uv run ruff check --fix src tests
uv run ruff format src tests
make check
```

Host tools come from `mise.toml`. Prefer `mise run check` or `mise exec -- …` when the shell is not mise-activated.

## Done when

- The new/changed behavior has a pytest that would fail without the fix
- `make check` is green
- Public surface updates are reflected in `docs/code-reference.md` when applicable
