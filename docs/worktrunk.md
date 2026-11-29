# Worktrunk (git worktrees)

This repo is meant to be developed as a **bare clone with linked worktrees**, managed with [Worktrunk](https://worktrunk.dev/) (`wt`). Parallel agents and humans each get a directory; branches stay equal (no special “main checkout” that everyone fights over).

Canonical project settings: [`.config/wt.toml`](../.config/wt.toml) (committed). Personal path template: `~/.config/worktrunk/config.toml` (not committed).

## Layout (already in use)

```
weed-spray-worktree/
  .bare/                 # bare git dir
  .git -> ./.bare        # marker at the container root
  master/                # worktree for master
  docs-factory-justfile/ # worktree for docs/factory-justfile (sanitized)
  …
```

Branch `docs/factory-justfile` becomes directory `docs-factory-justfile` via Worktrunk’s `sanitize` filter (`/` → `-`).

## Install

**Git ≥ 2.43** is required by Worktrunk (`wt` refuses older clients). Ubuntu 22.04’s distro git is too old — use the [git-core PPA](https://launchpad.net/~git-core/+archive/ubuntu/ppa) or another 2.43+ build before relying on `wt`:

```bash
sudo add-apt-repository ppa:git-core/ppa
sudo apt update && sudo apt install git
git --version   # expect 2.43+
```

Host pin is in `mise.toml` (`worktrunk`). After clone / new worktree:

```bash
mise trust && mise install   # installs wt among other tools
wt config shell install      # once per machine — required so `wt switch` can cd
```

Shell integration is per-user. Without it, `wt switch` still creates worktrees but will not change your shell directory.

## User config (bare path template)

Worktree **paths** are user-scoped. For this bare layout, add a project entry so new worktrees land next to `master/` instead of `….bare.<branch>`:

```bash
wt config show   # note Identifier: under PROJECT CONFIG
```

Then in `~/.config/worktrunk/config.toml` (create with `wt config create` if missing):

```toml
[projects."github.com/bi21an5a1b07-bot/weed-spray"]
worktree-path = "{{ repo_path }}/../{{ branch | sanitize }}"
```

Use the Identifier string `wt config show` prints if it differs. On first `wt switch` in a bare `.bare` clone, Worktrunk may offer this fix interactively.

Override for one command: `WORKTRUNK_WORKTREE_PATH='{{ repo_path }}/../{{ branch | sanitize }}' wt switch -c feat/demo`.

## Project hooks (`.config/wt.toml`)

| Hook | What runs |
|---|---|
| `pre-start` | `mise trust && mise install`, then `just install` |
| `pre-commit` / `pre-merge` | `just check` (ruff + format --check + pytest + agent-rules check) |

First run prompts you to **approve** project hook commands (saved under `~/.config/worktrunk/approvals.toml`). Use `wt switch --yes` in automation after you trust them.

Do **not** auto-start `just sitl` / host apps from hooks: SIH and Gazebo use host networking and only one stack should run at a time. Start those yourself inside the worktree you care about (`just sitl` then `just apps`).

## Day-to-day

```bash
wt list                          # status across worktrees
wt switch master                 # cd to existing (pull/status only — do not edit here)
wt switch -c feat/my-change      # create branch + worktree + pre-start hooks
wt switch pr:71                  # check out a GitHub PR’s branch
wt check                         # alias → just check
wt remove                        # remove current worktree/branch when done (after merge)
```

`just` mirrors a few of these: `just wt-list`, `just wt-new branch=…`, `just wt-merged branch=…` (see [cli.md](cli.md)).

Factory / verify flow is unchanged once you are inside a worktree — see [factory.md](factory.md).

## Never edit on master

Project rule (always on): [`.agents/rules/worktrees.md`](../.agents/rules/worktrees.md).

- The `master` worktree is **ff-pull / reference only** — no commits, no working-tree edits.
- All changes use a named branch + worktree: `feat/`, `fix/`, `docs/`, `chore/`, `faa/` (directory = `{{ branch | sanitize }}`).
- If an agent is on `master` and needs to edit: create `wt switch -c <branch>`, move the workspace there, then continue.

## After a PR merges

As soon as GitHub shows the PR merged into `master`:

```bash
just wt-merged branch=<merged-branch>
# e.g. just wt-merged branch=docs/factory-justfile
```

That fast-forward pulls the `master` worktree from `origin/master`, then runs `wt remove <branch>` so the feature worktree and branch are gone (commits already on master).

Do not leave merged feature worktrees on disk. Do not start the next change on `master` — open a new named worktree.

## Safety notes

- Same product rules in every worktree: human confirm before spray; no invented PX4 params; SIH local `z` is not AGL.
- Live `just accept` and Docker SITL are per-machine resources — coordinate so two worktrees do not fight over UDP `14540` / compose project names.
- Prefer feature branches + PRs; do not land agent experiments on `master` in place.
