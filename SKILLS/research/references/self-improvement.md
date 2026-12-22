# Self-improvement — the loop on a skill (I)

When the artifact is this procedure, or any skill like it, the A0→A6 cycle runs on the skill itself.
This file owns that loop; the caller's scope owns *why*, and §6/§4 still own every report and
proposal the loop writes.

### I.1 The contract

- **A deterministic scorecard, frozen before the first change.** It measures the six families of
  §I.3; each check names the property it proves. Raw output is stored, not summarised. A check may be
  corrected when it is wrong, and the correction is recorded with the old and the new result; no check
  may be weakened to make a change pass.
- **Three changes per iteration**: the product (the skill), the meta-procedure (how the next
  iteration finds and lands improvements), and the measurement (at least one new check the previous
  iteration could not make). Without the third, the loop is linear.
- **A version and a changelog entry per landed iteration.** The scorecard names the version it
  measured.

### I.2 The order

`A0 measure → B0 class baseline → A1 seeds → operator gate → A2/A3 research and report → A4 rows →
A5 change → A6 score, verdict, closure.`

A0 reads the whole procedure, runs the scorecard and its gates, and records the baseline with locators;
B0 asks what a skill of this class must do; A2 stores sources; A5 changes the procedure and its gates.

### I.3 What the scorecard must contain

| family | a check proves |
| --- | --- |
| structure | front matter, a version, every reference listed and resolvable, every `§` resolving to its file, named scripts and procedures present or optional |
| contracts | report sections, proposal fields, battery counts, stage names, verifier sections |
| sync | the map names every published face; no path that was deleted survives; the rule and the skill agree |
| cost | total procedure lines and each door's minimum read set |
| duplication | long lines and word shingles present in more than one file, against a stated budget |
| use | a rehearsal: an agent that did not write the change produced an artefact, and a gate judged it |

Metrics are reported beside the checks: procedure lines, each door's minimum read set, duplicated long
lines and 8-word shingles. A cost metric that grows without a contract gain is a finding, not a neutral
fact. The instrument is `scripts/eval_skill.py`; `--probes` adds the drift audit.

The scorecard also carries **cost ceilings**. A ceiling crossed is a finding: the next iteration
compresses first, or raises it in a verdict that says why.

### I.4 Non-regression and drift

- Every check that passed before the change still passes; a regression parks the row.
- **Replay the previous iteration's fixtures**: a removed reference, a broken `§`, a stale path, CRLF or
  a duplicated fact must each fail the instrument, while a meaning-preserving edit must not change the
  score. The drift audit answers the co-evolution trap: a skill tuned to its own bank is fragile.

### I.5 Independence, claims, stopping

- The author is never its only verifier: the deterministic command first, a different agent family
  second when one exists; a verdict built on the author's notes is invalid (§10).
- A claim of compounding is numeric: same seed, same budget, more defects found or lower context
  cost. `n=1` deterministic results say so; a variable metric needs `n ≥ 5` with its spread.
- **Stop on a plateau:** two consecutive iterations without a metric gain end the loop and the
  plateau is reported. More iterations are not more science.

### I.6 What an iteration leaves

In the cycle folder: the §9 files, `verdict-<i>.md` and the raw scorecard; in the repository: the
change, its version, its changelog entry and green gates. Local state: one folder per artefact, no loose file.
The closure of an iteration carries the §5 sense check — the mandate reconciliation and its three
questions — as its own section; an iteration that cannot state what its mandate still lacks has
not closed.

### I.7 Systematicity — the ratchet

Technology compounds because the same human inherits a better tool, not a better brain. So the loop
is systematic or it is entropy:

- **One iteration, one atomic commit.** Name it `<type>(skill): <effect> (I<n>)`; run the gates
  before it; it must revert alone; no formatting or renaming rides along with behaviour.
- **Officialize a tool before it is relied on.** `.agent/` is local state; a tool that proves useful
  moves to `scripts/`, is named by the procedure and the README, and a check covers it. A tool that
  exists only in `.agent/` is not part of the skill.
- **Keep the structure.** One fact, one home; stable names; generated files separate from curated
  ones; no orphan file and no second truth.
- **One branch per loop**, merged to `main` only when every gate is green; never a force push.

### I.8 The loop does not end — the queue and the pause

- Every A6 writes, beside the closure, `06-next.md`: a ranked queue of open seeds, each with a
  falsifier and a reopen condition, plus the next anchor and the consumer that could run it. The next
  session starts from `HANDOFF.md` and that queue, never from memory. A seed that rests on an unrun
  probe names the probe and its cost; run it before proposing.
