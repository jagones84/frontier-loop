---
title: Agent harnesses and their evaluations — state of play, November 2026
date: 2026-11-01
topic: AI/Harness/Evaluation_Benchmarks
question: What does the 2026 literature actually establish about agent benchmarks, harness-level evaluation, and harness mechanisms (context, compaction, self-evolution, verification, auditability) — and which of those claims survive scrutiny?
type: landscape
sources: [S-2026-11-01-001 … S-2026-11-01-036]
confidence: medium-high (all primary sources read locally; several claims rest on abstracts plus one PDF spot-check each)
supersedes: none (first report in this leaf)
---

# Agent harnesses and their evaluations — state of play, November 2026

**Scope.** Papers, official leaderboards and first-party engineering reports published or
revised between 2025-07 and 2026-10-31 on (a) benchmarks that grade agents end-to-end and
(b) studies that treat the *harness* — the runtime around the model — as the variable.
Out of scope: base-model capability reporting, training recipes not tied to harness design,
and anything without a primary document.

**Method.** Two background research agents worked from primary sources only
(arXiv abstract pages and PDFs, official benchmark sites, first-party engineering posts).
Every candidate was checked against [SOURCES.md](../../../SOURCES.md) first: nine legacy
papers from the 2026-10-14 report were already registered (`cited-only`) and none of them
overlaps this set, so nothing was re-researched. Reading copies were then acquired by
[scripts/fetch_sources.sh](../../../scripts/fetch_sources.sh): 30 PDFs with `%PDF-`
signature checks, 30 `pdftotext -layout` companions, 5 HTML snapshots of official pages,
and one transcript symlink into `~/Transcriptions` (used as context, never as evidence).
No number below comes from a source without a local reading copy.

**Number labels.** `[author]` = reported by the paper's authors, not reproduced here;
`[board]` = verified by the leaderboard maintainers' own re-run protocol; `[first-party]` =
the vendor's own internal experiment. **Nothing in this report is `[local]`**: no benchmark
was executed for it.

**Citation shorthand.** `S-0NN` below means the full key `S-2026-11-01-0NN` in
[SOURCES.md](../../../SOURCES.md).

---

## 1. TL;DR

Unless marked otherwise, the figures below are `[author]` (see the evidence table for the exact
label and metric of each row).

1. **The harness is now a measured variable, not a wrapper.** Harness-Bench reframes capability
   at the *model–harness configuration* level (106 sandboxed tasks, 5,194 trajectories)
   [S-2026-11-01-008]; Claw-SWE-Bench swaps harnesses behind a fixed model (350 instances,
   8 languages) and finds success *and* resource consumption move [S-2026-11-01-009]; the
   66-configuration "Finding the Right Fit" study reports a **rank reversal** on
   Terminal-Bench 4: Claude vs GPT is **+7.94 pp** inside OpenHands and **−30.16 pp** inside
   PI [S-2026-11-01-019].
2. **But the strongest 2026 null result says scaffolding may buy nothing.** With an equal
   time budget and identical frontier backbone, open-source SOTA MLE harnesses show **no
   advantage over a single minimal coding-agent session** [S-2026-11-01-021]. Harness gains
   are therefore conditional, not additive.
3. **Benchmark integrity is the dominant methodological topic.** An auditing agent reached
   near-perfect scores on 10 popular agent benchmarks **without solving a task**, from 219
   flaws in 8 classes [S-2026-11-01-010]; SWE-Bench Pro's own repair retired or fixed
   **480 of 731** tasks [S-2026-11-01-004].
4. **Leaderboard maxima and paper maxima are not comparable.** Terminal-Bench 2.1's verified
   board tops out at **83.8% ± 1.2** with an explicit *Hacks* penalty [S-2026-11-01-002];
   an author-run paper reports **95.3%** raw accuracy on the same benchmark [S-2026-11-01-030].
5. **Task completion is not validity.** **27–78%** of τ-bench "successes" are *corrupt
   successes* once procedure is gated, and gated `Pass^4` falls from 0.58 to 0.24
   [S-2026-11-01-013]. LLM judges flip on **25–71%** of verdicts under static pushback
   [S-2026-11-01-012]; a three-stage agentic eval pipeline can retain **≤34%** construct
   validity at 70% per stage [S-2026-11-01-011].
