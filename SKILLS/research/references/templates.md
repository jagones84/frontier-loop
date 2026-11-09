# Templates

Filled examples of every generated archive file — report, run index, `_SOURCES.md`, `_INDEX.tsv`,
`url.txt`, `index.json`, `MANIFEST.tsv`, `CYCLES.tsv` — may ship beside this procedure under
`template/data-example/`; when they do, read them instead of reconstructing a format.

**Proposal page header**

```markdown
Topic: <the question this page answers>
Anchor: <path to the brief>
Target: <root>
Plan: <path to the plan that executes the accepted rows>
operator: <accepted ids> | operator: pending
```

**Row block**

```markdown
### <id> · <imperative title: the object that changes, not the paper>
- **status**: new | carried | expanded | narrowed | superseded | parked
- **subject**: <locator in the artifact's grammar>; or "location not found — grep <term>"
- **impact map**: <every consumer, from a grep of the changed object>
- **what / why**: <the change> — <the cost of not doing it, in operator terms>
- **proof**: <report section + S-key | locator | measurement | not verified>
- **evidence level**: R<current> → R<target>
- **success metric + protocol**: <the measurement, and how it is taken>
- **entropy ledger**: files 0 · symbols 0 · config 0 · API 0 · UI 0 · events 0 · states 0 ·
  branches 0 · deps 0 · second truths 0 → reduces | neutral | adds-low | adds-high
- **size / risk**: S | M | L — <what can break>
- **depends / blocks**: <ids or none>
- **rollback**: <named revert, flag, checkpoint or migration-down>
```

**Ranking table**

| rank | id | title | impact | evidence | reversible | entropy | blast | depends | total | why this position |
|---|---|---|---|---|---|---|---|---|---|---|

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
Date / commit: <filled at execution>
```