- A **process iteration** — no new claim about the field — closes with the closure, the scorecard
  and the queue; it writes no new dated report. A **research iteration** — a new claim — writes the
  report too. The closure says which one it was.
- The loop has no terminal "done". It **pauses** on a plateau (two iterations without a new check
  or metric gain) or on the operator's budget; both are states with a reopen condition, not an end.
- **Self-modification is allowed everywhere**, this file included. Three boundaries stay
  operator-gated: storage and payload, publication scope, credentials. A change to this contract
  needs the same gates and an independent verdict as any other.
- A pause is not a block: the queue names what would reopen it — a new source, a reader, a check,
  a target artifact.

### I.9 Where the loop stands — the five autonomies

An improvement loop is a ladder of decisions it owns, and a claim of progress that does not name the
level is unmeasured:

- **L1 — execution.** The operator states what to improve, how, and what counts as success; the loop
  applies the change.
- **L2 — strategy.** The criteria stay fixed; the loop diagnoses the weakness and chooses the change.
- **L3 — experience.** The loop also decides what evidence or practice the next round needs.
- **L4 — environment.** The loop revises persistent behaviour from deployment feedback, under
  external acceptance rules.
- **L5 — meta.** The loop revises the mechanism that governs its own next improvement — how it
  selects, measures or generates changes.

Every iteration records the level it **exercised** and the evidence. A level is claimed only when a
closed cycle shows the decision was made and kept without the operator; executing a change the
operator specified is L1 however large the change. Editing this file is not automatically L5 — L5 is
a revised selection mechanism justified by evidence. A rise is a finding the verdict states.

### I.10 The proposal to itself — generation, representation, application

An iteration that changes the procedure is a proposal with one reader: whoever runs the loop. Write it
before the change and keep it after it lands:

- **Generation.** One page per iteration at `<R>/.agent/tester_harness/proposals/<date>_<i>.md`
  (local): a decision line stamped `date: YYYY-MM-DD HH:MM`, then one row per candidate with `id`,
  `status` (`accepted`, `rejected`, `parked`), `title`, `subject`, `impact`, `value case`, `proof`,
  `metric` with its protocol, `entropy`, `rollback`, `falsifier`; a falsifier precedes the change,
  a rejected row stays. Candidate count is evidence-determined, not a quota. An accepted row must
  show material return over no change; a novel or easy edit is not enough.
- **Representation.** The Markdown is canonical; `scripts/render_proposal.py` writes `<stem>.html`
  beside it — one self-contained dark-theme file, no assets, with the workflow map (§4.10) as inline
  SVG: a `mermaid` block rendered by mermaid-cli, or an `svg` block passed through — and `--check`
  fails when the HTML is not a render. The
  pages stay local; `CHANGELOG.md` ships the why, and the closure remains the record.
- **Application.** Only an `accepted` row may be applied, and the closure cites the row ids it landed.
  A row whose metric or value case cannot be stated is `parked`; a page edited after A5 to match what
  happened is a rewrite, not a proposal. If no candidate clears the value gate, do not create a page
  or an A5 change; close/pause through I.8 with the reason and reopen condition. An operator gate
  names the person who passed it: when a harness answers its own question, the run records
  `gate: auto` and the proposal keeps `operator: pending`.

The page is not a second `06-next.md`: the queue is unfiltered candidates, the page the bounded
decision. The instrument reads the page (`proposal_rows`): every accepted row names a proof, a value
case and a metric other than `not measured`. A cycle with no value-positive row is a process pause
through I.8, not a page manufactured to show activity.

### I.11 Elasticity — the bounded probe

A loop that only climbs its own scorecard converges to its first paradigm: it cannot rank what it
cannot see. Keep a hinge.

- **One probe per iteration at most**, marked `probe`: a change this scorecard cannot justify. Two is
  a rewrite without a decision.
- **It buys its own measurement** — the check, probe or metric that would rank it next time, absent
  before it. A probe with `not measured` has no exit.
- **It stays reversible**, names its rollback, weakens no check, reverts alone; a flat measurement
  reverts or parks it, and either outcome is recorded. A probe that cannot fail is not a probe.
- **Rigor does not relax**: gates, scorecard and non-regression apply exactly as to an accepted row.
  A plateau is the signal to spend the probe.

### I.12 Prediction before change

- Before A5, one prediction for the metric the change should move: name, number, tolerance. A change
  that cannot be wrong is not worth an iteration.
