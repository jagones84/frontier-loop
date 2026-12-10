---
name: agent-repo-workflow
description: Use when working inside any git repository as an agent - before the first edit, when deciding what to commit or git add, when git status shows hundreds of unexpected changes, when placing agent notes, docs, scripts, or state, or when the repo is a third-party/upstream checkout you do not own.
---

# Agent Repo Workflow

**Core principle:** a repository is shared history; your working state is not. Keep them apart, verify with git instead of guessing, and never let personal files enter history.

## The loop

docs-first -> plan -> backup -> edit -> run -> verify -> document -> git hygiene

## Where files belong

| Path | What it is | Commit? |
| --- | --- | --- |
| `.agent/` (`HANDOFF.md`, `README-<domain>.md`, `trash/`) | agent state, domain manuals, scratch scripts | No - git-ignored |
| local adaptations (`docker-compose.yml`, `.gitignore` tweaks) | minimal, deliberate edits that make the repo run here | Yes |
| `.env`, keys, tokens | credentials | Never |
| `src/`, `tests/`, `config/` | the product | Yes |

Personal state lives only on disk, on the machine you work on. "Committing it locally" is not a thing: git never sees it.

## A repository you do not own

Cloning a third-party or upstream repository is a **read** operation: you are a guest, and the clone is
not yours to write into. It lives in the directory your machine sets aside for repositories —
`$REPOS_DIR`, default `~/Repositories` — under a shared `third-parties/` subfolder, **never** nested
inside a working checkout, never in a scratch or temp directory, and never as a second copy of one
already there.

```bash
d="${REPOS_DIR:-$HOME/Repositories}/third-parties"
git -C "$d" clone --depth 1 <url> <name>     # shallow when you only need to read it
git -C "$d/<name>" rev-parse HEAD            # record the commit you read
```

Then keep it read-only: do not push, rewrite its history, or delete its branches; keep any local edit
on **your own branch**, small and revertable, and commit no personal state (`.agent/`, keys, `.env`)
into it. Update it with `git fetch` then `git merge --ff-only` — never a force push, never on a dirty
tree. A repository captured as a **source** for the research archive is a different thing: that is
`fetch_sources.sh repo …`, pinned and read-only, and the research skill owns its rule. One home per
clone — the archive may *reference* a checkout; it never keeps a second copy.

## Verify, do not guess

```bash
git check-ignore -v <path>   # which rule ignores this file (empty = tracked)
git ls-files <path>          # is it tracked upstream? empty = no
git status --short           # what a commit would actually contain
```

Run these before `git add`, before assuming a file is ignored, and whenever a tree looks wrong.

## Personal state stays out of version control

`.agent/` is excluded twice: the upstream `.gitignore` (`.*` swallows every dotfile) and the local `.git/info/exclude` (machine-only, never pushed). Do not `git add -f` it, do not move it into a tracked path to "save" it, do not remove the exclusion to make it visible.

## Working-tree noise

A Windows -> Linux network mount can flip line endings, turning thousands of files "modified" that you never touched: round-trip them through the mount and the diff is pure CRLF.

```bash
git diff --ignore-cr-at-eol --numstat   # the real edits, without the EOL noise
```

Before pulling upstream changes: commit the real edits on a branch — the only safe way in a **shared**
checkout (one tree, one writer; a `git stash` is safe only in a single-writer checkout) — then
`git merge --ff-only`. Never update a dirty tree by force.

## Commit granularity

One logical change per commit, and the commit must be revertable alone. The subject names the why
and the scope; the body names the verification (command, output, gate). Never mix formatting,
renaming or generated-file churn with behaviour: a reviewer must be able to see the change and undo
it without touching an unrelated one. One loop iteration is one commit; a repair is its own.

## Commit message

A good message is judged against a checklist, not felt. Two elements are **essential** — the **what**
(the specific change) and the **why** (the reason behind it) — which is the criterion the field's own
studies converged on (`arXiv:2404.14824` §I; Li & Ahmed, *Commit message matters*, ICSE 2023), and
they sit in the conventional shape:

- **Subject** — one **imperative** line (the sentence *"If applied, this commit will …"*): "add",
  "fix", "remove", never "added"/"adds". Aim ≤ 50 characters, 72 is the hard limit; capitalize;
  no trailing period. It names the effect and the scope.
- **Blank line** — mandatory. Without it `log`, `shortlog` and `rebase` run the subject into the body.
- **Body** — wrapped at 72 columns, it carries the **why** and the **verification** (the command, its
  output, the gate), never a restatement of the diff.
- **Trailer** — machine-readable `key: value` lines at the end, after a blank line. Add a
  Conventional-Commits prefix (`feat(scope): …`, `fix: …`) only when the target already uses it.

