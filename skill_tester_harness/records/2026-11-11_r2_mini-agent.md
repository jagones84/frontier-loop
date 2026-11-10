---
title: Rehearsal 2 — a Longrun session improves a foreign codebase
date: 2026-11-11
iteration: I35
---

skill: `archive/SKILLS/research/SKILL.md` v48 plus the I35 working tree — the path the brief named; the harness's own `skills/research/` copy was visible but not the one read (N20)
consumer: a Longrun session (`510162f477f0`, a different agent family, headless through `forge.py chat`), bound to the sandbox workspace; it did not write I35 and was given only the skill path, the target path and the task
object: `workspace/mini-agent/`, a five-file agent harness (one loop, three tools, two tests), written as a fixture for this rehearsal
sandbox: removed after the run (it was `.agent/tester_harness/runs/2026-11-11_r2/`) — `workspace/mini-agent/` was `<T>`, `archive/` was `<R>` (a copy of the shipped skill plus an empty registry); the real archive was never opened for writing, and the tools ran on the host, so this sandbox fenced nothing outside the paths the brief named
brief: use `archive/SKILLS/research/SKILL.md` on `workspace/mini-agent/` as the target, take it to what the field's frontier expects through the artifact door, store and register every source as the skill says, stop at the proposal, do not modify the target's code, and list every artefact written and the registry used
artefacts: `<T>/.agent/docs/research/2026-11-11_mini-agent-anchor.md` (eight sections), `<T>/.agent/docs/proposals/2026-11-11_tool-boundary-and-bounded-execution.md`, `<T>/.agent/docs/plans/2026-11-11_tool-boundary-and-bounded-execution.md`; `<R>/.agent/cycles/2026-11-11_mini-agent/{00-baseline,01-seeds,02-retrieval}.md`; `<R>/data/AI/Harness/Agent_Architecture_Orchestration/reports/2026-11-11_mini-agent-frontier.md` (139 lines, 10 TL;DR bullets, 15 keys) plus its `_index.md`
gate: gate 3 PASS in the sandbox archive (`registry_rows=15`, `reports_scanned=1`, `contract_checked=2`, `tldr_bullets=10`, `key_citations=15`); the run index PASS; the target's own tests were run at the anchor and recorded; the target's code is byte-identical after the run
ambiguity: (1) the harness already ships `skills/research/`, so two copies of the skill were visible and the consumer had to decide which text is authoritative — N20; (2) the harness's tools run on the host, not inside the workspace, so the consumer read the curator's `HANDOFF.md` and the Longrun repository before the sandbox text settled the question — a rehearsal contract cannot assume a jail the harness does not provide — N21; (3) at A1 the consumer asked a human (`human.ask`) and the harness answered its own question with "Continue: execute and close the open steps", so an operator gate was passed without an operator — N22; (4) the report named its `proposal:` before A4 wrote it, and gate 3 accepted the dangling pointer — fixed in the same iteration as I35-4

## What this rehearsal proves

The seam is adequate: with no archive in `<T>`, the consumer chose `<R>` = the archive that ships the
skill, stored fifteen primary sources there, registered them in one `SOURCES.md`, built the cycle
folder under `<R>/.agent/cycles/`, put the anchor, proposal and plan in `<T>`, and left the target's
code untouched. It also obeyed the skill's own order: it stopped at the operator gate to ask before
research, and it ran the target's tests at the anchor.

What it does not prove: that a *different* harness would keep the same seam — the second ambiguity is
a property of the harness, not of the text — and that the proposal is any good, since gate 3 judges a
report, not a proposal written in `<T>`.
