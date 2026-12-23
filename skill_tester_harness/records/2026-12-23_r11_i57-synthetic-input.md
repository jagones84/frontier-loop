---
title: Rehearsal r11 — a §13 master from a synthetic input under the v94 text
iteration: I57
skill: SKILLS/research/SKILL.md version v94
consumer: a fresh general-purpose subagent (new context, did not write the change)
object: operator-supplied material about a class — three items (a pasted poster text with a cut-off line and a printed "Sources:" list, an auto-caption reel transcript, a bare concept list) about caching in LLM/agent systems
sandbox: .agent/tester_harness/runs/2026-12-23_i57-synthetic-input/ — the object read-only under input/; the master written to 00-master.md; the real registry untouched and no source fetched
brief: following only the entrypoint (SKILL.md) and references/synthetic-input.md (§13), run §13 on the object and produce the master: X0 inventory with target/HEAD/purpose test, X1 verbatim extraction, X2 illegibility in place, X3 the typed concept map; invent no fact and no source key; report every ambiguity with the clause that caused it
artefacts: .agent/tester_harness/runs/2026-12-23_i57-synthetic-input/00-master.md — header (inventory of 3 items with sha256, target read as the archive, HEAD recorded not captured, the two purpose sentences, the mandate checklist), one section per item (verbatim text, structure, chrome recorded as chrome, an `ILLEGIBLE:` entry in place for §1 item 3), a relation table with typed input-derived relations and no research-derived ones, and the §13.4 hand-off
gate: judged by the orchestrator against §13's S-G gates — S-G1 PASS (3/3 items inventoried, none unaccounted; header carries target, HEAD-state and the two purpose sentences; HEAD recorded as not-captured, never fabricated); S-G2 PASS (item count 3 == section count 3, each section traces to its item, the illegible list non-empty with one in-place `ILLEGIBLE:` entry); S-G3 PASS (every section's augmentation block carries the cycle's explicit no-source entry, no stage-1 text altered, no invented source key, the one ambiguous concept kept as an open question, not merged)
ambiguity: §13.3/§13.4 reference "the cycle's explicit no-source entry from A2" but §13 never gives its literal text — the consumer could only repeat the phrase. Genuine defect of §13 (not an artefact of the brief); seeded in 06-next.md
ambiguity: S-G1 requires HEAD in the master header, but §13.0's inventory is an intake pass that may run read-only, where git history is not read — the gate and the acquisition rule can conflict. Genuine (minor); seeded in 06-next.md
ambiguity: an artefact of the rehearsal's own brief — it named a main-checkout path for references/synthetic-input.md that the pre-merge worktree does not have, so the consumer read the file from the worktree. Not a defect of the text
---

# Rehearsal r11 — a §13 master from a synthetic input

A fresh consumer, given only the entrypoint, §13 and a three-item synthetic input, produced a master
that satisfies all three §13 gates on its first pass: the input is inventoried item by item with its
hashes, each item gets a verbatim section with its structure, the one cut-off line is an in-place
`ILLEGIBLE:` entry and never a guess-fill, and the concept map is a relation table with typed
relations built from read content (not word overlap) — including the honest refusal to merge
"semantic cache" and "embedding cache", which it left as an open question rather than a correction it
had no stored source for.

Two ambiguities are real defects of §13, both seeded in the queue rather than fixed here (§I.15): the
no-source entry is referenced but never given literally, and S-G1's HEAD requirement can conflict
with a read-only intake. A third is an artefact of this rehearsal's brief. The full master is the
artefact named above.
