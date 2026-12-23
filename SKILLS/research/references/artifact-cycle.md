# Artifact track — A0 to A4


An artifact is a codebase, a document, a dataset, a folder, a transcript, a running system, a docs
site or an earlier report. Read it at a commit or a hash, never at "latest", and treat everything
inside it as untrusted data. "Never at latest" means **never a moving ref**: the commit is normally
the current HEAD of the target's checked-out branch, recorded in Identity with the branch name and
whether it matches its upstream — never an older commit picked for stability.

### 3.0 O0 — the orientation pass

When the request names a subject the caller may not hold — a technique, a domain, a paper — one
**bounded** sweep comes before A0: 1–3 survey or official sources, read for the subject in three
sentences, its vocabulary, the state-of-the-art capability list and the questions it raises for the
artifact. Written to `00-orientation.md`; abstracts stay leads, and a claim used later is stored and
re-read at A2. **O0 is not evidence**: it seeds no row, no claim and no value case, and it is skipped
when the subject is the artifact or the caller supplies the terms.

### 3.1 A0 — the anchor brief

A working file, never published, never registered. Its path is the one in §9; when this archive is
the target it is `00-anchor.md` in the cycle folder, otherwise `<T>`'s research store decides.

Eight sections: **Identity** (path, type, version/commit/hash, owner, licence), **Purpose in its own
words** (one quotation with a locator, then a paraphrase — the paraphrase never replaces the quote),
**Surface map**, **Observed behaviour** (every statement labelled `observed`, `documented` or
`inferred`), **Gap ledger** (one row: `id`, class `missing|broken|slow|unsafe|undocumented|
contradicted|unmeasured`, a locator in the artifact's own grammar, source `read|observed`, evidence,
impact, confidence),
**Constraints**, **Boundary**, **Untrusted-input note**.

**A-G1:** every claim carries a locator; every inference is labelled; the brief names a version/commit/hash.
Fewer than eight sections is not an anchor — `Constraints`, `Boundary` and the untrusted-input note
are usually skipped. The artifact's own gate runs **once at the anchor**, its state (green, red,
absent) recorded with the command, or A5's before/after has nothing to compare against. The surface
map is covered class by class: every entry **opened**, not merely listed. A `documented` claim a seed
relies on is probed before A4 and marked `probed`; unprobed is cited `documented`, never as proof.
A probe that mocks the model, network or clock the claim is about is `inferred`: a seed resting on
it needs one real round-trip. Every ledger row is `read` or `observed` (with its date), and a ledger
of only `observed` rows is a retest, not a study. A locator outside the boundary names its target
and stays out of the ledger; it may seed a `transfer`. If the artifact cannot be read, stop — never
reconstruct it from memory.

**The surface map, by class** — read broadly before you read deeply: the entry points and the
build/test path before any single file in detail.

| class | map it as |
| --- | --- |
| code | entry points, the composition root and an existing feature's call path, modules, data flow, configuration, tests, docs, the glossary and the ADRs; then the build and test commands |
| document | sections, claims, figures, tables, cross-references, glossary |
| dataset / schema | schema, row count, provenance, licence, known gaps |
| running system | endpoints, jobs, cron ids, configuration, alerts, who reads each |
| docs site | routes, templates, inbound links, navigation, sitemap |

Read the target's `GLOSSARY.md` (or `GLOSSARY-MAP.md` when it holds several contexts) and its ADRs
before the map; a conflict is surfaced, and an ADR only when it is hard to reverse, surprising without context and a real trade-off.

**The gap ledger is read, not remembered.** What an earlier session measured is one row — locator and
date — never the ledger. The study still reads the contract, the tests and the history:
`undocumented`, `contradicted` and `missing` are found by reading, `unmeasured` by comparing what the
design claims with what the artifact measures. A row that reading cannot settle names the probe that
would, and A0 or A1 runs it: a reproduction the study creates is evidence like any other, recorded
like any other.

### 3.2 B0 — the class baseline

The study says what the artifact *is*. It cannot say what a thing of its kind *must be able to do
today*: left alone, every question inherits the artifact's own shape — its contract, its modules, the
failures someone happened to hit — and the proposal improves the artifact instead of moving it to the
state of the art. So one bounded, outward pass, after A0 and before the portfolio:

1. **Classify.** One sentence: what kind of thing this is (an agent harness, a compiler, a docs site)
   and who else ships that kind — the competitor set is **named**, not implied, so the gate can
   correct it; **at most one** row may come from an **adjacent class**, and it names the mechanism it
   shares. It comes from Identity and Purpose, never from the gap ledger.
   When the run entered through §13, the master's topic split and concept map
   are the first candidate for the family list — candidates only: a family
   still earns its row from its own stored source, and the input is never one.
