# Self-improvement — the loop on a skill (I)

When the artifact is this procedure, or any skill like it, the A0→A6 cycle runs on the skill itself.
This file owns that loop; the caller's scope owns *why*, and §6/§4 still own every report and
proposal the loop writes.

### I.1 The contract

- **A deterministic scorecard, frozen before the first change.** It measures structure, contract
  completeness, document sync, context cost and duplication; each check names the property it
  proves. Raw output is stored, not summarised. A check may be corrected when it is wrong, and the
  correction is recorded with the old and the new result; no check may be weakened to make a change
  pass.
- **Three changes per iteration**: the product (the skill), the meta-procedure (how the next
  iteration finds and lands improvements), and the measurement (at least one new check the previous
  iteration could not make). Without the third, the loop is linear.
- **A version and a changelog entry per landed iteration.** The scorecard names the version it
  measured.

### I.2 The order

`A0 measure → B0 class baseline → A1 seeds → operator gate → A2/A3 research and report → A4 rows →
A5 change → A6 score, verdict, closure.`

A0 reads the whole procedure (entrypoint and every stage file), runs the scorecard and the skill's
own gates, and records the baseline with locators. B0 asks what a skill of this class must do today.
A2 stores sources like any other research. A5 changes the procedure and its gates in one commit.

### I.3 What the scorecard must contain

| family | a check proves |
| --- | --- |
| structure | front matter, a version, every reference listed and resolvable, every `§` resolving to its file, named scripts and procedures present or optional |
| contracts | report sections, proposal fields, battery counts, stage names, verifier sections |
| sync | the map names every published face; no path that was deleted survives; the rule and the skill agree |
| cost | total procedure lines and each door's minimum read set |
| duplication | long lines and word shingles present in more than one file, against a stated budget |

Metrics are reported beside the checks: procedure lines, question-door and artifact-door minimum
read sets, duplicated long lines and duplicated 8-word shingles. A cost metric that grows without a
contract gain is a finding, not a neutral fact. The instrument is `scripts/eval_skill.py`;
`--probes` adds the drift audit. It is not an eighth gate and replaces none of the seven.

The scorecard also carries **cost ceilings** — procedure lines, each door's minimum read set and the
duplication budget. A ceiling that is crossed is a finding: the next iteration compresses first, or
raises the ceiling in a verdict that says why.

### I.4 Non-regression and drift

- Every check that passed before the change still passes. A regression parks the row; it does not
  ship.
- **Replay the previous iteration's fixtures.** A copy with a removed reference, a broken `§`, a
  stale path, CRLF, or a fact duplicated into a second file must fail the instrument. A
  meaning-preserving edit must not change the score.
- The drift audit is the answer to the co-evolution trap: a skill that only improves against the
  bank it co-evolved with is fragile after the next edit. Measure behaviour under edits, not only at
  the delivered state.

### I.5 Independence, claims, stopping

- The author of a change is never its only verifier: the deterministic command is the first verdict,
  a different agent family the second when one exists. A verdict built on the author's notes is
  invalid (§10).
- A claim of compounding is numeric: same seed, same budget, more defects found or lower context
  cost than the previous iteration. `n=1` deterministic results say so; a variable metric needs
  `n ≥ 5` with its spread.
- **Stop on a plateau:** two consecutive iterations without a metric gain end the loop, and the
  plateau is reported as a finding. More iterations are not more science.

### I.6 What an iteration leaves

In the cycle folder: the files named in §9, plus `verdict-<i>.md` and the raw scorecard files. In
the repository: the change, its version bump, its changelog entry, and the gates green. A closure
with no raw scorecard and no verdict is not closed.

### I.7 Systematicity — the ratchet

Technology compounds because the same human inherits a better tool, not a better brain. The model
does not change between iterations; the artifact does. So the loop is systematic or it is entropy:

- **One iteration, one atomic commit.** Name it `<type>(skill): <effect> (I<n>)`; run the gates
  before it; it must revert alone; no formatting or renaming rides along with behaviour.
- **Officialize a tool before it is relied on.** `.agent/` is scratch; a tool that proves useful
  moves to `scripts/`, is named by the procedure and the README, and a check covers it. A tool that
  exists only in `.agent/` is not part of the skill.
