---
description: >-
  All code changes happen on named Worktrunk worktrees — never edit on master.
  After a PR merges, update the master worktree and delete the feature worktree.
alwaysApply: true
---

# Worktrees only (never edit on master)

Read [`docs/worktrunk.md`](../../docs/worktrunk.md) and [`.config/wt.toml`](../../.config/wt.toml).

## Hard rules

1. **Never change code on `master`.** The `master` worktree is for fast-forward pulls and read-only reference only — no commits, no uncommitted edits, no “quick fixes.”
2. **All code changes** (including docs, justfile, mise, agent rules) happen on a **feature worktree** created with Worktrunk (`wt`), not with ad-hoc `git checkout` inside the master directory.
3. If the current workspace is `master` (or the branch is `master`/`main`) and the task needs edits: **stop**, create/switch to a properly named worktree, move the agent root there, then continue.

## Proper names

| Kind | Branch prefix | Example branch | Worktree dir (`sanitize`) |
|---|---|---|---|
| Feature | `feat/` | `feat/offboard-agl-19` | `feat-offboard-agl-19` |
| Bugfix | `fix/` | `fix/gz-hover-band-33` | `fix-gz-hover-band-33` |
| Docs | `docs/` | `docs/factory-justfile` | `docs-factory-justfile` |
| Chore / tooling | `chore/` | `chore/mise-pins` | `chore-mise-pins` |
| FAA / research notes | `faa/` | `faa/rules-snapshot` | `faa-rules-snapshot` |

- One concern per branch; include an issue number when one exists.
- Paths are siblings of `master/` under the bare container (`{{ repo_path }}/../{{ branch | sanitize }}`).
- Create with: `wt switch --create <branch>` or `just wt-new branch=<branch>`.

## After a PR merges to master

As soon as the PR is merged (GitHub shows merged):

1. **Update the master worktree** (ff-only):
   ```bash
   just wt-merged branch=<merged-branch>
   ```
   Equivalent:
   ```bash
   git -C "$(…/master)" fetch origin
   git -C "$(…/master)" pull --ff-only origin master
   wt remove <merged-branch> -y
   ```
2. **Delete the feature worktree and branch** — their commits are on `master`; do not leave the worktree around.
3. **Move the agent** to the `master` worktree only if the next task is pull/status; for new work, create a **new** named worktree instead of editing on master.

Do not squash-merge locally onto the master worktree with dirty feature trees still attached. Prefer GitHub merge + `just wt-merged`.

## Do not

- Commit on `master`
- Reuse a merged branch worktree for unrelated follow-ups — open a new named branch/worktree
- Leave merged feature worktrees on disk “for later”
- Start SITL from multiple worktrees at once without coordinating (host network)