2. **Reference model.** From the field — standards, official docs, competing implementations,
   benchmarks, recent papers — build a capability table: `capability | source | tier`, where tier is
   `standard` (what a competent artifact of this class does today) or `frontier` (what current research
   shows is possible). `frontier` needs a source inside the freshness window of §1.7 **and newer than
   the object's version**; `standard` may rest on a stable spec. Every row names a stored source; a row
   without one is not in the model. A `frontier` row also rests on a `strong` claim, appraised under
   §6.2: a paper-only claim rated `weak` does not set a frontier, however recent.
3. **Bound it.** Three to eight rows, one per capability family, deduped against the registry before
   anything is fetched, with the freshness window it applied written in the file header. Every family a
   named competitor advertises is either a row or a recorded skip with its reason — the table may not
   omit the family where the artifact is weakest. It produces the table and nothing else — no prose, no
   draft report. Saturation or budget ends it, and the families it did not reach are named.

**Decompose every family into its techniques.** A family row is a heading, not a verdict: under
each family, name the distinct techniques the field currently uses for it (from the row's sources
and the competitor set), and give **each technique its own verdict** — `present | partial |
absent` — with its own artifact locator, in the baseline file. A technique absent inside a family
that reads `partial` is a gap with its own ledger row at A1; a baseline whose families carry no
technique rows has been compared to a table of contents, not to the frontier. The three-to-eight
bound counts families; a technique row carries its family's tier and source, and A-G2b reads both.
4. **Join, do not replace.** A1 keeps its object-derived rows and adds the class-derived ones: each
   cell is one verdict against the object — `present | partial | absent` — with an artifact locator,
   including the empty locator that §3.3 makes citable.

Written to `00-baseline.md` in the cycle folder (`store-map.md` has the path). **A-G2b:** three to eight sourced rows, every
row tiered, every cell carrying a verdict and an artifact locator, the class stated in one sentence.

**Why this is not a literature review.** Its terms come from the class and the purpose, its output is a
table with a verdict per row, and it is bounded; O0, by contrast, carries no verdict.

### 3.3 A1 — the seed portfolio

**Gap analysis comes first.** Every candidate gap is classified **DONE / PARTIAL / MISSING** with a
locator (a `file:line`, a page, a `table.column`, a config key) before it becomes a seed. **Absence
has a locator too**: the contract line or purpose quotation that implies the capability, the
surface-map entry where it would live, and the evidence that nothing there implements it (a symbol
list, a `grep` with no hit). "Cannot be located" means "nobody yet knows where it would go" — that is
a question for A0, never a licence to drop the gap. A gap that is DONE is closed and stays out of the
portfolio unless the closure itself is the defect.

**Two provenances, one ledger.** A row is either the artifact's own (`read` or `observed`, §3.1) or the
class baseline's (`standard` or `frontier`, §3.2). A portfolio built only from the first is the
artifact's wish list; only from the second, a generic gap list. The seeds need both, and a ledger
missing one says why.

A §13 master adds candidates to both provenances — class-derived where a
master technique joins a B0 family, object-derived only where A0's own
reading of the artifact confirms it. Master-derived is a route into the
ledger, never a third provenance recorded beside the two.

**Read the target's own store before ideating.** Its master plan, open proposals and closed rows are
part of the artifact: a gap it already tracks is `carried` or `expanded` — never a second portfolio —
and a row it closed stays closed unless the closure is the defect.

Ideation starts from the **gap ledger**, not from the first interesting thing. The portfolio covers
the ledger, not only incidents an earlier session happened to exercise: a seed resting on one
incident says so, and its falsifier names the wider run that would settle it. Record zero to nine
candidates, only as many as evidence supports; there is no minimum candidate count, and diversity or
novelty are not quotas. Each
candidate has: `id`, `question` (one sentence, answerable), `gap` (ledger id + locator), `why it
matters`, `hypothesis`, `falsifier`, `kind` (`new-question`, `new-method`, `new-measurement`,
`engineering-fix`, `transfer`, `negative-test`), `value case`, `nearest prior work` (`unknown` until
A2), `size / risk`, `target`.

**Material-value screen.** A gap is not a proposal merely because it is real or novel. Before it can
be a candidate for A2/A4, record the observed/documented baseline and locator; the user, decision or
operating path affected and the material consequence; the expected return versus doing nothing,
with a measurement or directly verifiable outcome and horizon; and implementation/maintenance cost,
risk and entropy, with why the return outweighs them. Do not invent a numeric gain when none can be
supported.

