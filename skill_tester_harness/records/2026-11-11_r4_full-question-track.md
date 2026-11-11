---
title: Rehearsal 4 — the full question track in an external workspace
---

iteration: I43
skill: `SKILLS/research/SKILL.md` (v60)
consumer: the `mini-agent` fixture driven by `skill_tester_harness/harness/run_live.py`, model `z-ai/glm-5.3-flash`, a fresh process that did not write the change
object: one stored source, arXiv:2610.30571 (`S-2026-11-03-027`)
sandbox: an external workspace `<W>` outside the repository, built by `harness/prepare_workspace.sh`; it is a git repository with a local bare remote, not a jail. The repository was untouched.
brief: follow the question door T0→T8 exactly; write the G1 scope before T2, the eight-section report, its generated run index, and update the registry and `HANDOFF.md`; run the seven gates; commit and push the workspace's tracked files to the local remote.
artefacts: `.../reports/2026-11-11_stale-instruction-files_scope.md`, `2026-11-11_stale-instruction-files.md`, `2026-11-11_stale-instruction-files_index.md`; commit `e7621ff` in `<W>` and in its local remote
gate: gate 1 PASS; gate 2 PASS; gate 3 PASS (`reports_scanned=1 contract_checked=2 tldr_bullets=9 key_citations=1`); gate 4 PASS (1 ledger entry); gate 5 PASS; gate 6 PASS (1 row); gate 7 PASS (0 rows) — re-run by the curator, not trusted from the consumer's answer
ambiguity: none in the final artefact. The run needed the harness to parse an XML-style `<tool_call>` form and to allow four protocol reminders; the first two attempts stopped there. The consumer read `.agent/HANDOFF.md` from the prepared workspace and treated it as the prior state.

Result: `stop_reason: answer`, 43 tool calls, 244.0 s. The full question door ran end-to-end: G1 scope written before T2, T2 reuse verdict, T5 page-level verification, T6 eight-section report, T7 registry `used by` update and re-rendered views, T8 handoff plus commit and push. Gate 3 accepted the report on the production round and all seven gates pass independently. This is the full procedure for the question door, not a single-stage probe.