- After it, `proposals/LEDGER.md` records the observed value and `hit` (`yes`, `partial`, `no`); a miss
  is a finding in the closure, never a row edited to match the outcome.
- The ledger measures the judgment, the scorecard the artifact; one without the other looks busy.

### I.13 The rules and their instruments

A rule with no instrument is a wish. This is the whole list of hard rules, and for each one the thing
that fails when it is broken — or `judgement`, said out loud.

| rule | instrument |
| --- | --- |
| `one copy` per source | `gate:3` |
| `register first` | `gate:3` |
| `no copy, no number` | `gate:3` |
| `generated files` never hand-edited | `gate:4-7` |
| `append-only payload` | `judgement` |
| `no secrets` | `judgement` |
| `six report fields` | `gate:3` |
| `report target and 8–10 TL;DR bullets` | `check:report_contract_tests` |
| `procedure is the text` | `script:eval_skill.py` |
| `gates before done` | `check:store_map_gates` |
| `A1 has no seed quota` | `check:proposal_value_rules` |
| `value is two-sided (adds and removes)` | `check:value_tradeoff` |
| `home decided by the §5A.1 procedure and wired` | `check:placement_procedure` |
| `API grounded in the pinned source or marked unverified` | `check:source_citation` |
| `a research-sourced change cites its key in the commit and beside the code` | `check:commit_msg` |
| `parallel agents isolate in a worktree and merge back after they finish` | `check:worktree_flow` |
| `a repository you do not own is cloned to the shared directory and read, not written` | `check:upstream_checkout` |
| `the request is routed before the study` | `check:intake_route` |
| `an office document source has a structural copy beside the PDF path` | `check:office_doc` |
| `a brief never self-approves an escalation` | `check:upgrade_brief` |
| `a repository snapshot carries its procedure surface` | `check:repo_snapshot` |
| `a row is executable alone or names its blocker` | `check:row_graph` |
| `a codebase change passes the sourced guardrails` | `check:change_guardrails` |
| `the target's glossary and ADRs are read before a row` | `check:domain_model` |
| `orientation is not evidence` | `check:orientation` |
| `an orphan module is refused` | `check:wiring_proof` |
| `A4 value case or NO_PROPOSAL` | `check:proposal_value_tests`, `judgement` |
| `closure reconciles mandate and outcome` | `check:mandate_sense` |
| `operator gate names a person` | `judgement` |
| `no local-only path; no personal data in a tracked file` | `check:state_override`, `check:no_personal_info` |

`check:NAME` is a scorecard check, `gate:N` one of the seven in `store-map.md` §5, `script:FILE` a
tool under `scripts/`, `judgement` a rule no command settles: the three `judgement` rows are the cost.

### I.14 Use — the consumer run

Every check above reads the text; none runs it. A gate that has judged only the author's seeded copy
has proved it rejects forgeries, not that a consumer can produce a valid artefact. So each batch of
five iterations carries one **rehearsal**: an agent that did not write the change runs the skill on
an object in a sandbox, and gates 3–7 judge the result.

- **Consumer:** a different agent family, or a fresh subagent with a bounded brief, given the
  entrypoint, the stage file, the object and the sandbox, never this iteration's page or notes. What
  it needs and cannot find is a defect of the text. When two copies are visible, the one the brief
  named wins and the record says which version it read.
- **Sandbox:** the object copied under `.agent/tester_harness/runs/<date>_<slug>/`, `ARCHIVE_ROOT`
  pointed there; the real registry untouched, stale generated files left in place on purpose. Gates
  1–2 inspect the repository, not the sandbox; a harness without a jail says so in `sandbox:`.
- **Record:** `<R>/skill_tester_harness/records/<date>_r<n>_<slug>.md`, tracked with the harness, carrying
  `iteration:`, `skill:` (path and `version:`), `consumer:`, `object:`, `sandbox:`, `brief:`,
  `artefacts:`, `gate:` verbatim and `ambiguity:`; `check:consumer_run` fails when the newest record
  is older than five iterations or a field is missing.
- **What it buys:** a new gate enters only after a consumer artefact met it; a batch without a
  rehearsal may not claim above L2. An ambiguity is a defect even when the consumer ends green.

### I.15 Debug, then publish

A failing check is a measurement: reproduce it, state the hypothesis and its instrument, fix the
smallest cause, re-run the same instrument; a fix that does not move the observation is a guess. The
raw failure and the before/after go in the verdict, and a defect a consumer finds becomes a seed in
`06-next.md`, never an edit that hides it. No personal state in a tracked file: local state via `RESEARCH_STATE`.
