# Executor annex — delegated per-topic execution (§14)


§12 is the brief instrument for one delegate that lives in the target; §5G.6
isolates parallel writers. Neither covers the shape a synthetic-input run
(§13), or any mandate the operator splits by topic, actually takes: **one
specialist per macro-topic, each on its own worktree, briefed with the
originals, and an orchestrator who does not do the topics' work.** This annex
is that shape. It changes no gate: A5 is still executed under the target's
rules (§5), merges are §5G.6's, verification is §10's.

### 14.1 Roles

- **Orchestrator** — one session, the operator's counterpart. It owns
  intake and the mandate (the purpose test and §13.0), the augmentation
  (§13.3), every brief, the merges, the push and the closure (§5). It does
  **not** produce a topic's gap verdicts or a topic's change: an
  orchestrator that moonlights as a specialist has no second reader left
  (§10).
- **Specialist** — one per macro-topic, named in the run header. Topics are
  split along the master's macro-topic boundaries (§13.0); a topic too
  large for one specialist is split further and the split is recorded in
  the header, never improvised mid-run.
- **Executor** — the transport a specialist runs on: an agent inside `<T>`
  under a §12 brief, a subagent of the orchestrator, or another agent or a
  human. The choice is recorded at intake. Only the transport changes —
  how the brief is delivered and how completion is signalled; the brief
  package, the worktree rule and every gate are identical. An executor
  that cannot read the full package or cannot work in an isolated
  worktree is declared at intake and the plan changes there — the package
  is never quietly weakened to fit it.

### 14.2 The brief package — originals, in full

A specialist's brief is a **file**, cited by path, and carries §12.2's
eight fields plus, per topic:

1. the topic's **original extracted text** — the master's stage-1 section
   verbatim (§13.1), not a paraphrase and not the orchestrator's summary;
2. the topic's **augmentation block** (§13.3);
3. the topic's **full stored sources** — every source the verdict may rest
   on, as the stored copy itself (the §1 package, or its full text
   companion), passed by path and read in full by the specialist;
4. the target, its trunk and HEAD, the assigned worktree (§14.3), the
   verdict vocabulary (§3.3, via §13.4), and the output file the topic
   report lands in.

**A brief that passes only a summary invalidates the verdict.** A report
produced from a summary-only brief is redone from a full package, not
patched. Sources travel by path, once, in the package; a specialist reads
its own topic's set only — the orchestrator does not re-read every source,
it reads the frontier notes, the index, and spot-checks (§14.4).

### 14.3 Worktree per topic

Each specialist works on its **own worktree** of `<T>`, one branch per
topic named for the run and the topic, cut from the trunk HEAD recorded at
intake. The mechanics — detect-first, directory priority, ignore before
first worktree, green baseline before editing, one writer per checkout —
are §5G.6's and are not restated here. This annex adds only: no two
specialists share a checkout even for a "small" topic; the trunk is never
written by a specialist; read-only study may run on the trunk checkout
only when the brief says so and nothing is written there. Shared-file
conflicts between topics are the orchestrator's problem at merge time,
never solved by two specialists editing one checkout.

### 14.4 The report is a claim

A specialist's topic report — verdicts with their locators, the change,
its battery result — is a **claim** until the orchestrator verifies it:
the code evidence spot-checked against `<T>` itself, the worktree and
HEAD re-read, the battery artefact opened, the live surface where §5/§5G.7
require one. Verification effort scales with the claim, not with trust in
the executor. A verdict whose evidence does not survive the spot-check
goes back as a continuation brief naming the discrepancy and the evidence
for it — inside a mandate the operator already approved, continuations are
automatic under §12.3's authority table and §3.3's mandate-as-gate clause;
they are not re-asked. A specialist that finds its own verdict wrong —
already implemented, infeasible, blocked on a named external dependency —
reports that with evidence and stops on that item; it does not substitute
an easier item and call the row done.

### 14.5 Merges and closure stay singular

Topics land one at a time: the orchestrator merges each topic branch in
the order the plan declares (least-dependent first unless the plan says
otherwise), re-runs the touched area's battery on the merged tree before
the next merge (§5G.6, §5G.3), and resolves conflicts by reading both topic
reports — never by asking a specialist to rebase blind. The secret scan,
the push and the closure are the orchestrator's alone (§5, §9): the
closure reconciles the mandate line by line, and a topic reported done
code-side only is `UNPROVEN` in it until the real-surface evidence exists.

### 14.6 The method update is its own parallel workstream

When the mandate includes updating the general method itself — the research
skill, its references, its tools — that update is a **specialist workstream
of its own**: one dedicated executor (typically a subagent of the
orchestrator), on its own worktree, run **in parallel** with the topics and
landing through the skill's own §11 self-improvement iteration (scorecard,
proposal, ledger, rehearsal, changelog), not through a topic branch. It is
neither a side task the orchestrator does between merges nor a serial
activity appended after the run: a method change and a topic change answer
to different gates, so folding one into the other loses the method's own
rehearsal. The orchestrator briefs it with the change it must land; the
merge order (§14.5) places the method landing where the plan declares it, and
the closure (§5) reconciles the method workstream as one more mandate line.
