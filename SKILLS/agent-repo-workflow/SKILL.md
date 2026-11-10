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

Before pulling upstream changes: commit or stash the real edits, then `git merge --ff-only`. Never update a dirty tree by force.

## Commit granularity

One logical change per commit, and the commit must be revertable alone. The subject names the why
and the scope; the body names the verification (command, output, gate). Never mix formatting,
renaming or generated-file churn with behaviour: a reviewer must be able to see the change and undo
it without touching an unrelated one. One loop iteration is one commit; a repair is its own.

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
- Updating from upstream on a dirty tree -> stash first.
- Thousands of modified files after a mount round-trip -> check for EOL noise.
- Claiming a file is ignored or committed without `check-ignore` / `ls-files` -> verify.
