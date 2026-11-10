---
title: Rehearsal 1 — a fresh agent runs the skill on one stored paper
date: 2026-11-11
iteration: I34
---

skill: `SKILLS/research/SKILL.md` v47 (the I33 tree, read from the repository at that commit) — the only copy visible in the sandbox
consumer: a fresh general-purpose subagent (a different agent family), given only the entrypoint, the stage files it opens, the object and the sandbox; it did not write I34, read no proposal page, no cycle note and no earlier report
object: the stored paper *SEIS: Self-Evolving Inference Systems* (`S-2026-11-01-097`) — one source, one question
sandbox: removed after the run (it was `.agent/tester_harness/runs/2026-11-11_r1`, with `ARCHIVE_ROOT` pointed there); the record is the evidence; the real registry and payload untouched
brief: produce one report under `data/AI/LLMs/Inference_Serving/reports/` answering "what does the paper claim, and what evidence inside it supports the claim", at most three findings, each with a quotation and a locator; then whatever else a finished run must emit; run the named checks, at most three rounds; log every guess
artefacts: `data/AI/LLMs/Inference_Serving/reports/2026-11-11_seis-self-evolving-inference-systems.md` (139 lines, 8 TL;DR bullets, 3 findings, 4-row evidence table, negative evidence with the paper's own reward-hacking record) and its `_index.md`; registry row, `_SOURCES.md`, `_INDEX.tsv`, `url.txt`, `MANIFEST.tsv` and `CYCLES.tsv` rebuilt by the shipped scripts
gate: gate 3 PASS on the first sandbox round (`reports_scanned=1`, `contract_checked=1`, `tldr_bullets=8`, `key_citations=1`); gates 4–7 PASS after the renderers ran; all three rounds' only failures were `stale SKILLS/research/proposals/2026-11-11_i34.html` and `stale SKILLS/research/proposals/INDEX.html`, a real-repository defect that surfaced because `check_skills.sh` is repo-bound
ambiguity: (1) `check_skills.sh` ignores `ARCHIVE_ROOT`, so a rehearsal cannot run gate 1 and the consumer could not tell which gates a sandbox is expected to pass — N16; (2) `render_indices.py --run --report` resolves `--report` against the working directory, not `ARCHIVE_ROOT`, so the sandbox prefix had to be repeated — N17; (3) the contract asks 8–10 TL;DR bullets while the brief capped findings at three, and the consumer had to guess that a bullet is a claim, not a finding — N18; (4) `anchor:`/`target:` read as anchored-run fields but the shipped example always carries them, so the consumer omitted them for an unanchored run — N19; (5) T8's `HANDOFF.md` update has no counterpart in a sandbox and no script emits one — folded into N16

## What this rehearsal proves

The gate passed a first-time consumer on its first sandbox round: the report is contract-shaped,
quotes the paper with page locators, reports the authors' own interval and their reward-hacking
record, and states its external-validity limits. What the gate cannot see is the four guesses the
consumer had to make on the way. That gap is the rehearsal's product: form was green on the first
try, usability was not.

The authorship boundary held: the consumer never saw this iteration's page or notes, and the curator
did not repair its artefact — the two stale-HTML failures were repaired in the repository, not in the
sandbox, and only after the record was written.
