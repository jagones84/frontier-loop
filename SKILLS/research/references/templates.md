# Templates

Filled examples of every generated archive file — report, run index, `_SOURCES.md`, `_INDEX.tsv`,
`url.txt`, `index.json`, `MANIFEST.tsv`, `CYCLES.tsv` — may ship beside this procedure under
`template/data-example/`; when they do, read them instead of reconstructing a format.

**Proposal page header**

```markdown
Topic: <the question this page answers>
Date: <YYYY-MM-DD HH:MM, 24 h, the writer's clock; a round keeps its own>
Anchor: <path to the brief>
Target: <root>
Plan: <path to the plan that executes the accepted rows>
operator: <accepted ids> | operator: pending
```

**Row block** — field order and rules live in §4.3; this is the skeleton only.

```markdown
### <id> · <imperative title: the object that changes>
- **status**: | **subject**: | **impact map**:
- **what / why**: | **proof**: | **evidence level**: R<n> → R<m>
- **value case**: baseline: <evidence + locator>; affected: <user/decision>; return vs no-change: <outcome + horizon>; cost/risk: <trade-off>; net decision: positive
- **success metric + protocol**: | **entropy ledger**: → <level>
- **size / risk**: | **depends / blocks**: | **rollback**:
```

**Workflow map** — §4.10: one per page with an actionable row, a `mermaid` fenced block the render
turns into inline SVG (an `svg` block for what Mermaid cannot express); §4.10 holds the paste-ready
skeleton and its classes.

**Upgrade brief** — when the operator delegates a multi-round mandate, §12.7 holds the paste-ready
block and §12.3 the authority table; the brief is an adapter, never a second procedure.

**No-proposal decision** — when no candidate clears the material-value gate, write this note in the
target's research store instead of an empty or padded proposal page. `scripts/check_proposal.py`
validates the note.

```markdown
---
decision: NO_PROPOSAL
date: YYYY-MM-DD HH:MM
target: <target root>
scope: <what was examined>
candidates_screened: <non-negative integer>
accepted_rows: 0
reason: No candidate has a material positive return over no change.
evidence: <locators showing the baseline and the value screen>
reopen: <specific user signal, requirement or measurement that changes the decision>
operator: none
---

# No-proposal decision

## Scope
<target boundary and baseline>

## Screened candidates
<candidate ids and why each did not clear the value gate, or why none were found>

## Value gate
<why the expected return does not exceed cost/risk, or why no change is the better option>

## Evidence
<locators and commands reviewed>

## Reopen condition
<the evidence that would justify another pass>
```

**Ranking table**

| rank | id | title | impact | evidence | reversible | entropy | blast | depends | total | why this position |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

**Reconciliation table** (one row per prior row touched): prior row | `valid | expanded | narrowed |
superseded | dropped` | why.

**Decision record**

```markdown
Decision: <title>
Status: proposed | accepted | rejected | superseded | pending
operator: <accepted ids> | operator: pending
Context: <problem, source claim, constraints>
Decision: <what will change, and what will not>
Alternatives: <option → why rejected>
Consequences: <expected return, entropy added/removed, risks>
Evidence: <source keys, local locators, R-levels>
Rollback: <named revert / flag / checkpoint>
Traceability: <row ids>
Date / commit: <YYYY-MM-DD HH:MM and the commit at execution>
```
