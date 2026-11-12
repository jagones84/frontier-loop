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
- **success metric + protocol**: | **entropy ledger**: → reduces | neutral | adds-low | adds-high
- **size / risk**: | **depends / blocks**: | **rollback**:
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