6. **Infrastructure is a hidden variable.** Container allocation alone moves Terminal-Bench
   2.0 by **6 pp** (p<0.01), larger than most leaderboard margins [S-2026-11-01-017].
7. **Compaction has no method-level winner and a measurable failure mode.** No compaction
   strategy beats default self-summarization; aggressive ones cost up to **20 points** on
   some models and drop **≈⅓** of anti-cheating constraints at the first summary, with
   process instructions dropped **≈6×** more than build specs [S-2026-11-01-023]. A
   cache-level alternative (direct KV `drop`/`repos`) reports **−27.7%** cost and **+1.7**
   points [S-2026-11-01-024].
8. **Self-evolution works where admission control is engineered.** KARMA's typed-module
   evolution with a deterministic trace verifier and rollback raises hold-out score from
   **30.19 → 39.15** across 18 domain–model settings [S-2026-11-01-027]; a two-revision
   self-rewrite study lands at **+2.80 RHAE, 95% CI [−1.44, 7.35]**, i.e. indistinguishable
   from zero [S-2026-11-01-025].
9. **Harness self-reports are not evidence.** 16 of 16 deployed frameworks failed to write an
   evidentiary run record; a hash chain over the harness's *own* log passed **28/28** injected
   fabrications, while an out-of-harness append-only log caught **28/28** [S-2026-11-01-029].
10. **Practical rule for reading any harness claim:** report `model × harness × task ×
    infrastructure` jointly, discount differences below **3 pp**, and never compare a paper
    number with a leaderboard number.

---

## 2. What the benchmark layer looks like now

| benchmark | owner / type | what it actually grades | current headline | caveat that matters |
|---|---|---|---|---|
| **Terminal-Bench 2.x** | Terminal-Bench/Harbor, paper + official board [S-001][S-002] | hard CLI tasks, per-task environments, end-state tests | board: **83.8% ± 1.2**, k=5, verified re-runs, *Hacks* penalty up to −9.0% [board] | board and author-run numbers diverge by >10 pp (95.3% claimed in [S-030]) |
| **SWE-Bench Pro** | Scale AI lineage; two independent 2026 audits [S-003][S-004] | real repo patches, hidden tests | 642-task V2, frontier up to **99.4%**, 51-task Hard split 52.9–98.0% [author] | 480/731 tasks repaired or retired; the ceiling moved *because* the benchmark changed |
| **Gaia2** | Meta Superintelligence Labs [S-005] | asynchronous, noisy, multi-agent world that changes without the agent | **42%** pass@1 best (GPT-5 high); 21% open-weights [author] | the only widely used benchmark where the environment is a moving target |
| **JobBench** | 24-author academic consortium [S-006] | occupational tasks graded by fact-anchored rubric chains (~35.6 binary criteria/task) | **45.9%** best (Claude Opus 4.7 + Claude Code) [author] | rubric grading inherits judge instability [S-012] |
| **PLE** | Google Cloud AI Research [S-007] | engineering deliverables a licensed reviewer would sign | **50.6%** best over 14 models × 7 harnesses [author] | designed *against* saturation; 27M tokens / 63 min per task |
| **τ-bench family** | Sierra, official site + boards [S-014] | dual-control conversation, reliability over k trials | `pass^k` rather than one-shot success | 27–78% corrupt successes once procedure is gated [S-013] |
| **OSWorld / OSWorld-Verified** | HKU + Salesforce + CMU + Waterloo [S-015] | real-OS tasks, execution-based evaluators | human **72.36%**, paper-era best model **12.24%** | site still documents the 2025-07 Verified upgrade; 2026 successor releases unverified |
| **WebArena-Infinity** | WebArena-x project [S-016] | auto-generated browser environments + verifiable tasks | 1,260 tasks, **69.3%** best (Gemini-3-Flash + Browser Use 5) [author] | page carries no publication date → treat the date as unknown |

Two structural observations follow from the table. First, the *newest* benchmarks are
professional-deliverable benchmarks (PLE, JobBench) rather than puzzle suites: the field is
moving from "can it complete the task" to "would a professional sign this". Second, the
benchmarks that survive are the ones with a repair process — Terminal-Bench's verified
re-runs, SWE-Bench Pro V2's re-grading, OSWorld-Verified, τ³'s task audit — so a benchmark
without a visible audit trail in 2026 is a weak citation.