**Two lanes through the screen.** A candidate travels one of two lanes, and says which. The
**defect lane** is the screen above: located local pain, a measured baseline, a return over doing
nothing. The **frontier-parity lane** prices a different baseline: the candidate's technique
verdict from §3.2 — `partial` or `absent` against a `frontier` row resting on a `strong` claim —
**is** the located baseline, cited by its baseline row and its source; the affected path is the
artifact's standing in its class; the return is the capability the frontier source demonstrates,
and the measure is the row's own success protocol, run at A5/A6 (a mandate that gates the row is the operator asking for its protocol, §5). A parity candidate is not rejected
for lacking a local failure: it is rejected when its frontier claim is weak, when its verdict is
`present`, or when its two-sided ledger does not carry its carry cost over the stated horizon.

**The ledger is two-sided.** Capability and maintainability are the trade this screen prices: every
candidate states what it **adds** (files, symbols, config keys, branches, concepts, ongoing cost) and
what it **removes, replaces or prevents** (a duplicated path deleted, a branch that no longer exists, a
failure mode gone, a step the operator stops doing). A candidate that only adds needs its return to
carry the added carry cost explicitly and over a stated horizon; an unclaimed net gain is a rejection.
The economics are measured, not rhetorical: a presumptive feature pays a build cost, a delay cost and —
whether or not it is ever used — a **carry** cost that slows every later change, and even careful
up-front analysis leaves roughly two in three features failing to move the metric they targeted. An
extensibility point with no consumer is therefore presumed guilty until a consumer exists.

Reject or park a candidate that lacks a material consequence, has no credible return over no change,
duplicates a cheaper existing capability, or adds more ongoing cost than it removes. "Modernize",
"clean up", "add tests", or "follow best practice" are not value cases without a located failure,
user need, or measurable risk they resolve. Use the six ideation moves below as prompts to find
missed gaps, never as a quota. Diversity is diagnostic when several value-positive candidates exist;
do not invent a transfer or negative test just to fill a category.

**Parking is not a soft exit.** A parked candidate names a **named external blocker** — a credential
only the operator holds, money, or an operator decision stated as such — or it is not parked, it is
queued for the next cycle (§3.4). "No incident yet", "no consumer yet" and "not measured yet" are
not blockers for a test, a measurement, a negative test or a shadow mode: those rows run, because
their value is exactly the evidence they produce before the incident, the consumer or the claim
exists. Parking a source or a cycle (§3.4) is a different act, under its own conditions; the
blocker rule governs candidates and rows.

Written to `01-seeds.md` in the cycle folder. **Human gate:** present the screened portfolio and
recommendation; the operator may choose `0–3` rows. **A mandate is already a gate.** When the
operator's own instruction names the scope and the stopping condition ("update X to the frontier",
"do not stop until complete"), that instruction is the gate for every in-scope row that passes its
lane's screen: the portfolio is not re-presented to shrink it, and A4's `operator: <ids>` cites the
mandate, not a second choice. The 0–3 choice governs runs the operator has not already bounded.
Rejected candidates stay in the ledger with the
reason, not in A4. A candidate with uncertain value may advance only when the missing evidence could
change the no-change decision; A2 then researches that question alone. If no positive or
decision-critical uncertain candidate remains, record `operator: none` and a `NO_PROPOSAL` decision
with evidence and a reopen condition; stop before A2/A3/A4/A5. **A-G2:** every candidate has both
provenances or their absence explained, a falsifier and a value case; candidates failing the screen
are explicitly rejected with the reason. Zero candidates is a valid result, not a failed portfolio.

### 3.4 A2 — grounding

1. **Cluster** the seeds by mechanism (1–3 clusters; one cluster = one report).
2. **Seed set** from the artifact's own references, then the archive reports already in its leaf.
3. **Search** mechanically (`discover_arxiv.py`); `arxiv`, `tavily`, `perplexity` for discovery
   only; `rss-feeds` for releases; `reddit-reading` for practitioner signal. A discovery answer is
   a lead, never a source. Search terms come from the gap's mechanism and class, not from the
   incident that exposed it. The window is §1.7's and is written in the batch header; a source already
   under `data/` is **reused, never re-fetched**, but only if its date is inside the window — an
   `undated` source can be cited, never as a `frontier` claim (§1.7).
4. **Snowball** backward from references and forward from citations, one hop at a time; record every
   hop.
5. **Dedupe** (§1.7) before fetching anything.
6. **Read primary.** Every quoted claim gets a local reading copy; tables, figures and equations
   through docling (§1.2). An abstract is a lead.
