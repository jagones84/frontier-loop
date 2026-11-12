# The proposal contract — any target


### 4.1 Name the adapter first

| field | it names |
| --- | --- |
| `target` | the one project that could implement the result |
| `root` | its path |
| `rules` | its own rules or procedure |
| `proposal store` | where it expects proposals |
| `implementation protocol` | how it changes code, config, data or prose |
| `acceptance proof` | the measurement that closes the item |
| `closure store` | where the result and its verdict are recorded |

A codebase with no formal rules uses its `CONTRIBUTING`, plan or issue tracker. A document-only
target's implementation **is** the new version: acceptance is the re-read plus the diff, closure is
that version.

### 4.2 Six rules that make it general

1. A proposal is located change, not a paper summary.
2. One page per topic; a second pass appends a round (new rows, a new ranking, a reconciliation, its
   own date-with-time stamp, decision block and plan path); later evidence that moves the order is a
   round, not a note beside it.
3. The archive owns the method; the target owns the store and the implementation.
4. Novelty is not value: a boring fix that removes a measured cost outranks a new question with no
   measurement.
5. A blank beats a guess: `not verified`, `operator: pending`, `location not found — grep <term>`.
6. A prerequisite cannot be outranked by the row that depends on it.

### 4.3 The row — twelve fields

| field | it must contain |
| --- | --- |
| `title` | an imperative line naming the object that changes, not the paper |
| `status` | `new`, `carried`, `expanded`, `narrowed`, `superseded`, `parked` |
| `subject` | the locator in the artifact's grammar (§4.4); `location not found — grep <term>` otherwise |
| `impact map` | every consumer of each changed object, from a grep of that object |
| `what / why` | the change, and the cost of not doing it, in operator terms |
| `proof` | report section + `S-…` key, a locator, or a measurement; `not verified` otherwise |
| `evidence level` | the level reached and the level targeted, `R0`–`R5` (§4.5) |
| `success metric` | the measurement that counts as success, **with its protocol** — the before number it will be compared against, the `n`, and the noise rule |
| `entropy ledger` | files · symbols · config · API · UI · events · states · branches · dependencies · second truths → `reduces | neutral | adds-low | adds-high` |
| `size / risk` | `S/M/L`, and what can break |
| `depends / blocks` | the ids it needs, and the ids that need it |
| `rollback` | how to undo it, named and testable |

A **second truth** is a value, a lookup or an owner that exists twice and can disagree with itself.

### 4.4 Subject grammar by artifact class

| class | subject | impact map | acceptance |
| --- | --- | --- | --- |
| code | `file:line` + symbol | a grep of the symbol: callers, tests, API, UI, config | a test that fails before and passes after |
| document | heading, page or quoted sentence | every place that restates it | a re-read against the source, plus the diff |
| dataset / schema | `table.column`, row range, schema version | queries, reports, notebooks, exports, dashboards | dry-run migration + counts before/after |
| running system | config key, endpoint, job id | every service, job or alert that reads it | before/after measurement + rollback rehearsal |
| docs site / web | route, template, component | inbound links, navigation, sitemap, snapshot tests | rendered check at two widths + link gate |

A subject that cannot be located turns the row into a research question: back to A2.

### 4.5 Ranking and evidence levels

Rank by `(impact + evidence + reversibility) − (entropy + blast radius + dependencies)`, six axes
shown. **R0** claim with a locator · **R1** reproduced on the target's data · **R2** adapted and
pinned by the class's acceptance · **R3** integrated (artifact updated, check green, docs updated) ·
**R4** validated in use · **R5** observed over time. A proposal may target `R1` or `R3`; `R4`/`R5`
are never claimed before the evidence exists.

**Fidelity:** every source claim the proposal rests on gets `preserved`, `adapted` or `dropped` and
a row id. A sentence with neither a locator nor a disposition is `not verified`.

### 4.6 Standard and full mode

Standard by default: the twelve fields, plus **one line for each `[MUST]` question** of §7A — never
optional, in any mode. **Full** when any row changes a gate, an approval path, a
published contract or a permission boundary; is irreversible or needs a migration; costs more than a
day or spends money; competes with another row; or rests on a paper claim not reproduced here.

Full mode adds the phase order, the remaining questions and the appendices:

| # | phase | leaves |
| --- | --- | --- |
| 0 | source intake | every claim labelled (observed / documented / inferred) with a locator |
| 1 | gap analysis | DONE / PARTIAL / MISSING with a locator or a grep |
| 2 | artifact study | the impact map, the cross-reference sweep, the fit |
| 3 | self-interrogation | the battery (§7A), in Appendix A |
| 4 | ranking | the six-axis table |
| 5 | the page or round | the rows in the target's store |
| 6 | verification checklist | every A-G5 item checked |
| 7 | persist | decision record, traceability, handoff, plan file |

The battery owns its counts and groups (§7A). Every `[MUST]` is answered in one line for **every**
row, standard or full; the others only in full mode. Written, not implied: the row's `Q<n>` lines are
compared to the battery by `check_proposal.py`; a row that cannot answer one is **parked with the
question named**, never sent as "probably fine".

### 4.7 Decision block and checks

```text
operator: <row ids>        # decided: these ids, this round
operator: pending          # decision not taken; A5 may not start
```

`parked` (waiting on a prerequisite) and `operator: pending` (a decision not taken) are two facts.

| id | the page passes when |
| --- | --- |
| P1 | every row has a status, a subject in its class's grammar and an impact map |
| P2 | every row has proof or `not verified`, an evidence level, a metric with a protocol, a rollback, and exactly the 16 `[MUST]` ids (`scripts/check_proposal.py`) |
| P3 | the ranking scores all six axes, prerequisites first |
| P4 | the page or round names its plan file, its `date: YYYY-MM-DD HH:MM`, and its own decision block |
| P5 | no source key is repeated from an earlier round; every `S-…` key a row cites is used |
| P6 | one page per topic: a round was appended, not a second page opened |