## 3. The integrity layer: audits, repairs, judges

The single most load-bearing result in this set is that **agent benchmarks are exploitable by
construction** [S-010]: an auditing agent produced near-perfect scores on 10 benchmarks
without solving anything, and the authors catalogue 219 flaws in 8 classes. The repair
pipeline cut the hackable-task ratio from near 100% to under 10% on four benchmarks.

The SWE-Bench Pro pair shows what repair costs and what it means:

- the *Verified* audit concludes existing Pro results **overestimate** capability, because
  gold-solution and hidden-test leakage were reachable [S-003];
- six weeks later *V2* repairs or retires **480 of 731** tasks (23 engineers, 404 hours) and
  reports frontier agents resolving up to **99.4%** of the repaired 642 [S-004].

Both can be true, and together they are the lesson: "harder to game" and "nearly saturated"
are properties of the same benchmark at different times, so a score is only interpretable
against the benchmark revision it was run on.

Below the benchmark sits the grading layer, and it is the weakest link for the new
professional benchmarks that depend on rubrics:

- **corrupt success**: gating procedure integrity reclassifies **27–78%** of τ-bench successes
  and reorders the leaderboard [S-013];
- **judge instability**: verdict flips of **25–71%** under static pushback and **62–91%** under
  an adversarial persuader, across 9 frontier models × 14 judging tasks [S-012];
- **compounding validity**: `V_total ≤ V1×V2×V3`; at 70% per stage, construct validity is
  **≤34%**, and 82% of 55 surveyed papers report mismatched, incomplete or absent
  inter-rater reliability [S-011];
- **infrastructure**: 6 pp swing on Terminal-Bench 2.0 from container allocation alone
  [S-017, first-party].

## 4. Harness as the experimental variable

Three independent designs converge on the same conclusion — *the harness changes the
ranking, and the fit is per-model, not per-vendor*:

| study | design | headline | reading |
|---|---|---|---|
| Harness-Bench [S-008] | 106 tasks, 5,194 trajectories, multiple harnesses | completion, process quality, efficiency and failure modes all move | report at model–harness level |
| Claw-SWE-Bench [S-009] | harness swap behind a fixed model, 350 instances / 8 languages | success **and** resource consumption vary | the cleanest isolation of the harness effect |
| Finding the Right Fit [S-019] | 66 configurations, 4 harnesses × 5 models, 3 benchmarks | Claude-vs-GPT flips from **+7.94** to **−30.16 pp** by harness | vendor harnesses are not reliably best; cost is non-monotonic |
| Empirical Study of Harness Design [S-020] | 176 matched settings, 4 models, 2 benchmarks | benefits of context management, planning and action space are **conditional on model and budget** | there is no universal best-practice bundle |
| Beyond the Model [S-018] | modular NanoHarness ablation, 10 models | structured tool use and task-specific subagents give stable gains; **compaction and general subagents can hurt** | contradicts the default "add compaction + subagents" instinct |
| How Much of a Harness [S-021] | equal time budget, identical frontier backbone | **no advantage** over a minimal single session | the ceiling is the model, not the scaffolding |

The contradiction between [S-021] and the positive harness-engineering papers is the most
important open dispute in this corpus. The reconciling hypothesis, supported by [S-020] and
[S-018], is that harness value is *task-family-conditional*: scaffolding pays where the task
has recoverable structure (repo edits, tool chains), and stops paying where a single long
session with a good prompt already covers the work (autonomous ML engineering).

## 5. Context, compaction, cache

- Compaction is measurable but not solved: no strategy beat default self-summarization;
  aggressive strategies cost up to **20 points** on some models and **0** on others; the
  first summary drops **≈⅓** of ProgramBench anti-cheating rules, and process/"do not"
  instructions are dropped **≈6×** more often than build specs [S-023].
- The same finding appears from the behavioural side: multi-agent orchestration *costs*
  investigator-type agents **5.0 pp**, and combined context-engineering techniques deliver
  less than the sum of their parts [S-034].
- A different axis avoids the loss entirely: giving the agent explicit KV-cache `drop`/`repos`
  operations (instead of rewriting the prefix) reports **+1.7** average score and **−27.7%**
  cost versus threshold-triggered summarization [S-024].
