# SCOPE

What this repository is for, and the two briefs that govern work on it. `README.md` is the map and
`SKILLS/research/SKILL.md` is the procedure; this file states the intent those two serve.

## 1. Scope — a research agent that stores, grounds and updates

**The thing to build.** One portable skill that turns any agent into a research operator with two
doors and one memory:

- **Question door** — a topic with no artifact to change: research it, store every source locally,
  and return one dated, citable report in which every number resolves to a file and a page.
- **Artifact door** — a codebase, document, dataset, docs site or running system plus the intent to
  improve it: study the artifact in full, establish the baseline of *its class*, log locatable gaps,
  research only the seeds the operator approves, and leave a ranked, harmonised, verifiable update
  plan only when a material, evidence-backed upgrade clears the value gate. If none does, record
  `NO_PROPOSAL` and the condition that would reopen the decision. Implementation happens in the
  target, under the target's own rules; the loop closes with a before/after measurement and an
  independent verdict.

The target may be a codebase, but it need not be: the same procedure runs on a document, a dataset,
a running system or a specification. Updating a codebase is the canonical example, not the only one.

**What it must guarantee.**

- **Storage** — one physical copy per source, registered before use, acquired only through the batch
  recipe; no local copy means no number and no quote.
- **Provenance** — every `S-…` key resolves to a stored folder; every claim carries a page locator
  or a file/line; a claim that cannot be located is not yet a finding.
- **Honesty** — negative evidence, killed seeds, failed probes and `inconclusive` results are part
  of the output, never trimmed for a cleaner narrative.
- **Scientific posture** — the class baseline before the gap analysis, a falsifier per seed, a
  before number for every measured change, and a verifier that is not the author.
- **Value discipline** — novelty, cleanup, and activity are not benefits by themselves. Every
  proposal compares an evidenced return with doing nothing and its costs; no proposal is a valid
  result when no material upgrade clears that test.
- **Portability** — the skill assumes no IDE, model or repository layout: a caller passes the
  research root `<R>` and the target `<T>`, and the procedure runs there.

**The second skill — turning an agent into a scientist.** The same scientific posture, made
operational: an agent that classifies what it studies, states what would refute it, measures before
it claims, preserves negative results, and submits its work to an independent verdict. The nested
`scientist-world/` project carries the factory half — one arXiv paper in, one runnable, scored
environment out, with nine builder passes, a milestone ladder, exactly three terminal states
(`ACCEPTED`, `REJECTED`, `INFEASIBLE`) and an independent verifier.

**Non-goals.** Not a chat assistant with citations; not a generic summariser; not a code generator
that writes into the target without a gate; not a corpus, a leaderboard or a training gym.

**Success criteria.** A stranger clones the repository and reproduces the last run from `README.md`
plus `SKILLS/research/SKILL.md` (the local rule is machine-local by design); the seven gates print
`PASS`; every report number resolves to a stored file and a page; every proposal row is implementable
under the target's rules; every closure names a before number, an after number and a `verified by:`;
nothing is claimed that a file does not contain.

## 2. (automiglioramento enabled) — the exponential self-improvement loop

**The question.** Use this skill to improve this skill. Research how agentic research skills are
built, then change the skill so that each iteration is better because the previous one made it
better — a compounding loop, not a linear list of fixes.

**The contract per iteration.** Each iteration is one anchored cycle on this repository as the
artifact, `A0 → B0 → A1 → operator gate → A2 → A3 → A4 → A5 → A6`:

1. **A0 — measure the skill as it is.** Read the entrypoint and every stage file in full; run a
   scripted dry-run of one question and one artifact cycle; record defects with locators and a
   `read|observed` mark. The previous iteration's scorecard is the baseline.
2. **B0 — the class baseline.** What a research-agent skill of this kind must do today: skill
   packaging and progressive disclosure, tool and context design, memory and storage, source
   provenance, evaluation of research agents, verification and adversarial testing. Three to eight
   sourced capabilities, each `standard|frontier`.
3. **A1 — seeds.** Join measured defects to the class baseline; record 0–9 evidence-backed
   candidates, each with a falsifier, value case and cost/impact rank. The count is not a quota; the
   operator may choose zero. If no candidate has a material return over no change, record
   `NO_PROPOSAL` and the reopen condition instead of padding A2–A5.
4. **A2/A3 — research and report.** Ground only the chosen seeds in primary sources; store them;
   write the dated report with a novelty ledger and negative evidence.
5. **A4 — proposal.** Rows harmonised with this repository's own rules, layout and gates.
6. **A5 — implement.** Change the skill, its scripts or its references; run the seven gates after
   every structural edit; keep the procedure and its changelog in the same commit.
7. **A6 — close and verify.** Before/after on the scorecard, an independent verdict (a different
   agent family or a deterministic check), a closure note, the next anchor named.

**What makes it exponential.** Each iteration must change three things, not one:

1. **The product** — the skill becomes better at research.
2. **The meta-procedure** — this loop itself becomes better at finding and landing improvements:
   sharper A0 probes, a better seed ranking, a cheaper measurement.
3. **The measurement** — the scorecard gains at least one check the previous iteration could not
   make, so iteration *N+1* can see defects iteration *N* was blind to.

Iteration *N+1* starts from iteration *N*'s committed result and its recorded scorecard. A claim of
compounding must be numeric: same seed, same budget, more defects found, higher gate coverage, lower
context cost, or fewer operator interventions than the previous iteration.

