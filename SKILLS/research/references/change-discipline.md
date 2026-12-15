# Change discipline — the digested change skills (A4→A6)

This file digests the change skills so the procedure runs **without them
installed**. When an equivalent skill is installed, it is an accelerator; the
rules below stay normative and the target's own rules still win at A4/A5.

Sources digested (not referenced at runtime): `software-design`,
`ship-governance`, `output-verification` + `outcome-verification`,
`change-comprehension`, `using-git-worktrees` +
`finishing-a-development-branch`, `systematic-debugging`,
`verification-before-completion`, `writing-plans`, `source-driven-development`,
`repo-orientation`; git side: audited `--no-ff` merge, rebase-exception with
`merged/<name>` tag, harmonised conflicts, product-only commits, worktree
isolation, notes. Commit-message criteria stay owned by
`agent-repo-workflow`; §5G.6 restates the trailer contract.

## 5G.1 Design gate — before the first line

Answer in writing, one line each: the module's one-sentence responsibility;
the coupling (who calls it, who it calls); what is hidden and what crosses the
boundary; which existing pattern it matches (grep first — naming, structure,
comments). Stop when one change forces edits across many files, when a module
has no one sentence, or when a new top-level folder would hold one file: that
is a redesign, not an edit.

## 5G.2 Governed stages — evidence, never assertion

`plan → generate → test → review → validate → ship`. Every stage names its
artifact; a stage that cannot name its artifact did not run. "Fixed / verified
/ works" is not evidence. Each gate closes with a `Not checked` list. The
plan turns accepted rows into an executable order with context pointers; one
row per commit; independent rows may run in parallel with one integration row
owning the merge and its gate.

## 5G.3 Output versus outcome — both gated

**Output** (the change does what it claims, on the exact revision under test):
build, lint, typecheck, the named suite, static/security checks. **Outcome**
(the problem is actually solved, nothing new broken): the before number with
protocol, `n` and raw output beside the after number; the neighbours and the
real surface (§5G.7); distant callers of every changed symbol. Output never
stands in for outcome. A green run before the last edit certifies the earlier
tree: re-run on the final tree.

## 5G.4 Comprehension — what actually moved

Before review, state: what changed (files, symbols), the blast radius (direct
plus transitive callers), the risk (contract, migration, permission, data
loss), and what was deliberately left out. A review bounded to the diff misses
cross-file and convention defects: the reviewer falsifies from the diff **and
its callers**, not from the author's notes.

## 5G.5 Debug — reproduce first, then fix

Reproduce on the failing test or the before measurement before editing. Keep an
independent oracle beside the new test (existing regression, held-out case, or
the operator). Fix the branch, never weaken a pin to land it. Update an
expectation only when the new behaviour is intended, and say why in the test.

## 5G.6 Git — one writer, audited merge, product-only commits

- **One writer per checkout.** A dirty tree you did not make is another writer:
  wait, isolate in a linked worktree, or ask — never stash, clean or overwrite
  to "make room". Detect first: `git rev-parse --git-dir` vs
  `--git-common-dir` (equal = normal checkout, different = already in a linked
  worktree — do not nest another); a non-empty
  `git rev-parse --show-superproject-working-tree` means a submodule, not
  isolation.
- **Isolate parallel work.** One worktree and one branch per agent, cut from the
  current integration-branch HEAD. The shared checkout never moves HEAD to
  "test something". Directory priority: explicit preference, then existing
  `.worktrees/` (preferred) or `worktrees/`, then the existing global
  superpowers worktree home (`superpowers/worktrees/<project>/` under the
  XDG config home, `~/.config`), else `.worktrees/` at the root;
  a project-local dir must be ignored before the first worktree (add to
  `.gitignore` and commit that first). A sandbox denial of `git worktree add`
  means work in place plus setup and baseline suite before any edit.
- **Start from a green baseline.** Set up inside the worktree (deps per
  manifest) and run the suite once before editing: green = implement, red =
  stop and report — later failures cannot be attributed to the change.
- **Merge audited, once, at the end.** `merge --no-ff <branch>` from the main
  path, after re-reading HEAD and running the suite on the final tree. Rebase is
  the exception (private branch, clearly simpler): then tag the landing commit
  `merged/<branch>` so provenance stays visible. Never force-push the working
  branch; the backup branch (`main`/`master`) fast-forwards only on the
  operator's explicit word.
- **Harmonise conflicts.** Read both sides plus the common ancestor; keep the
  combined behaviour the product must hold; no markers, no dropped side to
  "make it build". Prove with tests on the final tree. A clean merge after a
  file-replacing refactor proves nothing about content: audit every claim that
  touched the replaced file and prove each still holds in the new home.
- **Unmerged means ancestry, not content.** A rebase or cherry-pick lands the
  same content under new ids and still reads "unmerged": prove with patch-id
  equality before acting, never re-merge a duplicate. A branch with zero
  unmerged commits can still own uncommitted edits: judge the working tree,
  never the branch alone.
- **Commit only what the product ships.** One logical change per commit,
  revertable alone; no formatting/rename/generated churn beside behaviour. The
  subject is one imperative line naming effect and scope; the body carries the
  why and the verification (command, output, gate); the trailer carries
  `Source: <key> §<loc>` for every change born from a stored source, and the
  non-obvious block carries the same key as a one-line comment. Stage paths one
  by one; a stray committed file leaves via `rm --cached` plus an ignore rule.
- **A turn that owns a worktree must not end dirty.** Commit, or record what
  remains where the next agent looks, and flag it. A decision another agent
  would re-derive (why a branch stays unmerged, an odd commit) is incomplete
  until it is a branch/commit note; a silent decision is a defect. Prune only
  clean, merged branches, one tree at a time.
- **Ground every step in the artifact.** Decide from the target's files and its
  pinned dependency versions, never from memory of an API: detect the version,
  fetch the one official page for the call, follow its pattern for that
  version, cite the deep link beside the decision.

## 5G.7 Verify on the real surface — the general protocol

Name the observable, then measure it there (rendered page, real click, the
response the page reads). Exercise every state of every touched control (all
options, twice, after reload, empty state that says why and offers the way
back), the neighbours (zoom, viewport, phone and desktop), and the same state
through the real path plus its API. An empty result is a hypothesis: prove the
store is really empty. Write down what was **not** exercised. A defect the
operator found gets a pin for that state in the same commit as the fix.

## 5G.8 Orient in any target — relative paths, code wins

Read in order: the target's mission/contract doc, its architecture map, its
route/CLI reference, its testing playbook. Map each capability to the file that
implements it; report paths relative to the target root, never machine
absolute; docs are the map, code the terrain — when they disagree, code wins
and the row is corrected. A claim about how the target works needs a
`file:line` or a run, never a restatement.