- **Keep the structure.** One fact, one home; stable names; generated files separate from curated
  ones; no orphan file and no second truth.
- **Preserve the gain.** Version, changelog and scorecard move together; a check is never deleted to
  make a change pass; a regression parks the row.
- **One branch per loop**, merged to `main` only when every gate is green; never a force push.

### I.8 The loop does not end — the queue and the pause

- Every A6 writes, beside the closure, `06-next.md`: a ranked queue of open seeds, each with a
  falsifier and a reopen condition, plus the next anchor. The next session starts from
  `HANDOFF.md` and that queue, never from memory.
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
a revised selection mechanism justified by evidence, not a permission to edit. The level is a
checkpoint, not a score: it can fall when the operator takes a decision back, and a rise is a finding
the verdict states.

### I.10 The proposal to itself — generation, representation, application

An iteration that changes the procedure is a proposal with one reader: whoever runs the loop. Write it
before the change and keep it after it lands:

- **Generation.** One page per iteration at `SKILLS/research/proposals/<date>_<i>.md`: a decision
  line, then one row per candidate change with `id`, `status` (`accepted`, `rejected`, `parked`),
  `title`, `subject`, `impact`, `proof`, `metric` with its protocol, `entropy`, `rollback` and
  `falsifier`. A rejected candidate stays on the page, and every falsifier is written before the
  change, never after it.
- **Representation.** The Markdown is canonical; `scripts/render_proposal.py` writes `<stem>.html`
  beside it — self-contained, no assets — and `--check` fails when the HTML is not a render. The pages
  are published with the skill, so a clone keeps the why; the closure remains the implementation
  record.
- **Application.** Only an `accepted` row may be applied, and the closure cites the row ids it landed.
  A row whose metric cannot be stated is `parked`, not accepted. The page is decided before A5;
  editing it afterwards to match what happened is a rewrite, not a proposal.

The page is not a second `06-next.md`: the queue is unfiltered candidates for later, the page is the
bounded decision for this iteration. The instrument reads the page (`proposal_rows`): every accepted
row names a proof and a metric other than `not measured`, and a page with no accepted row fails.

### I.11 Elasticity — the bounded probe

A loop that only climbs its current scorecard converges to the best version of its first paradigm.
The instrument cannot rank a change it cannot see, so a strictly justified loop never tries one — and
the ratchet becomes a cage. Keep a hinge:

- **One probe per iteration at most.** A row with status `probe` is a change the current scorecard
  cannot justify. Two probes in one iteration is not exploration, it is a rewrite without a decision.
- **The probe buys its own measurement.** It must name the check, probe or metric that would rank it
  next time, and that measurement must not exist before the probe. A probe with `not measured` is a
  hypothesis with no exit.
- **It stays reversible.** The row names its rollback, no existing check is weakened, and the commit
  reverts alone. If the new measurement stays flat, the probe is reverted or parked, and either
  outcome is recorded in the closure — a probe that cannot fail is not a probe.
- **Rigor does not relax.** The gates, the scorecard and the non-regression rule apply to a probe
  exactly as to an accepted row. Elasticity is the permission to try; the instrument decides what
  survives.

A plateau is the signal to spend the probe: when two iterations add no metric, the next one may be a
probe rather than another local gain.

### I.12 Prediction before change

A loop that measures only structure cannot tell whether its hypotheses were right.

- Before A5, write one prediction for the metric the change should move: a metric name, a number, a
  tolerance. A change that cannot be wrong is not worth an iteration.
- After the change, the ledger (`SKILLS/research/proposals/LEDGER.md`) records the observed value and
  `hit` (`yes`, `partial`, `no`). A miss is a finding reported in the closure, never a row edited to
  match the outcome.
- The ledger measures the judgment that changed the artifact; the scorecard measures the artifact. A
  loop with one and not the other learns to look busy.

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
| `procedure is the text` | `script:eval_skill.py` |
| `gates before done` | `check:store_map_gates` |

`check:NAME` is a scorecard check, `gate:N` one of the seven in `store-map.md` §5, `script:FILE` a
tool under `scripts/`, and `judgement` a rule no command can settle. The two `judgement` rows are the
honest cost of the procedure: a byte overwritten in the payload and a secret pasted into a report are
seen by a reader, not by a script.