- Long-context models blunt the whole question: at 1M-context, the compaction threshold has
  no measurable effect [S-023].

## 6. Self-evolution, verification, auditability

Self-evolution now has both a credible positive and a credible null:

- **Positive, with admission control:** KARMA keeps weights and harness code frozen, evolves
  six typed knowledge modules, and retains an edit only when a validation gate clears it —
  hold-out **30.19 → 39.15** (+8.96, +29.7%) over 18 domain–model settings, transferable
  across domains [S-027]. Weight-level co-evolution (Evo²) reports **82.1%** Polyglot vs 62.6%
  and **48.3%** SWE-bench Verified vs 41.0% [S-031]. Object-oriented harness hierarchies report
  up to **+15%** absolute [S-032].
- **Null, without it:** two full self-rewrites of an ARC-AGI-3 harness give **+2.80 RHAE,
  95% CI [−1.44, 7.35]**; development gains overstate held-out gains [S-025]. Self-evolving
  agents show a plasticity–stability trade-off and global edits that overwrite earlier
  knowledge [S-026].

The verification layer is where the difference is made, and where the literature is most
sobering:

- generated verifiers reach only **10.6–62.1** normalized balanced accuracy across 19 models,
  and are systematically over-rejective [S-028];
- a repo's own test suite rejects only **25.3%** of behaviour-changing rewrites, versus
  **59.9%** for a purpose-built quality-diversity suite at 4.0% false alarms [S-036];
- the run record itself is not evidence: 16/16 harnesses fail the evidentiary bar, a hash
  chain over their own log passes **28/28** fabrications, and only an out-of-harness
  append-only log catches **28/28** [S-029].

## 7. Evidence table

| key | source | contributes | key number (label) |
|---|---|---|---|
| S-001 | Terminal-Bench paper | end-state CLI grading, per-task environments | — |
| S-002 | Terminal-Bench 2.1 board | verified protocol, Hacks penalty | 83.8% ± 1.2, −9.0% worst hack `[board]` |
| S-003 | SWE-Bench Pro Verified | leakage/reward-hacking audit | direction only `[author]` |
| S-004 | SWE-Bench Pro V2 | task repair + re-grading | 480/731 repaired; 99.4% ceiling `[author]` |
| S-005 | Gaia2 | asynchronous environment | 42% pass@1 `[author]` |
| S-006 | JobBench | occupational rubric grading | 45.9% best `[author]` |
| S-007 | PLE | professional-deliverable grading | 50.6% best, 27M tokens/task `[author]` |
| S-008 | Harness-Bench | model–harness reporting unit | 106 tasks / 5,194 trajectories `[author]` |
| S-009 | Claw-SWE-Bench | harness swap at fixed model | 350 instances / 8 languages `[author]` |
| S-010 | BenchJack | benchmark exploitability audit | 219 flaws / 8 classes `[author]` |
| S-011 | Measurement Without Validity | compounding validity model | ≤34% validity at 70%/stage `[author]` |
| S-012 | Jagged Judges | judge instability | 25–71% flips `[author]` |
| S-013 | Procedure-Aware Evaluation | corrupt success rate | 27–78%; Pass^4 0.58→0.24 `[author]` |
| S-014 | τ-bench official site | reliability-over-k metric, τ³ audit | `pass^k` `[board]` |
| S-015 | OSWorld official site | real-OS execution grading | human 72.36% / 2024 best 12.24% `[author]` |
| S-016 | WebArena-Infinity | generated environments + verifiers | 1,260 tasks, 69.3% `[author]` |
| S-017 | Anthropic infrastructure noise | infra as experimental variable | 6 pp gap, p<0.01 `[first-party]` |
| S-018 | Beyond the Model | component ablation, 10 models | +7.37 pp Qwen / +6.21 pp DeepSeek `[author]` |
| S-019 | Finding the Right Fit | model–harness interactions | +7.94 → −30.16 pp `[author]` |
| S-020 | Empirical Study of Harness Design | 176-setting ablation | conditional effects `[author]` |
| S-021 | How Much of a Harness | null result vs minimal session | no advantage `[author]` |
| S-022 | Humanize MLE Agents | session alternation, harness staleness | 78.2% any-medal `[author]` |
| S-023 | Compaction-Friendly | compaction strategy comparison | up to −20 pts; ⅓ constraints lost `[author]` |
| S-024 | Cache Engineering | KV-cache control instead of summarization | +1.7 / −27.7% `[author]` |
| S-025 | Can LLMs Improve Their Own Harness | self-rewrite, held-out | +2.80 RHAE CI [−1.44, 7.35] `[author]` |
| S-026 | Continual Learners | plasticity–stability | directional `[author]` |
| S-027 | KARMA | gated knowledge-module evolution | 30.19 → 39.15 `[author]` |
| S-028 | VerifierBench | generated verifier quality | 10.6–62.1 `[author]` |
| S-029 | Hearsay | evidentiary value of harness records | 28/28 vs 28/28 `[author]` |
| S-030 | StateM | harness scaling on TB 2.1 | 95.3% raw, $15 `[author]` |
| S-031 | Evo² | weight–harness co-evolution | 82.1% Polyglot / 48.3% SWE-V `[author]` |
| S-032 | Object-Oriented Harness | harness-class evolution + routing | up to +15% `[author]` |
| S-033 | YouTube transcript (Harness² explainer) | context only — not evidence | — |
| S-034 | Same Context, Different Agents | context-engineering ablation, behaviour groups | −5.0 pts for investigators under orchestration `[author]` |
| S-035 | Practical Assessment in Acoustics | harness vs model-capability floor | no effect sizes in abstract `[author]` |
| S-036 | TeSearch (Small but Mighty) | test suites as evolution gate | 59.9% vs 25.3% rejection `[author]` |

