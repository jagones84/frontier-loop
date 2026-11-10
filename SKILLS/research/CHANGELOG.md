# Research skill — changelog

One entry per change to the procedure, newest first. The version is the skill's own; the local rule
keeps its history separately. A change that touches one reference file is still one entry, and it names
the file.

- **2026-11-11 (v20).** Iteration I5: the independent reader. A history-free second reader found
  eight defects; the two high ones are closed in code and contract. `check_sources.py` now **fails** a
  missing payload on a populated archive (a clone without `MANIFEST.tsv` still counts it), and a DOI
  is documented as `https://doi.org/<doi>`, which the gate actually accepts. The question door's
  "done when" is qualified by source type (PDF/web/video), so a web snapshot is no longer required to
  have docling output. `store_map_gates` requires seven **distinct** gates that actually check
  (`--check` or `check_*`); `section_refs_resolve` scans every stage file, not only the entrypoint;
  `stale_paths` covers every removed path this repository has deleted, not just `config/`.
  The template now agrees with the contracts: the seven statuses, `confidence: medium`, and a
  MANIFEST example whose `arxiv_id`/`slug` match `render_manifest.py`, which now classifies a folder
  with `archive-markdown/1` as a document, not a video. A waiting row is `parked` (never a
  `pending` row), and P5 speaks of `S-…` keys, not numbers that do not exist. Probes: 7/7.
- **2026-11-11 (v19).** Iteration I4: the scorecard becomes part of the machine. The instrument moves
  from gitignored `.agent/dev/` to `scripts/eval_skill.py` (README lists it; §11 names it; §9 says it
  is not an eighth gate) and gains `--probes`: six mutations of a temporary copy — deleted reference,
  broken `§`, stale `config/` path, CRLF, a fact copied twice, and one meaning-preserving edit that
  must not change the score. Result `20/20`. The first broken-reference probe was wrong (it renamed
  the map entry with the reference, so the document stayed consistent); it was replaced with a bogus
  `§99` use, which the check catches. The probe suite is now the drift audit of §I.4.
- **2026-11-11 (v18).** Iteration I3, compression: one fact, one home. Paths live in §9 only (A0
  points there); the proposal field rules live in §4.3 and `templates.md` keeps only the skeleton;
  the battery owns its counts (§7A), so `proposal.md` and the entrypoint stop repeating them; the
  verifier's evidence and `n` rules live in §10, not again in §5; the discover command lives in §9,
  not again in §1.7; the two-source conflict rule lives in §6.1. Effect: procedure `1272 → 1250`
  lines, duplicated 8-word shingles `44 → 13` (−70%), question door `660 → 647`, artifact door
  `1052 → 1031`, checks `18/18 → 19/19` with a **duplication budget** of 20 shingles.
- **2026-11-11 (v17).** Iteration I2: the procedure owns the contract for improving itself. A new
  stage file, `references/self-improvement.md` (§11), states the frozen scorecard, the three changes
  an iteration owes (product, meta-procedure, measurement), non-regression and drift replay, the
  verdict and the stop-on-plateau rule. `report.md` requires the Method to state citation accuracy
  (keys, resolved, spot-check sample); `verifier.md` V.5 makes a `fail` return the row to A5 once and
  park it on the second. Adopted from `S-2026-11-11-001` (Skill-V), `-003` (SkillComposer), `-004`
  (co-evolution trap), `-007` (evaluator-optimizer), `-010` (DeepResearch Bench). Scorecard 18/18.
- **2026-11-11 (v16).** Iteration I1 of the self-improvement loop (`SCOPE.md` §2): the procedure
  can now name the version it is (`version: 16`), and four contradictions found by the A0 study are
  closed. `README.md` no longer names the removed `config/`; the router's procedures are marked
  **optional accelerators** with a fallback, and only the target's own procedure is mandatory at
  A4/A5; A5's owner is stated once (the target's rules, never this file's authority); the battery is
  cited as §7A everywhere; `storage.md` §1.3 says publication is the caller's `.gitignore` decision
  instead of calling reports "versioned" against a checkout that ignores all of `data/`. The
  deterministic scorecard (`.agent/dev/eval_skill.py`) measured 14/17 before and 17/17 after.
- **2026-11-10 (v15).** A sixth stage file, `references/verifier.md` (§10): the contract behind
  `verified by:`. Who may verify (a different agent family, or the deterministic command), what it is
  given and never given (no notes, no git history, no draft), the one adversarial probe it owes, the
  verdict file it writes, and the rule that a verdict built on the author's notes is invalid. Wired into
  A-G6, the A6 run-sheet row and `store-map.md`.
