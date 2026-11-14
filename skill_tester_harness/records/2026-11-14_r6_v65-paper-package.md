---
title: Rehearsal 6 — v65 paper package and question door
---

iteration: I44
skill: `SKILLS/research/SKILL.md` (v65)
consumer: the `mini-agent` fixture driven by `harness/run_live.py`, model `z-ai/glm-5.3-flash`, fresh process that did not write the skill
object: the Nature Biotechnology OptiPrime paper (`S-2026-11-14-001`, DOI `10.1038/s41587-026-03261-7`) in an isolated archive
sandbox: `.agent/tester_harness/runs/v65/2026-11-14_optiprime-paper-package/workspace/`, outside the official archive payload; local bare remote; not a jail; official registry and data were not modified by this run
brief: test the v65 main-paper PDF contract using the Nature Download PDF link, then run question door T0–T8 on the pre-acquired local package; the consumer T4 is reuse, not browser discovery; no new source retrieval
artefacts: local source package and `data/Medical/AI_Biogenetics/reports/2026-11-13_optiprime-predictions_scope.md`, report, generated index, updated registry; sandbox commit `7a74db8` pushed to its local bare remote
gate: main-PDF package G3 PASS; five regression tests PASS; all seven sandbox gates PASS when rerun by the curator; `verify_target.py` HASH MATCH; report gate checker accepts the contract, cycle ledger warns `anchor without target`
ambiguity: the report has 11 TL;DR bullets (contract: 8–10) and omits required `target:`; it says the source was registered on 2026-11-13 although the key and batch are dated 2026-11-14; the host clock and session date differed. Supplementary Information PDF, XLSX tables and two MOV videos were inventoried but not acquired, so the full publisher material set is partial. The main archive's gates 3 and 5 fail on separate local rows; the operator asked to leave those rows untouched, so no main-repository commit or push was made.

Result: `stop_reason: answer`, 836.4 s, no driver error. The PDF fetched through `fetch_sources.sh` is 2,697,332 bytes; `pdfinfo` and Docling agree on 27 pages, with nine image assets and no table fragments. Curator re-read `r=0.693, ρ=0.745` and `r=0.723, ρ=0.775` at p. 5. The full raw transcript and staged gate outputs remain local under the run path above; the commit/push occurred only in its disposable workspace.
