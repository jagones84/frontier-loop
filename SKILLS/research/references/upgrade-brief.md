# The upgrade brief — handing the loop to an agent inside the target

An operator who delegates several rounds of work on `<T>` does not hand over this procedure: the
target's agent may never read `<R>`. What travels is a **brief** — a self-contained mandate that names
the anchor, the authority, the budget and the stop rule and carries the stages by pointer. It is an
adapter, never a second procedure: where it disagrees with §3–§5A, they win.

### 12.1 When it is the instrument

Multi-round work, the operator away for more than one round, and `<T>` has its own agent and rules
(§4.1). One change needs no brief: run A0→A4 and hand over the accepted rows. A brief schedules A0,
B0 and the value gate; it never replaces them.

### 12.2 Eight fields — missing one is an incomplete brief

| field | it fixes |
| --- | --- |
| mission | the target, the intent in one sentence, the class it is judged against (B0) |
| anchor | `<T>` at a commit or hash, its gate state, the rule files the agent obeys |
| authority | §12.3: decide, record, or escalate |
| loop | A0 → B0 → A1 → gate → A2/A3 → A4 → A5 → A6, by pointer to §3–§5 |
| budget | rounds, the §3.4 intake ceiling, tokens or time, the cost of a raise |
| evidence | where sources, rows and measurements live (the `<R>`/`<T>` split, §9) |
| commit | one per row, `<ID> <effect>`, naming its sources; gates before each |
| stop | the plateau or budget rule (§I.8), the handoff file, the reopen condition |

### 12.3 Decision rights — "never ask" is bounded

Autonomy removes the question, never the approval. Every action sits in exactly one column.

| right | the round may | examples |
| --- | --- | --- |
| act | decide and proceed, recording the decision | A0 study, B0 table, reading a source, a test, a reversible edit behind a flag the target already has |
| record | proceed after the decision is written where a reader finds it | the A1 screen, the A2 log, an A4 page, a commit, a corrected row |
| escalate | stop that row, write the question and the default it would take, continue elsewhere | the A1 gate, a first merge, an irreversible step, a credential, publication, a budget raise |

An agent that cannot ask **parks** the row and states the default it would have taken; it never takes
that decision silently. A run with an open escalation is `partial`, not failed; its closure names the
condition that reopens it.

### 12.4 The seam rule — modular before it is clever

Harmonised means the change belongs to the target's architecture, not that it is large. Before A4
accepts a row, the row answers: (1) which existing extension point does it use — a registry entry,
hook, stage file, table, config key — and why an existing one cannot host it; (2) one seam per row, or
two rows; (3) no new top-level concept for one subject, and no second truth (§4.3); (4) the consumer
and the removal path, or `report-only`/parked; (5) an ADR for a boundary crossing. A row that cannot
answer 1 and 4 is not modular yet.

### 12.5 The scheduler — breadth is bounded, output is not

The batch caps intake, never output: a cycle may land zero and close `NO_PROPOSAL`. One open cycle at a
time (§3.4). Diversify after a landed value-positive row, deepen after a negative or inconclusive one,
and write the reason in `06-next.md`. Stop on a plateau or the budget (§I.8).

### 12.6 Token discipline — read the map, not the corpus

One stage file after the entrypoint (§3). One bounded question per subagent, a bounded answer back. A
compaction checkpoint at a stage boundary (A0→B0, A1→A2, A4→A5), never mid-stage. A long result goes
to a file and is summarised in five lines; never paste a file a locator already names.

### 12.7 The brief, paste-ready

```markdown
# Upgrade brief — <target>, <date>
Mission: <one sentence>. Class: <B0 sentence>. Anchor: <commit/hash>, gate <green|red|absent>.
Rules: <target rule files>. Read: <entrypoint> + <stage files as needed>.
Loop: A0 → B0 → A1 (value screen) → gate → A2/A3 → A4 → A5 → A6.
Authority: act <…>; record <…>; escalate <…>; a parked escalation states its default.
Budget: <rounds> rounds, the §3.4 ceiling, <tokens|time>, one open cycle.
Evidence: sources in <R>/data, rows in <T>'s proposal store, measurement beside the closure.
Commit: one per row, `<ID> <effect>`, naming its sources; gates before each.
Stop: plateau (two rounds, no gain) or budget; write HANDOFF + queue + reopen condition.
Deliver: a proposal (or evidenced NO_PROPOSAL), the closure, and the next anchor.
```

### 12.8 The instrument

`check:upgrade_brief` fails when the file loses the authority table, the seam rule, the scheduler or
the paste-ready block; a probe replaces the §12.3 heading and must fail it. §I.13 names it.
