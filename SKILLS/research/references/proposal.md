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
4. Novelty is not value: a boring fix that removes a measured cost outranks a new question with no measurement.
5. A blank beats a guess: `not verified`, `operator: pending`, `location not found — grep <term>`.
6. A prerequisite cannot be outranked by the row that depends on it.

### 4.3 The row — thirteen fields

| field | it must contain |
| --- | --- |
| `title` | an imperative line naming the object that changes, not the paper |
| `status` | `new`, `carried`, `expanded`, `narrowed`, `superseded`, `parked` |
| `subject` | the locator in the artifact's grammar (§4.4); `location not found — grep <term>` otherwise |
| `impact map` | every consumer of each changed object, from a grep of that object; the entry point that must reach it, the registration and config it needs, and the command that proves the edge |
| `what / why` | the change, and the cost of not doing it, in operator terms |
| `value case` | `baseline` with locator; affected user/decision; expected return versus no change and its horizon; costs/risks; `net decision: positive | uncertain | negative` |
| `proof` | report section + `S-…` key, a locator, or a measurement; `not verified` otherwise |
| `evidence level` | the level reached and the level targeted, `R0`–`R5` (§4.5) |
| `success metric` | the measurement that counts as success, **with its protocol** — the before number it will be compared against, the `n`, and the noise rule |
| `entropy ledger` | files · symbols · config · API · UI · events · states · branches · dependencies · second truths → `reduces | neutral | adds-low | adds-high` |
| `size / risk` | `S/M/L`, and what can break |
| `depends / blocks` | the ids it needs, and the ids that need it — an execution graph, worked from the frontier (§5E) |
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

Standard by default: the thirteen fields, plus **one line for each `[MUST]` question** of §7A —
never optional, in any mode. **Full** when any row changes a gate, an approval path, a
published contract or a permission boundary; is irreversible or needs a migration; costs more than
a day or spends money; competes with another row; or rests on a paper claim not reproduced here.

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

The battery owns its counts and groups (§7A). Every row, standard or full, has exactly one
non-empty line for each `[MUST]`; the others are answered only in full mode. Written, not implied:
`check_proposal.py` compares the distinct `Q<n>` ids with the battery; a row that cannot answer one
is **parked with the question named**, never sent as "probably fine".

### 4.7 Decision block and checks

```text
operator: <row ids>        # decided: these ids, this round
operator: pending          # decision not taken; A5 may not start
```

`parked` (waiting on a prerequisite) and `operator: pending` (a decision not taken) are two facts.

| id | the page passes when |
| --- | --- |
| P1 | every row has a status, a subject in its class's grammar, an impact map and a structured value case |
| P2 | every row has proof, an evidence level, a metric with a protocol, a rollback, and exactly 16 distinct, non-empty `[MUST]` answers (`scripts/check_proposal.py`) |
| P3 | the ranking scores all six axes, prerequisites first |
| P4 | the page or round names its plan file, its `date: YYYY-MM-DD HH:MM`, and its own decision block |
| P5 | no source key is repeated from an earlier round; every `S-…` key a row cites is used |
| P6 | one page per topic: a round was appended, not a second page opened |

### 4.8 The material-value gate

Before A4, compare each surviving row with **doing nothing**. Its value case names a located
baseline, who or what is affected, a measurable or directly verifiable return and horizon, the
implementation/maintenance cost and risks, and why the expected return is material and exceeds
them. Numbers are used only when evidence supports them; a concrete observable acceptance condition
is valid when a number would be fabricated. Name when the outcome is expected (for example, within
one run or by the next release); a result without a horizon is incomplete.

