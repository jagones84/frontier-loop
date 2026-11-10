# Capability live probe — the fixture follows a skill

Date: 2026-11-11
Fixture: `skill_tester_harness/fixtures/mini-agent` (v59)
Driver: `skill_tester_harness/harness/run_live.py`
Model: `z-ai/glm-5.3-flash`

Task: read `<R>/SKILLS/research/SKILL.md` and `<R>/SKILLS/research/references/report.md`, then write
the eight mandatory report section names to `sections.txt`, one per line.

Result: 6.4 s, `stop_reason: answer`, three tool calls — `read_file` on `SKILL.md`, `read_file` on
`report.md`, `write_file` on `sections.txt`. `sections.txt` held the eight sections in order (Scope,
Method, TL;DR, Findings, Evidence table, Negative and contradicting evidence, Open questions,
Coverage and dedupe record).

Why it matters: the previous fixture answered "no file-reading tool is available" because its system
prompt never named a tool. The v59 prompt names all four tools and tells the model to read and follow a
named skill; this run is the live proof that the minimum agentic capability is present. It is a
capability probe, not a rehearsal record: it produced no report and no gate judged it.