- **2026-11-10 (v14).** The date is enforced end to end: `fetch_sources.sh` writes `published.txt`
  from the arXiv API, `md_format.py` puts `published`/`published_source` in the front matter (arXiv
  id's `YYMM` as the fallback, `unknown` otherwise), and `check_sources.py` fails a registered PDF
  whose structural copy has no date — so the freshness rule has data behind it. All 258 folders were
  backfilled (248 reformatted, 10 re-run through docling). A5/A6 gains `n ≥ 5` with its spread or a
  `single-run` label, and `verified by:` — a command with its output, or a second reader who never saw
  the author's notes.
- **2026-11-10 (v13).** The date became a stored field, because the v12 freshness rule could not be
  applied: `archive-markdown/1` gains `published`, §1.5 writes it at the structural copy, and §1.7
  states the date-resolution order — front matter → video folder stem → arXiv `YYMM` → `undated` — and
  makes reuse **conditional**: an `undated` source can be cited, never as a `frontier` claim. A row
  whose folder lacks `index.json` is incomplete even when the gates pass; `backfill_docling.py
  --status` is the check.
- **2026-11-10 (v12).** Freshness and provenance are wired into both research waves: B0 records the
  §1.7 window, a `frontier` row needs a source inside it **and newer than the object's version**, and
  every capability family a named competitor advertises is a row or a recorded skip; A2 reuses a stored
  source instead of refetching it and writes the window in the batch header. A0 runs the artifact's own
  gate once and records its state at the anchor, and probes any `documented` claim a seed leans on.
  Closure now requires a **before** number taken with the same `n`, calls a spread wider than the effect
  `inconclusive`, and accepts only the command with its raw output as evidence.
- **2026-11-10 (v11).** The research no longer starts from the artifact's own shape. A new stage, **B0
  the class baseline**, runs after A0 and before the portfolio: three to eight sourced capabilities of
  the artifact's *class*, tiered `standard|frontier`, each joined to the object with a
  `present|partial|absent` verdict. A1's ledger therefore carries two provenances (object and class),
  A3 adds the class delta, A4 rows born from it name their tier, and the cycle folder gains
  `00-baseline.md`. Both research waves stay post-study.
- **2026-11-10 (v10).** Absence now has a locator — the contract line that implies the capability, the
  surface-map entry where it would live, and the evidence that nothing there implements it — so a
  capability the artifact never had can enter the gap ledger. A2 can also promote what only the corpus
  knows as a seed stub (`added at A2`), which A3's novelty ledger and A4's decision accept. Without
  that edge, the study was the ceiling of the proposal.
- **2026-11-10 (v9).** A0 has a verifiable minimum: the surface map is opened class by class, every
  ledger row says `read` or `observed` (with its date), a ledger of only `observed` rows is a retest,
  and a row outside the boundary stays out of the ledger. A1 reads the target's plan and proposal store
  before ideating, so an already-tracked gap is `carried`, not a second portfolio. The A1 gate itself
  is unchanged: the operator still chooses 1–3 seeds.
- **2026-11-10 (v8).** The order is stated in phases — **study** (A0–A1), **research** (preflight),
  **proposal** (A4) — and the study is defined as the artifact read in full, not a recap of an earlier
  session's test logs: those are one `observed` row each, the ledger is also read (`undocumented`,
  `contradicted`, `missing`, `unmeasured`), and A0/A1 may run new probes. A2's search terms come from
  the gap's class, not from the incident.
- **2026-11-10 (v7).** A0's run-sheet row named `00-anchor.md` unconditionally, while `references/`
  reserves that name for the case where this archive is the target; it now names the target's
  `<T>/.agent/docs/research/` path. `references/artifact-cycle.md` states that "never at latest" means
  never a moving ref — the commit is normally the current HEAD, recorded with its branch and upstream
  state.
- **2026-11-10 (v6).** The procedure now points at the shipped examples instead of relying on prose:
  `§7`'s row, `report.md` §6 and `storage.md` §1.6 name `template/data-example/`.
- **2026-11-10 (v5).** A filled example of every generated file now ships with the skeleton
  (`template/data-example/`), so no format has to be inferred from prose; `references/templates.md`
  points at it conditionally, keeping the procedure portable.
- **2026-11-10 (v4).** Renamed with the repository (`frontier-loop`) and de-duplicated: the seven
  gate commands and their comments now exist once, in `references/store-map.md` §5; `README.md` and
  the local rule point there. `template/tree.txt` and `template/README.md` were deleted — the tree and
  the install steps live in `README.md` only.
- **2026-11-09 (v3).** Split into an entrypoint plus `references/`, so an agent loads the order and
  the stage it needs instead of a thousand-line manual. The text moved by line range: nothing was
  rewritten, nothing was dropped. The agent-specific layer (how *this* checkout is committed, its
  gates and traps) is deliberately **not** here — the skill stays portable.
- **2026-11-09 (v2).** One procedure, two tracks: storage, dedupe, T0→T8, A0→A6, proposal, report,
  templates and battery in one skill, with `<R>` as the parameterised root.