**The gate has two lanes** (§3.3 names them; this section prices them). A defect-lane row carries
the located local baseline above. A **frontier-parity** row carries a different located baseline:
its technique verdict (`partial | absent`, §3.2) against a frontier source whose claim is `strong`,
cited by row and key; its `return vs no-change` is the demonstrated capability, its horizon the
release or run by which the row's protocol measures it, and its acceptance is that protocol — a
measurement the row itself runs, not a local failure it waits for. Novelty alone is still not a
value case: the parity row passes on the source's evidence plus its own protocol, or not at all. A
row may be parked only on a **named external blocker** — a credential, money, an operator
decision — and the disposition says which; "no incident yet" and "no consumer yet" do not park a
test, a measurement, a negative test or a shadow-mode row.

Do not propose generic modernization, cleanup, extra tests, a new framework, or "best practice"
adoption on its own. It qualifies only when it closes a located problem, protects an identified
consumer from a material risk, or removes a demonstrated cost. A paper's novelty, a class baseline's
frontier tier, or a full set of `[MUST]` answers is not itself a value case.

**The value is a trade, and both sides are written.** Capability is bought with maintainability: a
row that only adds carries the burden of proof over a stated horizon, and one whose only effect is
more surface is not a row. The ledger is §3.3's and applies here unchanged: a presumptive capability
pays a build, a delay and a carry cost whether or not it is ever used.

Each A4 row carries:

- `baseline`: current behavior and a `file:line`, test, page, or measurement locator;
- `affected`: the named user, decision, or operating path and its consequence;
- `return vs no-change`: the expected change, its observable acceptance and horizon;
- `cost/risk`: implementation and ongoing cost, risk and entropy;
- `net decision`: `positive`, `uncertain`, or `negative`.

Rows presented for implementation must say `net decision: positive`. An uncertain row may be
researched only when the missing evidence could change that decision; otherwise park or reject it.
The validator enforces these fields, a locator and horizon, and rejects empty or placeholder cases;
the operator judges whether the benefit is genuinely material.

**A row that proposes a paper answers the long-term-value assessment.** When the change is adopting a
paper's method, model, baseline or approach — the `title` names the object that changes, but what is
being proposed is the paper — its value case is produced by answering this prompt, verbatim:

> Evaluate whether the subject in question provides sustainable, long-term value. Conduct a
> comprehensive analysis of its long-term viability, scalability, durability, cost-effectiveness,
> maintenance requirements, adaptability to future changes, and potential return on investment over an
> extended time horizon. Assess potential risks, benefits, and trade-offs associated with long-term
> use, and provide a structured assessment of its long-term value proposition.

The answer is structured and locator-backed — viability, scalability, durability, cost-effectiveness,
maintenance, adaptability, return over the horizon, and the risks, benefits and trade-offs — and it
fills the `value case` fields above rather than replacing them. Restating the paper's abstract is not
an answer, and the paper's novelty is still not a value case.

**No proposal is a valid result.** If no candidate has a plausible, material benefit after the
approved value investigation, do not create an A4 proposal page and do not proceed to A5. Write a
`NO_PROPOSAL` decision note in the target's research store with the scope, number of candidates
screened, evidence/locators, why each failed the value gate, `accepted_rows: 0`, and a concrete
condition that would reopen the review. `check_proposal.py` validates this form separately. A blank
proposal page, an empty list with no evidence, or a row added to satisfy a quota is not a
`NO_PROPOSAL` decision.

### 4.9 Closure — the page is a record, not a wish list

Operator: *"not leave proposal not updated"* (2026-11-15). A page is the record of a decision; when
its work lands, the page changes in the **same** change, so a reader can tell what is built from the
page alone. The archive owns this rule; the target owns the store and the marker's form.