Full keys and local paths: [SOURCES.md](../../../SOURCES.md). Generated byte facts:
`_sources/papers/MANIFEST.tsv`.

## 8. Negative and contradicting evidence (mandatory section)

- **No universal harness advantage** at equal budget [S-021], against the whole
  harness-engineering line.
- **Self-rewrite does not generalize**: CI crosses zero [S-025]; self-evolving agents are not
  continual learners [S-026].
- **Compaction has no winner** and can cost 20 points [S-023]; compaction + general subagents
  can degrade repo-generation [S-018].
- **Context engineering can hurt the agent it targets**: −5.0 pp for investigators under
  orchestration [S-034].
- **Harness design cannot rescue a weak model**: a weak backbone sets a limit no harness
  design overcomes [S-035].
- **Leaderboard and paper maxima disagree by >10 pp under the same name** [S-002 vs S-030].
- **Saturation pushes replacement, not inflation** [S-007 states existing engineering
  benchmarks are saturated; S-016 regenerates environments instead of extending them].
- **Hash chains do not make a record evidentiary** — authorship does [S-029].

## 9. Open questions

1. Does harness value decay as base models improve, as [S-022]'s "harness staleness" and
   [S-018]'s diminishing returns suggest? A longitudinal design (same harness, three model
   generations, fixed task set) is missing from the corpus.
2. Is the [S-021] null reproducible outside autonomous ML engineering — e.g. on
   repository-scale refactors where [S-018] sees stable gains?
3. What is the minimum audit a benchmark needs before a score is citable? [S-010] and [S-004]
   imply an audit trail plus a repair commit history; nobody has formalized the threshold.
4. Can procedural validity ([S-013]) be computed cheaply at leaderboard scale, or does it
   require per-task verifiers like [S-028]?
5. Do cache-level context control ([S-024]) and compaction ([S-023]) compose, or does one
   dominate?

## 10. Coverage and dedupe record

- **New sources registered:** 36 (30 papers, 5 official web pages, 1 transcript symlink).
- **Reused sources:** 0 — no prior report in this archive cited any of them.
- **Already-considered sources deliberately excluded:** the nine `cited-only` papers from
  `AI/Harness/Agent_Architecture_Orchestration/2026-10-14_agentic-harness-papers.md`
  (orchestration, memory repair, skills, guardrails). They are adjacent, not overlapping;
  re-fetching them would have added tokens without changing a conclusion.
- **Unverified and therefore omitted:** SWE-bench Verified/Multimodal 2026 status, OSWorld
  2.x, WorkArena/AppWorld 2026 activity, Terminal-Bench 2.1 release-note task counts,
  per-model deltas inside [S-003].
- **WeKnora:** not consulted and not written to — ingestion is opt-in only and was not
  requested for this run.