**Cite the provenance.** When a change implements something a **source** told you to do — a paper, a
transcript, a spec, a ticket, an issue — the message says where it came from, machine-readably, and
the reader can resolve the reference. `git` reads trailers, not prose:
`git log --format='%(trailers:key=Source,valueonly)'`.

```text
feat(harness): rate coverage from the survey matrix (I54)

Implements ETCSLV coverage from the survey §4.2; before/after in the closure.

Source: S-2026-11-26-001 §4.2 p. 9
Refs: #482
```

Add the trailer with `git commit -m … --trailer "Source: S-… §loc"`, or
`git interpret-trailers --in-place --trailer … "$1"` from a `commit-msg` hook so it cannot be forgotten.

**Beside the code.** A comment carries the citation the commit cannot: where a reader would ask *"why
this way?"*, put **one** line naming the source and its locator directly above the block it explains —
`# Source: S-2026-11-26-001 §4.2, p. 9` (or the docstring's Notes). One line, at the non-obvious
decision, never a citation the reader cannot open, never a paraphrase that can drift from the source.
The commit is the index; the comment is the local pinpoint.

## Parallel agents — a worktree each, merge back after

A branch protects history; a **worktree** protects the working tree. Two agents editing one checkout
clobber each other's files, index and test run, so each parallel agent gets its **own worktree and its
own branch** cut from the integration branch, and that branch is updated only **after every
commit-agent has finished** — merging into a tree another agent is still writing is a race. (This is
the `using-git-worktrees` + `finishing-a-development-branch` pair from superpowers.)

- **Detect first.** `git rev-parse --git-dir` vs `--git-common-dir`: equal means a normal checkout;
  different means you are already in a linked worktree — do not nest another. A non-empty
  `git rev-parse --show-superproject-working-tree` means a submodule, which is not isolation.
- **Create one per agent.** Prefer the platform's own worktree tool (it owns placement, branch creation and cleanup — a manual `git worktree add` beside it creates phantom state the harness cannot see); otherwise
  `git worktree add <path> -b <branch>`. Directory priority: explicit operator preference, then an existing project-local `.worktrees/` (preferred) or `worktrees/`, then the existing global `~/.config/superpowers/worktrees/<project>/` (backward compat), else `.worktrees/` at the project root. A project-local directory MUST be **ignored before the first worktree** (`git check-ignore -q .worktrees` — if empty, add it to `.gitignore`, commit that, then proceed), or the worktree pollutes `git status` of every other checkout; a global directory needs no verification.
- **Sandbox fallback.** If `git worktree add` fails with a permission/sandbox denial, say so and work in the current directory instead — then run setup and the baseline suite in place before touching code.
- **Setup + clean baseline inside the worktree.** Auto-detect and run it (`package.json` → `npm install`; `Cargo.toml` → `cargo build`; `requirements.txt`/`pyproject.toml` → `pip install`; `go.mod` → `go mod download`), then run the project suite once. Green = `Worktree ready at <path>` and implement. Red = stop, report the failures, and ask whether to proceed — a red baseline means later failures cannot be attributed to the change.
- **One branch per agent**, commits made there under the rules above: one logical change, its
  verification in the body, its `Source:` trailer.
- **Merge back once, at the end.** When the agents have finished, integrate into the **current
  most-ahead branch** — the branch they were cut from and that has moved furthest — one finished
  branch at a time; run the suite **on the merged result** before accepting it. `--ff-only` when the
  base has not moved, `--no-ff` otherwise; **never a force push**, and never merge a red branch.
- **Clean up only what you made.** From the main root, `git worktree remove <path>` then `git worktree
  prune`; delete a merged branch only **after** its worktree is gone (`git branch -d` fails while a
  worktree still holds it). A worktree this repository did not create (the harness's) is left alone.
- **Finish with a choice, not a guess.** With the merged result green, the options are the usual four:
  merge to the base, open a PR, keep the branch, or discard (with a typed confirmation). This
  checkout's base is `Experimental`; the fast-forward to `main` stays the operator's call.

## Documentation duty

Same session as the work:
- `HANDOFF.md` - current goal, done steps, next steps, and every failed path so the next agent does not repeat it.
- `README-<domain>.md` - frozen, tested procedures only (root cause, golden rules, diagnosis commands, rollback). Never current bugs.
- **Skills, READMEs and rules** - answer the sync question in writing: *"Did you maintain skills,
  READMEs and rules all synced with what you update?"* For every changed behaviour, path, count,
  command or gate, name the file that now says it. A document that still describes the old
  behaviour is a failing gate, not a note for next time.

## Red flags

- About to `git add -f` a personal file -> stop, it is personal by design.
- "I will commit the handoff so it is not lost" -> no, it lives on disk.
- Updating from upstream on a dirty tree -> commit on a branch first (a `git stash` is safe only in a single-writer checkout).
- Thousands of modified files after a mount round-trip -> check for EOL noise.
- Claiming a file is ignored or committed without `check-ignore` / `ls-files` -> verify.