1. **When a row's work lands**, the row gains a **resolution** — `applied: <commit> · <acceptance
   proof>` — and its `status` leaves `new`; the decision block moves off `operator: pending`. A `new`
   row or a `pending` block standing against code that exists is a **defect**: audit the page against
   the target's tree before trusting its block.
2. **What did not land is recorded, with why.** Every actionable row that was **not** applied carries
   one disposition: `not applied — <reason>` (out of scope, a prerequisite missing, the value gate
   failed, …), `rejected — <reason>`, `superseded by <id>`, or `parked — <reopen condition>`. The
   disposition is never blank; a row whose outcome is genuinely unknown is a doubt to settle, not a
   blank (§4.2 rule 5).
3. **Append, never rewrite.** The resolution is an addition. The row's original decision text — title,
   `subject`, `what / why`, evidence — is not edited to match what was implemented; the drift an
   implementation finds lives in the closure ([`implementation.md`](implementation.md), §5). The page
   keeps what was decided; the resolution records what the decision became.
4. **A finished page is kept and marked obsolete, never deleted.** When the topic closes — its rows
   shipped, were rejected, the problem was solved another way, or the target was removed — the page is
   marked in the target's form (an HTML notice naming *what happened instead / when / what to read
   instead*, a Markdown banner, the index row, `_obsolete` before the extension when the store uses
   filenames). A reopen condition may point at it: a dead proposal is the record of what was
   considered and why it closed.
5. **A status-only correction is a docs-only change** — exempt from the target's restart or build
   gate; say so instead of pretending otherwise.

The A4 checks P1–P6 validate the page's shape when it is written; this section governs the page from
A5 on, checked against the target's tree and the backing closure note (§5).

### 4.10 The workflow map — the page shows the flow, it does not only tell it

Operator: *"do schemas with arrows and box very detailed for the workflow foreseen to have a map of
the wanted workflow to be implemented"* (2026-11-15). Rows are read one at a time and leave the reader
to assemble the result; the map assembles it. The prose stays a summary; the diagram is the artefact.

1. **A page with an actionable row carries one workflow map** — a box-and-arrow diagram of the
   workflow as it will stand **after** the accepted rows land: the stages, the object each stage reads
   and writes, the decisions, and what travels along every edge. A round that changes nothing draws no
   flow it does not create, and says so in one line instead (§4.2 rule 5).
2. **Detailed to the level a builder implements from it.** A box names the object it is — file, config
   key, endpoint, job, store, table — with its locator; an arrow names what travels (a value, a
   record, a trigger, a failure) or the condition it branches on; a decision box names the test that
   selects its branch. A box no row changes is still drawn, dimmed, so the border of the change is
   visible; a box no row touches is left out. An arrow with no source box, a box with no locator, or
   an edge whose condition no row states is an incompleteness to settle before A5.
3. **The flow foreseen, not the current one** — not an as-is diagram and not a copy of the target's
   own. A parked or rejected row keeps its box, marked as such; the gap between what is drawn and
   what the target can build is what makes an unimplementable row visible before A5.
4. **Authored in the Markdown, beside the rows it describes.** The Markdown is canonical (§I.10).
   Preferred: a **`mermaid`** fenced block — `flowchart TD|LR` or `sequenceDiagram`, one `subgraph` per
   layer, every node naming its object and every edge its label — converted to inline SVG by
   `scripts/render_proposal.py` with mermaid-cli, so the page stays one file (no script, no network) and
   `--check` still proves the render. `MERMAID_PUPPETEER_CONFIG` picks the browser on a headless host; a
   machine without `mmdc`/`npx` prints `SKIP mermaid` on check and refuses to render the page.

   ````markdown
   ```mermaid <caption shown under the figure>
   flowchart LR
     A[source · S-key] -->|acquired via| B[(storage §1)]
     B -->|cited by| C[report]
   ```
   ````

   An inline-SVG block (`svg`) stays for a map Mermaid cannot express; it passes through verbatim and
   is styled dark (`.box`, `.box-yes`, `.box-no`, `.box-dec`, `.lbl`, `.sub`, `.edge`). A second
   diagram — each row mapped onto the objects it touches — is welcome when it earns its space, and
   never replaces the workflow map.

The A4 checks P1–P6 judge the page's shape; the map is judged by a reader who has to implement from it
alone, which is the test P1's impact map cannot give.
