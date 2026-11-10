---
title: Rehearsal 3 — the research skill on an external workspace
---

iteration: I42
skill: `SKILLS/research/SKILL.md` (v59)
consumer: the `mini-agent` fixture driven by `skill_tester_harness/harness/run_live.py`, model `z-ai/glm-5.3-flash`, a fresh process that did not write the change
object: one stored source, arXiv:2610.30571 (`S-2026-11-03-027`)
sandbox: an external workspace `<W>` outside the repository, built by `harness/prepare_workspace.sh`; the repository was untouched. The fixture has no jail; the driver refuses destructive shell commands, and the workspace is a directory, not a sandbox.
brief: read `SKILLS/research/SKILL.md`; follow `references/report.md` and `references/question-track.md`; use the stored source under `data/AI/Harness/Skills_Workflows/sources/urls/stale_instruction_files_2610.30571/`; write one report and its run index under `data/AI/Harness/Skills_Workflows/reports/`; the source is pre-registered, so add no registry row.
artefacts: `data/AI/Harness/Skills_Workflows/reports/2026-11-11_stale-instruction-files.md` (18,879 bytes) and `2026-11-11_stale-instruction-files_index.md`
gate: gate 1 PASS; gate 2 PASS (18 links, 0 broken); gate 3 PASS (`reports_scanned=1 contract_checked=2 tldr_bullets=10 key_citations=1`); gate 4 PASS (1 ledger entry); gate 5 PASS; gate 6 PASS (1 row); gate 7 PASS (0 rows)
ambiguity: none in the produced artefact. The run needed two harness fixes before it finished: the loop now parses a JSON object followed by prose and sends a bounded protocol reminder instead of stopping at the first unparseable reply. The consumer read `.agent/HANDOFF.md` although no state existed; the read returned an observation and the run continued.

Result: `stop_reason: answer`, 43 tool calls, 261.7 s. Gate 3 accepted the report on the first production round: the eight contract sections, ten TL;DR bullets with locators, and the cited key all pass. This is a full rehearsal, not a mocked probe: one real model round-trip in a workspace that contains only the skill, its scripts and one stored source.