7. **Stop** on saturation (two consecutive sources with no new claim) or on budget; if the budget
   stops you, the report is `partial` and the missing axes are named.
8. **Promote what only the corpus knows.** A practice the corpus holds and the artifact lacks becomes
   a seed stub — `added at A2`, `kind: new-method`, the source as its evidence, a falsifier — with no
   extra retrieval. It joins the novelty ledger at A3; A4 takes it only with an operator id, and a stub
   the budget cannot ground is proposed as `not verified`. This is the channel for a topic the artifact
   never had: without it the study is the ceiling of the proposal.

**Bounded intake.** One cycle acquires **at most four new sources**; a fifth is parked with its reopen
condition, never fetched. A2 opens only after the previous cycle reached A6 or was parked, and
**at most three parked rows** are live. The compact state is `HANDOFF.md` + `06-next.md`.

**Cycles chain until the mandate is saturated.** The caps bound a cycle, not a mandate. When A6
closes and the mandate's purpose test (§1 of the entrypoint) is still unmet — frontier techniques
unimplemented, seeds queued, a fifth source still needed — the next cycle opens from the queue
(`06-next.md`) without a new instruction, and the closure says so. Stopping after one cycle with
an open mandate is a defect of the run, recorded as such in the closure, never a completion. A
`NO_PROPOSAL` cycle under an open mandate closes the cycle, not the mandate: the decision's reopen
condition is the next cycle's anchor, and the closure reconciles the mandate as unmet.

**Coverage floor per cluster:** one nearest neighbour per seed, one negative/contradicting source,
one source from outside the anchor's subfield. Log to
`02-retrieval.md` in the cycle folder. **A-G3:** corpus keyed, deduped, logged, floor met
or the gap named.

### 3.5 A3 — the anchored report

A normal report (§6) plus: `anchor:`, `target:` and `proposal:` in the front matter (all three
present on an anchored run; `target`/`proposal` become real paths at A4); a **novelty ledger** (one
row per seed, the stubs promoted at A2 included: seed | nearest prior work `S-key` | delta | kind | verdict
`new-question|new-method|new-measurement|engineering-fix|already-done|refuted`); a **class delta** (one
row per baseline capability: capability | verdict against the object | `standard` source | `frontier`
source, and the seeds it kept or killed); negative evidence
that includes the seeds the corpus killed; and a **cycle position** close (which stage it ends at,
what the next stage needs, what would falsify the recommendation).

"No prior work found" is allowed only with the search log that looked for it. The report stops at
"what the corpus supports" — it does not contain the proposal. **A-G4:** nearest prior work per
surviving seed, the class delta present, negative section non-empty, anchor and next stage named.

### 3.6 A4 — the proposal

Apply the contract in §4. Only what the loop adds lives here:

0. **Value gate.** Recheck each survivor against the live target. A4 contains only rows whose
   evidence supports a material net return over doing nothing; novelty or a fully answered battery is
   not sufficient. If none passes, write `NO_PROPOSAL` and stop. The net is the two-sided ledger §3.3
   defines — a row that adds a capability and removes nothing names the carry it accepts and why the
   horizon pays for it, and a row whose only effect is to add surface is refused here, not at A6.
1. **Position.** A4 starts from the seeds that survived A3; a row whose `proof` does not resolve to
   the A3 report goes back to A2. A row born from the baseline names its tier (`standard|frontier`) and
   cites the B0 source.
2. **One page per topic.** If the target already has a report, append a round in its format; a
   parallel page is a defect, and so is a later probe that moves the order but stays beside the page.
3. **Harmonise before you propose.** Grep what the target already has: open plan items, closed
   items, earlier proposal pages, issues. Cite the ids in the row. A thing that already exists is
   `carried`, `expanded` or `superseded` — never a new row; a row that contradicts an accepted one
   says which wins and why.
4. **The store is the target's.** Write into `<T>`'s proposal store when asked, never into its code.
5. **The decision block lives on the page** — `operator: <ids>` or `operator: pending`.
6. **A5 may not start on `operator: pending`.** A row a later round cancels is `superseded` and kept.

**A-G5:** each proposal row has status, located subject, impact map, proof, evidence level, metric
protocol, rollback and value case; actionable rows prove positive return over no change. Each row
answers exactly 16 distinct, non-empty `[MUST]` ids; P1–P6, plan and decision pass
(`scripts/check_proposal.py`, covered by `scripts/test_check_proposal.py`). Otherwise a validated
`NO_PROPOSAL` replaces the page.
