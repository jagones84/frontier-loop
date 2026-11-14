# Rehearsal 9 — v66 longrun consumer on the report-contract gate

iteration: I45
skill: `SKILLS/research/SKILL.md` v66 (defect fixed in v67)
consumer: longrun `agent` session on `openrouter:z-ai/glm-5.3-flash` (self-hosted Forge harness, not the MiniAgent fixture)
object: v65 research-archive report gate at snapshot `80b8786`, narrowed to the G3 report-contract behaviour
sandbox: `.agent/tester_harness/runs/v66/2026-11-14_proposal-value-gate/workspaces/longrun-consumer/`
brief: Run A0 → A1 → A4 on the target's report-contract gap; propose only when a candidate clears the value gate, otherwise write `NO_PROPOSAL`; validate the artifact with the published checker.
artefacts: consumer-written A0 `target/.agent/docs/research/2026-11-14_report-contract-anchor.md` (gap ledger A0-G1…G5), A1 `.../2026-11-14_a1-screening.md`, A4 `target/.agent/docs/proposals/2026-11-14_report-contract.md` (one row, 13 fields, 16 `[MUST]` answers), plan `target/.agent/docs/plans/2026-11-14_value-gate.md`, probe output under `target/.agent/dev/proposal-value-gate/`.
gate: The session completed on its own — `agent.finish` + `done` after 2,065 s, 41 iterations, 113 tool calls, no timeout (`06_longrun/run-meta.json`). The consumer declared its page green with the v65 checker shipped inside the target snapshot; the published v66 checker rejected it on three false negatives, since fixed in v67. After the fix, `python3 scripts/check_proposal.py <page>` PASS.
ambiguity: The consumer validated against the v65 checker inside the target snapshot, so "checker green" in its transcript named the wrong checker version the moment v66 shipped; the value discipline itself held (no quota filler, no-change compared, net decision stated). One relay is not a trend, and the target snapshot predates the v66 checker it should have run.