**Systematicity — the ratchet.** Technological change compounds because the same human inherits a
better tool, not a better brain. The agent is the same model; only the artifact accumulates. The
concepts that made that ratchet work apply here:

- **External memory** — writing survives the author: stored sources, reports, changelog, `HANDOFF.md`.
- **Standardization** — interchangeable parts: one `SKILL.md` shape, named stage files, one schema per
  artifact; a new piece fits an existing slot instead of inventing a parallel one.
- **Cumulative ratchet** — each generation starts where the last stopped: version, changelog,
  scorecard, non-regression; no gain is silently lost.
- **Instrumentation** — measurement turns craft into science: gates, scorecard, before/after, raw output.
- **Division of labour** — roles and interfaces: A0–A6, references loaded on demand, an independent verifier.
- **Reproducibility** — a result is a recipe: batch lines, `fetch_sources.sh`, deterministic eval.
- **Institutions of verification** — peer review and replication: a history-free reader, a verdict file.
- **Leverage** — the same human with a better tool: the model does not change; the procedure and its instruments do.
- **Path dependence** — bad standards persist: one fact one home, stable names, no orphan files,
  generated separated from curated, atomic commits.

**Elasticity — the hinge.** A ratchet that only tightens locks in its first paradigm: if every step
must be justified by the current scorecard, a change the scorecard cannot see is never attempted, and
the loop optimizes inside a box it never questions. Human progress needed new paradigms, not only
better stones. So keep **one bounded probe per iteration**: reversible in one commit, no existing
check weakened, and it must add the measurement that would rank it next time. Rigor is not the
opposite of exploration — it is what lets an exploration fail without loss.

**Structure is part of the artifact.** Self-evolution is systematic or it is entropy:

- one iteration = one atomic, revertable commit; the message names the effect and the iteration; the
  gates run before the commit; formatting never rides along with behaviour;
- a tool that proves useful is **officialized**: it moves from gitignored `.agent/` scratch to
  `scripts/`, is named by the procedure and `README.md`, and a check covers it; a tool left in
  `.agent/` is not part of the skill;
- folders, names and the generated/curated split stay consistent; nothing durable lives in a scratch path;
- one branch per loop, merged to `main` only when all seven gates are green; never a force push. The
  working branch is **`Experimental`** and `main` is the untouched backup: the merge is a
  **fast-forward** (`git merge --ff-only Experimental`) run **only on the operator's explicit
  command**, never automatically and never as a merge commit.

**Scorecard — freeze before iteration 1, report at every A6.**

| metric | what it proves |
| --- | --- |
| seven gates | the machine still holds |
| defect classes found at A0 (read vs observed) | the study is not a retest |
| citation resolution | every key and number resolves locally |
| context cost (lines read per run, files opened) | progressive disclosure works |
| operator interventions per cycle | autonomy without loss of control |
| proposals returned / rows reworked | the proposal is implementable |
| verifier pass rate and demotions | the verdict is independent |
| regression fixtures | a fixed defect stays fixed |
| autonomy level exercised (L1–L5, with evidence) | the loop owns more of the decisions |

**The direction — five autonomies.** The loop climbs from executing a change the operator specified
(L1) to choosing the strategy (L2), deciding what evidence the next round needs (L3), revising from
deployment feedback (L4), and revising the mechanism that chooses improvements (L5). A level is
claimed only on evidence from a closed cycle, and the verdict states it; editing the procedure is not
by itself L5. The ladder is the answer to "exponential": it names what the loop still does not own.

**The iteration ladder (no quota).** The loop continues while the scorecard can gain a check or a
metric; it pauses on a **plateau** (two iterations without a gain) or on the operator's **budget**.
A fixed count is an operator cap, not a scientific criterion. The operator set four as the initial
floor on 2026-11-11; the method does not encode that number.

- **I1 — measure and repair.** Self-audit plus one dry-run per door; fix the defects the scorecard
  exposes. Output: a clean baseline and a working scorecard.
- **I2 — absorb the field.** Research how research-agent skills are designed elsewhere (progressive
  disclosure, tool selection, memory, retrieval, evaluation); adopt what survives a falsifier.
- **I3 — compress and restructure.** Remove duplication and context waste; prove the same behaviour
  with fewer files, lines and tokens read per stage.
- **I4 — make the skill measure itself.** Add the eval harness, adversarial probes and regression
  fixtures that turn the loop into a standing capability. Prove compounding with numbers against I1.
- **I5+ — continue while the scorecard gains.** A plateau is a pause, not an end; the queue names
  the condition that would reopen it (a new source, a reader, a check, a target artifact).

**Guardrails.** No self-grading: the verifier is a different agent family or a deterministic
command, and its verdict is a file. No fabricated numbers; no success claim without the command and
its raw output. Every iteration ends with the gates, **one atomic commit**, a push and a changelog
entry. A structural edit is preceded by a backup bundle. The operator gate at A1 and before A5 is
never skipped. The value gate is not a feature quota: when no material improvement is supported, do
not make a product change to satisfy the iteration count; close as `NO_PROPOSAL` or pause under §I.8.

**Definition of done.** At least one iteration closed; each completed change iteration has a
value-positive proposal, commit and verdict, or a no-proposal decision with evidence and a reopen
condition (a process iteration may close with a closure and the queue, §I.8); the
scorecard improves on at least three metrics and nothing regresses silently; the compounding claim is
stated with numbers; `SKILL.md`, `references/`, `CHANGELOG.md`, `README.md` and the local rule agree;
`HANDOFF.md` names the next anchor and the queue names the reopen condition.
