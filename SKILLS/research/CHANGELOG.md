# Research skill — changelog

One entry per change to the procedure, newest first. The version is the skill's own; the local rule
keeps its history separately. A change that touches one reference file is still one entry, and it names the file.

- **2026-12-23 (v94.1).** I58: the addendum to v94 — two clauses the merge left
  implicit, made explicit on the operator's order (John, audit 2026-12-23
  17:40). `references/executor-annex.md` gains **§14.6**: when the mandate
  includes updating the general method itself (the skill, its references, its
  tools), that update is a specialist workstream of its own, run in parallel
  with the topics by a dedicated executor and landing through the skill's §11
  iteration — never a side task of the orchestrator nor a serial activity
  appended after the run. `references/synthetic-input.md` gains the
  total-coverage clause in **§13.4** and in **S-G3**: frontier research is
  mandatory for every subject of the input; the A2 cap of at most four new
  sources per cycle bounds a cycle's pace, never the mandate's scope — cycles
  concatenate inside the same mandate until every subject is covered. No other
  reference touched. Instruments (§I.13): `check:synthetic_input` and
  `check:executor_annex` extended to fail on the two clauses, and drift probes
  `coverage_cap_reduced`, `method_update_serialised` added in
  `scripts/eval_skill.py`. Evidence: proposal page
  `.agent/tester_harness/proposals/2026-12-23_i58.md`; the last rehearsal (r11,
  I57) is inside the §I.14 five-iteration window, so this iteration carries no
  new rehearsal.

- **2026-12-23 (v94).** I57: the synthetic-input workflow is absorbed from the
  Muse-side skill `concept_frontier_gap` (2026-12-23), which becomes a
  pointer. Field evidence: the 2026-12-23 frontier-images run on longrun —
  five poster screenshots extracted verbatim into one master, 13 papers
  stored (S-2026-12-23-001..013), five per-topic workstreams on separate
  worktrees merged, battery 1867/1867, live test partial on a local model
  (operator credit exhausted — recorded UNPROVEN, not green).
  Changes: `SKILL.md` §1 gains the third door (synthetic input) and its
  run sheet; §0 carries the purpose test into the master header; §2's
  router and procedures table gain the door's rows. New
  `references/synthetic-input.md` (§13): X0 inventory, X1 verbatim
  extraction, X2 illegibility/coverage gate (S-G1–S-G3), X3 concept map
  and augmentation, and the hand-off that feeds B0/A1 without a second
  verdict taxonomy (§13.4 maps a caller's five-way vocabulary onto
  §3.3's). New `references/executor-annex.md` (§14): one specialist per
  macro-topic, the brief-package rule (originals + full stored sources;
  a summary-only brief invalidates the verdict), worktree per topic by
  pointer to §5G.6, the report-is-a-claim rule, singular merges/closure.
  `references/artifact-cycle.md` gains two sentences (§3.2, §3.3) binding
  the master into B0/A1; `references/store-map.md` gains the master row.
  `concept_frontier_gap`'s per-topic research, storage and closure stages
  are dropped as duplications of §1, §3.4 and §5 — see the merge package's
  MERGE-NOTES for the full list. Instruments added with the change
  (§I.13): `check:synthetic_input` (door row, §13 present, S-G gates
  named), `check:executor_annex` (§14 present, package rule named) and
  drift probes `door3_removed`, `brief_package_removed` in
  `scripts/eval_skill.py`; cost ceilings re-measured at landing, raised
  once under the I55 rule with a verdict. Evidence: merge package
  `~/trae-briefs/research-merge-20261223/` (Muse side), proposal page
  `.agent/tester_harness/proposals/2026-12-23_i57.md`, rehearsal record
  `skill_tester_harness/records/2026-12-23_r11_i57-synthetic-input.md`,
  cost ceiling verdict `.agent/gates/2026-12-23_i57-cost-ceiling.md`.

- **2026-12-22 (v93).** I56: the procedure is made to serve its stated purpose. Field evidence:
  the 2026-12-22 Frontier Loop cycle on longrun closed A0→A6 green on one hygiene row while every
  frontier gap it found was parked on soft reopen conditions and one technique family was never
  decomposed; the operator rejected the closure. Changes: `SKILL.md` gains §0, the purpose test —
  two sentences in the anchor stating what "brought to the frontier" means for the artifact and
  what evidence would show the mandate met. `artifact-cycle.md`: §3.2 decomposes every B0 family
  into named techniques, each with its own verdict and locator; §3.3 gains the two-lane value
  screen (defect lane; frontier-parity lane, where a `partial`/`absent` technique verdict against
  a strong frontier source is the located baseline and the row's protocol is the measure), the
  named-external-blocker park rule ("no incident yet" is not a blocker for a test, a measurement,
  a negative test or a shadow mode), and the mandate-as-gate clause (a broad operator mandate is
  already the gate for in-scope rows); §3.4 gains cycle chaining — caps bound a cycle, not a
  mandate, and stopping after one cycle with an open mandate is a defect of the run.
  `proposal.md` §4.8 prices both lanes and the same park rule. `implementation-closure.md` §5
  gains the mandate reconciliation (one line per family and row: met / unmet — next cycle /
  blocked — named external blocker), the anti-triviality rule (hygiene-only rows cannot close a
  frontier mandate) and the three mandatory sense questions. `self-improvement.md`: §I.6 carries
  the sense check into the loop's own closure; §I.13 gains the rule `closure reconciles mandate
  and outcome` with instrument `check:mandate_sense`. `scripts/eval_skill.py` gains that check
  (fails on the v92 text, passes on v93) and three drift probes (`purpose_test_removed`,
  `frontier_lane_removed`, `mandate_reconciliation_removed`); cost ceilings raised once under the
  I55 rule, verdict `.agent/gates/2026-12-22_i56-cost-ceiling.md`. Evidence: proposal page
  `.agent/tester_harness/proposals/2026-12-22_i56.md`, rehearsal record
  `skill_tester_harness/records/2026-12-22_r10_i56-purpose.md`, cycle folder
  `.agent/cycles/2026-12-22_skill-purpose-rewrite/`.

- **2026-12-15 (v92).** CI fix, no procedure change. `stale_paths`: §5G.6
  (`references/change-discipline.md`) spelled the global superpowers worktree
  home with the literal path this repository removed; it now names the same
  home descriptively (XDG config home), so the removed path is gone and the
  rule is unchanged. `cost_budget`: the ceilings are raised once, under the
  I55 rule (a real capability gain, reason recorded), because v89 added the
  whole normative §5G file, v90 completed it and v91 added traps — three
  capability gains that landed with no ceiling verdict, leaving the gates
  red since. The alternative, compressing ~150 lines out of §5G and the
  doors, would delete normative content the operator ordered digested in
  v89. Verdict: `.agent/gates/2026-12-15_v92-cost-ceiling.md`; the raise in
  `scripts/eval_skill.py` is the smallest that fits the measured tree.

- **2026-12-15 (v91).** Meta-improvement from the longrun artifact-door run (Muse): bounded
  registry read (header + dedupe grep, declared skip), traps for count-definition drift,
  partial structural copies queued via backfill status in closure, failed transcript fetch =
  cited-only. Fixes version drift (front matter 89 vs changelog v90). Evidence:
  workspace/research-longrun artefacts 2026-12-15.

- **2026-12-11 (v90).** Digest the remaining `using-git-worktrees` placement concepts into §5G.6
  (`references/change-discipline.md`): detect-first (`--git-dir` vs `--git-common-dir`, submodule
  guard, never nest), worktree directory priority (explicit preference, then `.worktrees/` /
  `worktrees/`, then the global legacy path, else `.worktrees/`), ignore-before-first-worktree,
  sandbox-denial fallback (work in place + setup and baseline), and setup + green-baseline gate
  before editing. No stage, gate, count or contract changes.

- **2026-12-11 (v89).** The change skills are digested, not referenced. Operator: *"embed in the
  codebase modifications part and in general in the skill the skills mentioned into the longrun
  .trae skill-to-use, and the git workflow skill … review the whole research skill folder for
  coherence and obsolescence … condense without any change of functionality … generalisation …
  digesting them (not referencing them)"*. New `references/change-discipline.md` (§5G) digests
  `software-design` (§5G.1), `ship-governance` (§5G.2), `output/outcome-verification` (§5G.3),
  `change-comprehension` (§5G.4), reproduce-first debug (§5G.5), one-writer git with audited
  `--no-ff` merges, rebase-exception tagging, harmonised conflicts, product-only commits and
  turn-end discipline (§5G.6), the real-surface protocol (§5G.7) and target orientation (§5G.8);
  `SKILL.md` §2 and §3 name §5G as normative with the external skills as optional accelerators.
  `implementation.md` defers to §5G for everything proposal-unspecific. `traps.md` drops the
  machine-specific rows (Windows/DGX) for portable wording, and `storage.md` names the host by
  capability (sees the symlinks / a local GPU) instead of by machine. No stage, gate, count or contract
  changes; file structure otherwise untouched (no merges, no renames) to keep the workflow rigid.

- **2026-12-08 (v88).** An office document gets a structural copy, beside the PDF path. Operator:
  *"anydoc — github.com/firecrawl/anydoc (MIT) … find-skills — github.com/vercel-labs/skills … can this
  be useful in updating this skill? is anydoc better than docling? … do all needed."* `storage.md`
  §1.2/§1.5/§1.6: docling keeps a **PDF**'s pages, figures and table fragments; a new
  `scripts/doc_to_md.py` (anydoc, MIT, local) copies an **office** document
  (docx/pptx/xlsx/odt/rtf/epub/csv) to `<stem>.md` (`archive-document/1`) + `index.json`, and a
  `document` type joins `paper|web|video|repository`. The measured split lives in the storage bullet:
  anydoc returned **no page numbers and no figures** where docling returned 57 pages / 72 figures / 16
  tables on one stored paper (2026-12-08) — so neither replaces the other. `SKILL.md` §2 names the
  finder's real command (`npx skills find`, `skills.sh`) and its verify-and-pin discipline.
  `eval_skill.py` gains `office_doc` + one probe; §I.13 names it. Evidence: report
  `data/AI/Harness/Skills_Workflows/reports/2026-12-08_document-conversion-and-skill-discovery.md`,
  `S-2026-12-08-001` (anydoc), `-002` (vercel-labs/skills).
- **2026-12-07 (v87).** A repository you do not own is cloned once, to a shared directory, and read.
  Operator: *"nel caso di clonazioni di repos github si dovrebbe avere in config un folder per clonare le
  repo, un path; nel mio caso è `repositories/third-parties` … aggiorna il workflow"*, plus a
  self-improvement pass on the workflow skill itself. `agent-repo-workflow` gains **A repository you do
  not own** — the skill's own `description:` promised the trigger *"a third-party/upstream checkout you
  do not own"* while the body never served it (the located defect): a third-party clone lives under
  `$REPOS_DIR/third-parties` (default `~/Repositories/third-parties`), **never** nested inside a working
  checkout nor in a temp dir, cloned shallow and pinned (`rev-parse HEAD`), then **read-only** — no push,
  no history rewrite, local edits on your own branch, updated via `git fetch` + `git merge --ff-only`,
  and never a second copy. The same pass reconciles the working-tree rule with the worktree chapter: a
  **`git stash` is safe only in a single-writer checkout**, so a shared checkout commits on a branch.
  `eval_skill.py` gains `upstream_checkout` + one drift probe; §I.13 names it.
- **2026-12-02 (v86).** Parallel agents isolate, and merge back once. Operator: *"also for the agents to
  create worktree is a good idea? to the merge with the current most ahead branch after all commit
  agents have finished? use also the git workflow skill suggestion?"*. `agent-repo-workflow` gains
  **Parallel agents — a worktree each, merge back after** (the chapter that owns commits and GitHub
  practice): detect first (`--git-dir` vs `--git-common-dir`; submodule guard), one ignored worktree and
  one branch per agent, and — only once every commit-agent has finished — a merge into the **current
  most-ahead branch**, suite green **on the merged result**, `--ff-only`/`--no-ff` per policy, never a
  force push; clean up only the worktrees you created (`git worktree remove` then `prune`, branch
  deleted after the worktree); finish with the usual four options. Grounded in the superpowers
  `using-git-worktrees` + `finishing-a-development-branch` pair. `eval_skill.py` gains `worktree_flow` +
  one probe; §I.13 names it.
- **2026-12-02 (v85).** A codebase change now passes sourced guardrails. Operator, 2026-12-03
  (objective point 2a): *"una skill di modifica codebase con guardrails e al top di cosa è suggerito dai
  paper arxiv … armonizzazione con ciò che è esistente, coding strategico (a lungo termine), non
  divergenza, non rovinare la codebase, fare tutti i test e le review dopo le modifiche?"*.
  `implementation.md` gains **§5F Guardrails — harmonise, do not diverge**: five sourced rules — 
  **Harmonise** (grep the pattern that already exists; match style), **Do not diverge** (scope the diff
  to the row), **No regression** (run the named suite, not the near-diff tests; an interface change
  breaks distant callers), **Long horizon** (extend over close), **Independent review** (falsify from
  the diff and its callers) — each with its stored source, plus a pre-merge checklist and the rule that
  a change failing one guardrail is **parked, not merged**. Sources: `S-2026-12-02-001` (agentic-SE
  pillars: subtle regressions, superficial fixes, weak hygiene), `S-2026-12-02-002` (TDAD: a vanilla
  agent caused 562 pass-to-pass failures over 100 instances, 6.5 per patch), `S-2026-12-02-003`
  (agentic refactoring: "code janitors" vs "architects", long-term maintainability), `S-2026-12-02-004`
  (coding-style inconsistencies), reused `S-2026-11-14-007` (OpenCodeReview: a diff-bounded reviewer
  misses cross-file and convention defects). `SKILL.md` §2/§3 name §5F; `eval_skill.py` gains
  `change_guardrails` + one probe; §I.13 names it. Ceilings raised once, reason in
  `.agent/gates/2026-12-03_provenance-cost-ceiling.md`.
- **2026-12-03 (v84).** The request is routed before the study. Operator, 2026-12-03: *"cercare skills
  specifiche con la skill find-skill … per analizzare il problema specifico da affrontare (artifact da
  aggiornare specifico?) … cosa manca nei passaggi del workflow?"*. `SKILL.md` §2 gains **Route the
  request first**: three answers in writing before O0/A0 — the **deliverable**, the **target and the
  artifact(s) to update** (chosen by grep of the owning object when several could be the target,
  §5A.1; an unnamed target is confirmed, never assumed), and the **capabilities the work needs** (the
  §2 procedure table, else a **bounded search** — the machine's skills, then the ecosystem's
  `find-skills` / `npx skills find`, then adopt one, do it directly, or build the tool, with the
  reason recorded). `eval_skill.py` gains `intake_route` + one probe; §I.13 names it. Ceilings raised
  once, reason in `.agent/gates/2026-12-03_provenance-cost-ceiling.md`.
- **2026-12-03 (v83).** A change now carries where it came from. Operator, 2026-12-03: *"come si fa
  identificare bene il messaggio di commit … con i riferimenti al paper/transcript scritto nel commit
  ma anche nella codebase stessa nella descrizione delle parti specifiche modificate."* The
  `agent-repo-workflow` skill gains a **Commit message** section with the objective criteria the field
  converged on — imperative subject ≤50 (72 hard), a blank line, a body at 72 carrying the **why** and
  the verification, and a machine-readable **provenance trailer** `Source: S-<date>-<nnn> §<sec> p. <n>`
  — plus the **beside-the-code** rule: one comment at the non-obvious block carries the same key and
  locator. Evidence: `arXiv:2404.14824` §I (*what* + *why* are the essential elements), Li & Ahmed,
  *Commit message matters* (ICSE 2023), Conventional Commits 1.0.0, `git-interpret-trailers`.
  `implementation.md` §5C's **cite** row now names the commit trailer and the code comment and states
  the archive-key form; `store-map.md`'s commit command carries `--trailer "Source: …"`;
  `implementation-closure.md`'s A6 template records it. `eval_skill.py` gains `commit_msg` + one probe;
  §I.13 names it. Ceilings raised once, reason in `.agent/gates/2026-12-03_provenance-cost-ceiling.md`.
- **2026-11-25 (v82).** A new object is wired before it is filled, and an orphan is refused. Operator,
  2026-11-25: *"the harmonization and wiring of new scripts … is not good, the scripts tend to remain
  isolated … can you fix for that missing during the plan/implementation windows?"*. Evidence:
  `S-2026-11-25-004 … -007` (repo graph, machine-checkable design contract, composition root, rule
  polarity). `artifact-cycle.md` §3.1 names the **composition root** and an existing feature's call path
  in the code surface map. `proposal.md` §4.3's **impact map** gains the entry point, the registration
  and config, and the command that proves the edge. `implementation.md` §5A.2 now says **wire before you
  fill** (declare, register, configure, call, then implement), makes the **consumer the acceptance**
  (an end-to-end path through the public entry point plus a reachability command; a unit test of the new
  file is not acceptance), and states the **orphan rule** as a negative constraint: a new object with no
  inbound edge from a shipped entry point is not done — `report-only` or parked, with a named check or
  `judgement`. `eval_skill.py` gains `wiring_proof` + one probe; §I.13 names it. Paid by compression in
  `upgrade-brief.md` and §5D; the procedure stays at its ceiling.
- **2026-11-25 (v81).** The door can orient before it studies. Operator, 2026-11-25: *"if I say research a
  subject and update the codebase first of all the agent shall make a quick search to understand what I
  am talking about, what the subject about in general principles and state of the art features of that
  topic, after that can run into the successive passages, look in codebase"*. New **O0** in
  `artifact-cycle.md` §3.0: when the request names a subject the caller does not hold, one bounded sweep
  (1–3 survey or official sources) produces `00-orientation.md` — the subject in three sentences, its
  vocabulary, a coarse SOTA list and the questions it raises. **O0 is not evidence**: no row, no claim,
  no value case; abstracts stay leads, and anything cited later is stored and re-read at A2. Skipped when
  the subject is the artifact or the caller supplies the terms. `SKILL.md` adds the phase and run-sheet
  row and rewrites the order paragraph; `store-map.md` names the note; `eval_skill.py` gains
  `orientation` + one probe; §I.13 names it. B0 and A2 still run after A0.
- **2026-11-25 (v80).** The corpus iteration: a procedure repository is citable, rows form a graph,
  autonomy has brakes, and A0 reads the target's model. Operator, 2026-11-25: *"make another iteration
  reading all the matt skills"*. All 38 `SKILL.md` of `S-2026-11-25-001`
  (`github.com/mattpocock/skills`, `d65391149dbb`, MIT) were read in full; the report is
  `data/AI/Harness/Skills_Workflows/reports/2026-11-25_agent-skills-corpus.md`. (1) `storage.md` §1.9
  and `fetch_sources.sh` — the snapshot is the **prose surface** (README, `docs/**`, any `SKILL.md`,
  `AGENTS.md`, `CLAUDE.md`), bounded at 80 files with `snapshot_truncated`; without it a skills
  repository stored no rule text. (2) `implementation.md` §5E — `depends / blocks` is an execution
  graph: frontier, context pointers, one fresh context per row, and **expand → migrate → contract** for
  a wide refactor. (3) `upgrade-brief.md` §12.3 — **brakes before accelerators**: one throttled round, a
  first human review, a cap, and a decision-ready brief at the checkpoint. (4) `artifact-cycle.md` §3.1
  — read the target's `GLOSSARY.md`/`GLOSSARY-MAP.md` and ADRs before the surface map, surface a
  conflict, and offer an ADR only on the three-condition test. `eval_skill.py` gains `repo_snapshot`,
  `row_graph`, `domain_model` and two `upgrade_brief` probes; §I.13 names them. R5 (the tight feedback
  loop) is parked in the queue, not rejected.
- **2026-11-25 (v79).** The loop can be handed to an agent inside a target as one portable mandate,
  and autonomy is bounded by written authority. Operator, 2026-11-25: *"only plan … the following
  topic … harmonized deeply into the codebase … don't implement something not modular"*; *"do you
  think general rules … can be used to help the research skill?"*; *"after that harmonize changes of
  the research skills (upgrade it) … that's a general skill for any codebase, analysis, document"*.
  New `references/upgrade-brief.md` (§12): the brief's **eight fields**, the **act / record /
  escalate** table (an escalation is parked with the default it would have taken; a run with one open
  is `partial`, not failed), the **seam rule** (existing extension point, one seam, consumer, removal
  path, ADR on a boundary crossing), the **scheduler** (the batch caps intake, never output; one open
  cycle; diversify after a landed row, deepen after a negative one) and the **token discipline**
  (one stage file, compaction at stage boundaries, bounded subagent output). `SKILL.md` routes to
  §12 and lists it; `templates.md` points at §12.7 instead of copying the block. `eval_skill.py`
  gains `upgrade_brief` and one mutation probe; `self-improvement.md` §I.13 names the instrument.
  The topic's target (`longrun`) was read as data and not modified: the proposal page plans the
  handoff, the procedure supplies it.
- **2026-11-20 (v78).** The value gate prices both sides, A5 is grounded in the target's pinned
  sources, and the home of a new file is decided by a procedure. Operator, 2026-11-20: *"solamente
  quelle attività e modifiche che dimostrano di avere un effettivo valore … trade-off tra
  manutenibilità a lungo termine e capacità funzionale"*; *"leggi la skill delle superpowers della
  source driven development … come fonte di ispirazione"*; *"il modo esatto e il luogo preciso in cui
  inserire i nuovi componenti devono essere rigorosamente codificati … uno script dedicato per ogni
  singola sorgente, ma la collocazione decisa dall'agente attenendosi alle regole codificate"*.
  (1) `artifact-cycle.md` §3.3 and §3.6 and `proposal.md` §4.8 gain **the two-sided ledger**: a
  candidate states what it adds and what it removes, replaces or prevents; a row that only adds must
  carry its carry cost over a stated horizon, and an unused extensibility point is presumed guilty —
  Yagni's build/delay/carry costs and the ⅔ feature-failure rate (`martinfowler.com/bliki/Yagni.html`).
  (2) `implementation.md` gains **§5C**: detect the target's pinned versions from its manifest, fetch
  the one official page for the API, implement the documented pattern, cite the URL; an unchecked
  pattern is `UNVERIFIED`, and a docs-vs-code conflict is surfaced, never silently resolved — the
  DETECT→FETCH→IMPLEMENT→CITE shape of `source-driven-development`.
  (3) `implementation.md` gains **§5A.1** (a five-step home procedure with a role table, the
  three-file bar for a new folder, the record of the home, the one-script-per-source rule with its
  verb-first name, and the fitness function that catches a misfiling), **§5A.2** (the six wires, with
  the consumer as the wire that matters) and **§5D** (the two-sided close at A6). `SKILL.md` names
  §5A.1–§5A.2, §5C and §5D; `self-improvement.md` §I.13 gains three rule rows. `scripts/eval_skill.py`
  gains `value_tradeoff`, `placement_procedure` and `source_citation`, with one mutation probe each.
  No `[MUST]` change.
- **2026-11-20 (v77).** The workflow map is authored as Mermaid and rendered to inline SVG. Operator:
  *"i like deep and accurate mermaid diagrams in the proposal to let be very clear the general
  expectations on the architecture"* (2026-11-20). `proposal.md` §4.10 now prefers a `mermaid` fenced
  block — `flowchart TD|LR` or `sequenceDiagram`, one `subgraph` per layer, every node naming its object
  and every edge its label. `scripts/render_proposal.py` converts it with mermaid-cli (`mmdc`, else
  `npx @mermaid-js/mermaid-cli@11`), picks the system Chrome through a generated puppeteer config or
  `MERMAID_PUPPETEER_CONFIG`, and embeds the SVG, so the page stays one file with no script and no
  network. A machine without the CLI prints `SKIP mermaid` on `--check` and refuses to render; a
  diagram the CLI rejects is a hard failure. `templates.md`, `self-improvement.md` §I.10 and
  `README.md` name it; `scripts/eval_skill.py` gains `mermaid_map` and one probe. No `[MUST]` change.
- **2026-11-20 (v76).** A5 opens with the practice the change must follow. `implementation.md` gains
  §5B: five rules — reproduce first; the new test is not the oracle; keep the suite green; smallest
  change; measure the change — each with its source, because a green new test can leave the intended
  behaviour unimplemented (`S-2026-11-20-006` p. 1) and a new pass can hide an unrelated regression
  (`S-2026-11-20-005` §IV.B, §V pp. 9–10); a complexity measure changes what agents write
  (`S-2026-11-20-007` pp. 1, 4). `scripts/eval_skill.py` gains `impl_baseline` and one mutation probe;
  the `SKILL.md` §5A row names §5B. No `[MUST]` change.
- **2026-11-20 (v75).** Two intake rules, both from the operator's 2026-11-20 request. (1) A
  repository is a first-class source: `storage.md` §1.9 defines the `repository/1` package — the
  canonical URL, a 40-hex `commit`, the `read_at` day, the licence and a documentation snapshot
  (`README`, docs, `TREE.txt`) — and `fetch_sources.sh` gains the `repo <slug> <url> <leaf>` recipe
  (shallow clone, pin, at most twenty documents, licence detection, manifest row). The code bytes are
  never copied; A5 opens the recorded commit (`implementation.md` step 2). Evidence:
  `S-2026-11-20-001` pp. 6–7 (temporal isolation; 62.0 → 28.0 when history is removed),
  `S-2026-11-20-002` pp. 7–9 (92 % functional vs 59 % licence-constrained; preservation 61 %),
  `S-2026-11-14-012` p. 3 (a repository is read through a chosen view). (2) The intake is bounded:
  `artifact-cycle.md` §3.4 acquires **at most four new sources per cycle**, parks a fifth with a
  reopen condition, opens the next A2 only after A6 or an explicit park, and keeps at most three
  parked rows — the compact state is `HANDOFF.md` + `06-next.md`, the bytes are the archive
  (`S-2026-11-20-003` pp. 1–2, 7–8). `SKILL.md`'s A2 run-sheet row names the ceiling.
  `scripts/eval_skill.py` gains `repo_source` and `wip_cap` with one mutation probe each and the
  `repo` batch shape; ceilings raised once in `.agent/gates/2026-11-20_i45-cost-ceiling.md`. No
  `[MUST]` change; the abstract rule needed no edit (already at `question-track.md:17`,
  `artifact-cycle.md:154` and the run sheet).
- **2026-11-20 (v74).** Placement is now an explicit A5 decision. A working change can still be a defect
  when its file lands outside the package that owns the subject, or when one subject grows a new
  top-level folder: the next reader cannot find it and the repository loses its map. `implementation.md`
  §5A gains step 3 "Choose the home from the target's architecture" (owning package and subfolder; a
  file only a test imports is not a runtime seam; the target's written layout rule wins), and `SKILL.md`
  states the same rule beside "Who edits the target" plus the §5A row of the reference table. A change
  also updates the tree map, importers, tests and docs that name the path. No `[MUST]` change.

- **2026-11-19 (v73).** Two corrections found while auditing the sources behind longrun's R106–R115
  commits. (1) §1.1 of `storage.md` named an owner no script computes — "the first leaf, sorted,
  among those whose reports cite it" — but the leaf is fixed before any report exists, in the batch
  line, and `render_indices.py` treats that folder as the owner while every other citing leaf gets a
  symlink; the sort rule was never enforced and archived sources already diverge from it. §1.1 now
  says the batch-line leaf (the registry row) owns the copy and that a source is never moved to
  follow a later citation. (2) `scripts/pdf_to_md.py` emitted one PNG per docling picture, including
  byte-identical page decorations: arXiv 2611.10058 stored 29 "figures" of which 20 were the same
  27×26 icon, and the positional file suffixes then made `md_format.py` number the kept images
  1,2,3,4,7,14… Identical assets are now collapsed to one (their Markdown links dropped) and the
  kept figures are numbered sequentially, so that copy re-extracts to 10 figures numbered 1–10.
  Wording and script only; no gate, `[MUST]` or report-contract change.
- **2026-11-15 (v72).** B0's competitor set is same-class by construction, so a capability only an
  adjacent class ships stays invisible until an operator happens to import it out of band — the path
  v62 took, which left no stage able to repeat it. `artifact-cycle.md` §3.2 step 1 (Classify) now
  admits **at most one** row from an **adjacent class**, and that row must name the mechanism it
  shares; the 3–8 bound, the `standard|frontier` tier and the §6.2 claim gate are untouched, so a
  `weak` analog is refused a tier exactly like a same-class one. `scripts/eval_skill.py` gains the
  contract check `b0_adjacent` and one mutation probe (delete "adjacent class" from a temp copy →
  FAIL). Proposed in `.agent/cycles/2026-11-15_esi-scaling-science/03-proposal.md` (row S1, from
  arXiv 2611.00580, whose own claim is rated `weak` and sets no tier). No `[MUST]` change.
- **2026-11-15 (v71).** A page says how the work flows, not only what each row changes.
  `proposal.md` gains §4.10 **The workflow map**: a page with an actionable row carries one detailed
  box-and-arrow diagram of the workflow as it stands **after** the accepted rows land — every box
  names its object and locator, every arrow names what travels or the condition it branches on, a
  parked or rejected row keeps its box marked as such, and a page that changes nothing says so in one
  line. The map is authored as an inline-SVG fenced block in the canonical Markdown, so the render
  stays self-contained. `scripts/render_proposal.py` now passes an `svg` block through verbatim and
  styles the page **dark** (the operator's longrun proposal page is the reference), showing any other
  fenced block as code; `templates.md`, `self-improvement.md` §I.10 and `README.md` name the new
  element, and the entrypoint's `version:` catches up with this changelog (it still read 68). No
  `[MUST]` change.
- **2026-11-15 (v70).** A proposal that adopts a paper answers a long-term-value assessment.
  `proposal.md` §4.8 (the material-value gate) gains the operator's prompt (2026-11-15), quoted
  verbatim: when the change is adopting a paper's method, model, baseline or approach, its value case
  is produced by answering the long-term-value prompt — viability, scalability, durability,
  cost-effectiveness, maintenance, adaptability, ROI over an extended horizon, and the risks, benefits
  and trade-offs. The answer is structured and locator-backed and fills the `value case` fields; a
  restatement of the abstract is not an answer, and a paper's novelty is still not a value case. No
  code change (the `[MUST]` battery count is untouched).
- **2026-11-15 (v69).** A proposal page is a record of its own lifecycle. `proposal.md` gains §4.9
  **Closure**: when a row's work lands the page changes in the same change (a `resolution`,
  `applied: <commit> · <proof>`, and the decision block off `operator: pending`); every actionable row
  that did **not** land carries its disposition and reason (`not applied — …`, `rejected`,
  `superseded by`, `parked`); the resolution is **appended, never a rewrite** of the decision text —
  which reconciles `implementation.md`; and a finished page is **kept and marked obsolete, never
  deleted**. `implementation-closure.md` points the A6 stage at §4.9. Generalized from the longrun
  target's own rules ("a proposal page is updated when its work lands" / "when a proposal is
  obsolete", 2026-11-15), which the operator asked to make general; no code change.
- **2026-11-14 (v68).** A market question — an IBD "Stock Market Today" video and the stored
  market data behind it — needed a leaf of its own: public-market state and the rules an investor
  applies to it recur and have no home under `Business`. `report.md`'s taxonomy now lists
  `Markets_Investing` under `Business`, so the published tree names the leaf the archive now
  holds. No other contract changes.
- **2026-11-14 (v67).** The longrun consumer (a fresh session on `glm-5.3-flash`) produced a
  substantiated value case that `check_proposal.py` rejected on three false negatives: a count
  outcome ("the suite reports OK 13/13") was outside the return vocabulary, the horizon
  "immediate (this run)" was unrecognised, and the comparison regex demanded the words
  "instead of"/"versus" although the paired, located `baseline` already carries the no-change
  reference (`proposal.md` §4.8 and `templates.md` require an outcome and a horizon, not literal
  wording). The return signal now accepts count ratios and test-outcome tokens, the horizon
  accepts "immediate(ly)" and "this run/release/cycle/round", and the no-change comparison is
  enforced structurally by the located baseline, not by phrasing. `test_check_proposal.py`
  reproduces the cases (17 → 20 tests); the consumer's own page now passes.
- **2026-11-14 (v66).** The v65 live rehearsal showed that gate 3 accepted an 11-bullet TL;DR and a
  report missing `target:`, while A1's 5–9 seed quota and A4's mandatory proposal could reward
  activity over value. `artifact-cycle.md` now makes the seed count evidence-determined (0–9),
  requires a material return over no change, and permits a checked `NO_PROPOSAL` outcome.
  `proposal.md` and `templates.md` add a structured value case; `check_proposal.py` validates its
  baseline, affected user, explicit return vs no-change, horizon, costs and net decision; it also
  requires a locator in no-proposal evidence and rejects empty or duplicated `[MUST]` answers.
  `check_sources.py` enforces `target:` and 8–10 TL;DR bullets for
  reports dated 2026-11-14 onward, with regressions in both test suites. Historical reports and
  proposal pages remain grandfathered by their dates; `target:` is a project descriptor, not a file
  pointer (so the historical value `this repository` remains valid). `check_skills.sh` treats a rehearsal's
  `target/` as the separate `<T>` root, not a duplicate skill inside `<R>`; the harness README
  documents this Gate 1 boundary.
- **2026-11-13 (v65).** The operator asked why a journal article fetched as a web page passed as a
  complete paper. `storage.md` now classifies by the work, prefers the publisher PDF download, and
  allows HTML only as a full-text bundle with a coverage manifest and local figure/table assets.
  `question-track.md` makes this a G3 acceptance rule. `check_sources.py` verifies PDF structure
  through `backfill_docling.py`, or checks the HTML manifest and its files; pre-contract HTML-only
  rows print `LEGACY_UNVERIFIED`. `test_check_sources.py` covers HTML-only rejection, complete HTML,
  missing assets, the legacy notice and fresh clones. `store-map.md`, `README.md` and the source
  template are aligned.
- **2026-11-13 (v64).** Operator: an accepted proposal is applied from its **sources**, not from its
  text. New `references/implementation.md` (§5A, opened at A5 before the first edit): the Markdown page
  and its HTML are the map; the territory is the paper and its table, the `file:line`, the test, the
  config key. Re-locate the subject in the live tree, run the named command, and let the live code win
  a disagreement — the row is corrected first, as a round when the decision moves. A single doubtful
  point is researched alone under A2's rules, never guessed and never widening the round. `SKILL.md`
  §3 lists §5A and the A5 run-sheet row opens it; the local rule states the same in §3.8.
- **2026-11-13 (v63).** Operator: a proposal must carry its date **and time**. The page header gains
  `Date: <YYYY-MM-DD HH:MM>` (24 h, the writer's clock; a round keeps its own stamp, so two rounds in
  one day are ordered), `templates.md` and the self-proposal page spec carry it, and
  `check_proposal.py` fails a header without it. The decision record's `Date / commit` stays the
  execution time — a different fact from the proposal's creation. Existing pages keep their day-only
  date; no time is invented for them.
- **2026-11-13 (v62).** Three concepts taken from two skills installed outside this repository
  (`systematic-literature-review`, `academic-paper-review`) and harmonised; neither becomes a
  dependency, and the table of callable procedures is unchanged. `report.md` gains §6.2 — appraise a
  paper source: its research question, method, finding and stated limitation, a claim rated
  `strong | moderate | weak` at its locator, criteria by paper type, and a `weak` claim carrying no
  load-bearing conclusion or `frontier` tier — and §6.3 — a multi-source report synthesises themes,
  convergence, disagreement and the open gap, never an annotated bibliography, inside the existing
  Findings/Open-questions headings. `artifact-cycle.md` §3.2 makes a `frontier` row rest on a `strong`
  claim per §6.2; `traps.md` gains two rows. Rejected, with reasons: query-phrasing rules (A2 already
  fixes terms from the mechanism, snowballs one hop and stops on saturation), the 1–5 methodology
  rubric (the `A|B|C|D` fidelity grades and the battery already grade the evidence), the contribution
  ladder (B0's `standard | frontier` is the same axis), and APA/IEEE/BibTeX (the `S-…` key is the
  citation). Procedure lines 1399 → 1418; the ceiling is raised to 1418, with the reason in the
  local gate log.
- **2026-11-11 (v61).** I44: the full artifact door ran end-to-end in an external workspace — A0
  anchor with eight sections, B0 seven-row class baseline, A1 seven seeds with an operator decision,
  A2 retrieval, A3 anchored report, A4 page accepted by `check_proposal.py`, all seven gates PASS,
  target byte-identical. The rehearsal found three harness defects and one consumer defect: the
  protocol retry counter was cumulative, so a single slip late in a 168-call run ended it (now
  consecutive); the fixture manifest lagged the fixture; and the report misquoted 35.2% as 49.6%
  although the Method's spot-check named the pages opened. `report.md` now asks the sample to record,
  per key, the number re-read at its locator line. `prepare_workspace.sh` takes several stored
  sources and an optional target. Checks 46, probes 29.
- **2026-11-11 (v60).** I43: the full question door ran end-to-end in an external workspace. The
  mini-agent gained context compaction, a model-call retry with a 180 s timeout, a 300 s shell timeout,
  `MAX_SECONDS`, `ALLOW_GIT` for a disposable workspace and `MAX_STEPS=120`; `prepare_workspace.sh`
  builds `<W>` with a local bare remote. A consumer ran T0→T8: scope, report, run index, all seven
  gates PASS, commit pushed. The track now writes `<D>_<slug>_scope.md` at G1 (excluded from the report
  scans in `check_sources.py`, `render_indices.py` and `render_cycles.py`), T4 accepts a single
  consumer, and T8 records `push: not run` when `data/` is gitignored. The loop parses XML-style
  `<tool_call>` forms and allows four protocol reminders. Checks 46, probes 29.
- **2026-11-11 (v59).** I41 follow-up 4: the instrument and the bench stop assuming this checkout.
  `eval_skill.py` and `render_proposal.py` resolve the local state root through `RESEARCH_STATE`
  (default `.agent`); the dead `SKILLS/research/proposals` path, the old `.agent/rehearsal` record
  path and the untracked `.agent/ci/checks.yml` in `check_links.py` are gone. `state_override` fails a
  published script that hardcodes the state root; `no_personal_info` fails a tracked file with a home
  path, email or key, each with a probe; `rule_coverage` accepts a comma-separated instrument list. The
  `mini-agent` fixture names its tools in the system prompt, tells the model to read and follow a
  named skill, adds `list_dir`, reports `stop_reason`, treats a tool error as an observation and stops
  on non-object JSON — the minimum capability a consumer needs to run `SKILL.md`; `MAX_STEPS` defaults
  to 24. The loop parses a JSON object followed by prose and sends a bounded protocol reminder instead
  of stopping; `prepare_workspace.sh` builds an external workspace and the target contract is
  documented. A live probe read `SKILL.md` and `report.md` and wrote the eight sections in 6.4 s; a
  second live run in an external workspace produced an 18.9 KB report accepted by gate 3 and all seven
  gates (`records/2026-11-11_r3_external-workspace.md`).
  `self-improvement.md` §I.15 makes debugging the loop's active step and forbids personal state in the
  published surface; the §I.13 table names the instruments. Checks 46, probes 29.
- **2026-11-11 (v58).** I41 follow-up 3: the harness names its limits and its paths are checked.
  `skill_tester_harness/README.md` says the fixture has `read_file`, `write_file` and `shell`, no web
  search and no skill loader, and that the fixture is the artifact, not the consumer of the skill.
  `harness_paths` resolves every literal harness path in that README; `stale_harness_path` proves it
  fails on the old `records/…` path. The two meaning-preserving probes are now judged against the
  unmutated copy instead of a perfect score, so a check that is red for an unrelated reason cannot
  fail them. No procedure text change; 44 checks and 27 probes, red only on `consumer_run` (the third
  rehearsal is due).
- **2026-11-11 (v57).** I41 follow-up 2: a text-correctness pass. `SKILL.md` reads `HANDOFF.md` only
  when it exists; §I.7 calls `.agent/` local state, not scratch; the project rules separate rebuilt
  payload from the loop's history and number the skill-folder rule; `skill_tester_harness/README.md`
  and the live-probe record point at `records/evidence/`; the I41 page and closure no longer list the
  removed `backups/`. No new check; procedure `1400/1400`; score `41/43`, red only on `consumer_run`
  (the third rehearsal is due).
- **2026-11-11 (v56).** I41 follow-up: the three `.agent` roots are named once, in `store-map.md` —
  `<R>/.agent` (research-root state), `<T>/.agent` (target store), `skill_tester_harness/` (tracked
  bench; raw runs in `<R>/.agent/tester_harness/runs/`) — and a consumer writes in its own roots,
  never here. `agent_roots` fails if the paragraph loses a root; `.agent/README.md` and the project
  rules repeat the map. The stale `SOURCES.md` backup is gone. Procedure `1400/1400`; 43 checks and
  26 probes, with `consumer_run` still asking for the third rehearsal.
- **2026-11-11 (v55).** Iteration I41: local state is organised by kind. `self-improvement.md` §I.6
  says one folder per artefact and no loose file at the state root; `.agent/README.md` maps
  `scorecards/`, `gates/`, `logs/`, `cycles/`, `tester_harness/proposals/`, `dev/`, `ci/`, `backups/`
  and `trash/` (disposable). `state_layout` fails a loose file, `loose_state_file` proves it; the
  278 MB trash tree is gone. Procedure `1400/1400`; 42 checks and 26 probes, with `consumer_run`
  correctly asking for the third rehearsal after six iterations.
- **2026-11-11 (v54).** Iteration I40: the skill is a procedure, not a project. `SKILL.md` §2 says
  it: no target code, fixture, harness or payload inside the skill folder; target artefacts in `<T>`,
  sources in `<R>/data/`, a tester harness a separate tool. A new `skill_not_project` check fails any
  unexpected entry under `SKILLS/research/`, and `project_inside_skill` proves it. Procedure
  `1400/1400`; checks `41/41`; probes `25/25`.
- **2026-11-11 (v53).** Iteration I39: the tester harness has a tracked home. `skill_tester_harness/`
  holds the live driver, the mocked probe, the `mini-agent` fixture and the rehearsal records;
  `.agent/tester_harness/proposals/` keeps the loop's decision history local and gitignored, and
  `.agent/tester_harness/runs/` the raw sandboxes. `render_proposal.py` and `eval_skill.py` read the
  local history and pass when it is absent; `consumer_run` reads the tracked records. README, §I.10,
  §I.14 and the store map name the new paths. Procedure `1400/1400`; checks `40/40`; probes `24/24`.
- **2026-11-11 (v52).** Iteration I38: an A4 page proves its answers. A row's `Q<n>` lines must equal
  the battery's sixteen ids, and `scripts/check_proposal.py` (new) fails a page with a missing field,
  id or decision line; `eval_skill.py` gains `proposal_must`, replaying a complete and a mutated page.
  Later evidence that moves the ranking is a round on the page, never a note beside it
  (`proposal.md` §4.2, `artifact-cycle.md` §3.6). A probe that mocks the model, network or clock is
  `inferred`, and the queue names an unrun probe before proposing (`artifact-cycle.md` §3.1,
  `self-improvement.md` §I.8). README's probe count `15 → 23`. Procedure `1400/1400`; checks `40/40`
  with `--probes`; probes `23/23`.
- **2026-11-11 (v51).** Iteration I37: the four leftovers, closed cheaply. `render_indices.py --run
  --report` resolves a relative path from the archive root, so a rehearsal no longer repeats the
  prefix; the text now says gates 1–2 inspect the repository and not the sandbox, that a TL;DR bullet
  is a claim and never a finding, and that a harness without a jail says so in `sandbox:`. Four
  ambiguities from two rehearsals, four one-line answers, no new check. Procedure `1400/1400`; checks
  `39/39` + probes `23/23`.
- **2026-11-11 (v50).** Iteration I36: who approved, and which text was read. An operator gate now
  names the person who passed it — a harness that answers its own question is recorded as `gate: auto`
  and the proposal keeps `operator: pending`, because rehearsal 2's harness did exactly that. A
  rehearsal record also carries `skill:` with the `version:` it read, so two visible copies of the
  procedure cannot be confused; `check:consumer_run` requires the field and rejects a line without a
  version, and a twenty-third probe strips it. Both records gained the version they actually ran.
  Checks `39/39` + probes `23/23`; procedure `1400/1400`.
- **2026-11-11 (v49).** Iteration I35: one research root per run. `store-map.md` now fixes `<R>` once
  per run and writes it in the anchor — the workspace's own archive when it has `SOURCES.md` and
  `data/`, otherwise the archive that ships the skill — so an agent improving a foreign codebase keeps
  one registry; and gate 3 refuses a front-matter pointer (`anchor:`, `proposal:`, `closure:`) that
  names a file which does not exist. Rehearsal 2 (a Longrun session against a five-file agent harness,
  one archive beside the target): fifteen sources stored and registered in `<R>`, anchor, proposal and
  plan in `<T>`, target code untouched, gate 3 green, and three harness-level ambiguities left as
  queue rows. Checks `39/39` + probes `22/22`; procedure `1400/1400`.
- **2026-11-11 (v48).** Iteration I34: the skill is tested by using it. The scorecard gains a sixth
  family, `use`: a batch of five iterations carries a rehearsal in which an agent that did not write
  the change runs the skill on an object in a sandbox, and gates 3–7 judge the artefact; the record is
  published under `SKILLS/research/rehearsals/` and `check:consumer_run` fails when it is older than
  five iterations or misses a field. The first rehearsal — a fresh subagent, one stored paper —
  produced a 139-line contract-shaped report and passed gate 3 on its first sandbox round, then had to
  guess four things the text does not settle (N16–N19). Fourteen lines paid by compression; procedure
  `1400/1400`. Checks `39/39` + probes `22/22`.
- **2026-11-11 (v47).** Iteration I33: the report contract is enforced, not only written. Gate 3 now
  requires the eight headings in order, refuses a body whose function words are not English, and
  refuses an absolute local path, for reports dated 2026-11-11 or later; `report.md` and A-G1 say
  which gate holds which clause, and a report without its run index fails gate 5. The longrun round-3
  report met none of the three and the gate stayed silent. Eleven lines added, four compressed — the
  procedure ends at `1400/1400`. Checks `38/38` + probes `21/21`.
- **2026-11-11 (v46).** Iteration I31: one home per path. The three cycle-artifact paths were written
  in `SKILL.md`, `artifact-cycle.md` and `store-map.md`; the map keeps them, the run sheet and the
  stage text name the file. Duplicated 8-word shingles `13 → 4`, the procedure stays `1396/1400` and
  every check passes. Checks `38/38` + probes `21/21`.
- **2026-11-11 (v45).** Iteration I30: a batch line the fetcher would skip fails before the fetch.
  `batch_lines` requires every non-comment line to be one of the three shapes `template/batches/
  example.txt` documents (`<id> <slug> <leaf>`, `web …`, `yt …`); 359 lines across 25 batches pass,
  and a stray line fails. `batch_dedupe` cannot see a line with no id and no URL, so the typo used to
  vanish at the only moment it is cheap to catch. A twenty-first probe proves it. Checks `38/38` +
  probes `21/21`.
- **2026-11-11 (v44).** Iteration I29: a TL;DR bullet carries its evidence. Gate 3 now fails a report
  dated 2026-11-11 or later whose summary bullet has neither a source key nor a backticked locator —
  the rule `store-map.md` already stated and nothing enforced; five bullets in three reports written
  today had neither and gained one. Thirty-five bullets across four recent reports are checked; a
  temporary removal fails the gate. Checks `37/37` + probes `20/20`.
- **2026-11-11 (v43).** Iteration I28: the shipped example obeys the contract it teaches.
  `check_sources.py` walks `template/data-example` as well as `data/`, so an edit to the one report a
  clone copies cannot ship a shape the gate rejects; the example passes unchanged and the gate prints
  `contract_checked=52`. The gate's line in `store-map.md` §5 names the new scope. Checks `37/37` +
  probes `20/20`.
- **2026-11-11 (v42).** Iteration I27: a row id belongs to its page's iteration, once. The closure and
  the ledger cite rows by id, and nothing tied `I27-1` to the page that holds it. `proposal_ids`
  requires `<iteration>-<n>` and rejects an id used on two pages; fifty-two ids, all tied. A twentieth
  probe (`row_id_from_another_iteration`) proves it. Checks `37/37` + probes `20/20`.
- **2026-11-11 (v41).** Iteration I26: every hard rule names its instrument. §I.13 lists the nine rules
  with `gate:N`, `check:NAME`, `script:FILE` or `judgement`; `rule_coverage` fails a missing rule or an
  instrument that does not resolve. Two rules — the append-only payload and no secrets — are
  `judgement`, said out loud. A nineteenth probe (`rule_without_instrument`) proves it. Procedure
  `1395/1400` lines. Checks `36/36` + probes `19/19`.
- **2026-11-11 (v40).** Iteration I25: `scripts/` holds the tools the procedure names, and nothing
  more. `named_scripts_exist` only proved the forward direction; a dead or undocumented tool passed
  while `README.md` forbids it in prose. `scripts_named` fails a `.py`/`.sh` under `scripts/` that the
  procedure never names; fourteen on disk, none unnamed. An eighteenth probe (`unnamed_script`)
  proves it. Checks `35/35` + probes `18/18`.
- **2026-11-11 (v39).** Iteration I24: the changelog is checked as a sequence. `changelog_version`
  compared only the newest heading, so a duplicated or swapped entry left the top right and the
  history wrong. `changelog_sequence` requires the `(vN)` headings to descend by one from the
  front-matter version; today `v39 … v2`, 38 entries. A seventeenth probe
  (`changelog_duplicate_version`) proves it. Checks `34/34` + probes `17/17`.
- **2026-11-11 (v38).** Iteration I23: a page's name and its iteration cannot disagree.
  `prediction_ledger` reads the iteration from the front matter while the ledger row is keyed by the
  filename, so a renamed or copied page would be scored under the wrong iteration. The new
  `proposal_identity` check requires `<date>_i<NN>.md` and a matching `date:`/`iteration:` pair; a
  sixteenth probe (`iteration_filename_mismatch`) proves it. Checks `33/33` + probes `16/16`.
- **2026-11-11 (v37).** Iteration I22: the table rule reaches the proposal pages. `markdown_tables`
  scanned only the procedure, README and SCOPE, while `proposals/` grew twelve pages and a ledger, all
  with compact separators — the same preview defect I9 fixed, one page away. The check now scans every
  `proposals/*.md` and the thirteen compact separators are normalised. Checks `32/32` + probes `15/15`.
- **2026-11-11 (v36).** Iteration I21: a malformed proposal row fails instead of disappearing.
  `proposal_rows` required `len(cells) > max(index)` and skipped a short row, so an accepted row with a
  missing proof could pass; the row's cell count must now equal the header's. A fifteenth probe
  (`short_proposal_row`) proves it. Checks `32/32` + probes `15/15`.
- **2026-11-11 (v35).** Iteration I20: the generated HTML is link-checked. `check_links.py` resolves
  `href`/`src` in curated HTML outside the payload — the proposal pages and their index — and fails a
  missing target; 9 links, 0 broken today, and a temp root with a broken href fails.
- **2026-11-11 (v34).** Iteration I19: the report contract is gated in the payload. `check_sources.py`
  fails a report without the six front-matter fields, with a date that does not match its filename, or
  with a confidence outside `high | medium | low | partial`. Five of 51 reports broke it; all five are
  fixed as metadata (two 2026-10-14 reports, one longrun upgrade report, its round 2, and one
  confidence value). A synthetic bad report fails the gate.
- **2026-11-11 (v33).** Iteration I18: cost has a ceiling. `cost_budget` fails above `1400` procedure
  lines, `700` question-door lines, `1100` artifact-door lines or `380` self-improvement lines; §I.3
  says a crossed ceiling is a finding, and the next iteration compresses before it adds. Current
  `1369/657/1041/347`. Checks `32/32` + probes `14/14`.
- **2026-11-11 (v32).** Iteration I17: the batch files are checked for repeats. `batch_dedupe` fails
  when one arXiv id or URL appears in two batches, which is how a second fetch of the same source slips
  in; the registry is the outcome of the batches, so it cannot judge them. 25 batches, 358 keys, 0
  repeats today; a fourteenth probe adds one and fails. Checks `31/31` + probes `14/14`.
- **2026-11-11 (v31).** Iteration I16: portability is checked, not only audited. A fresh clone built
  with `git archive` passed all seven gates and `29/29`; `no_local_paths` now fails when a published
  file names an absolute `/home/`, `/Users/` or `C:\\` path, and a thirteenth probe appends one to the
  README. Checks `30/30` + probes `13/13`.
- **2026-11-11 (v30).** Iteration I15: the loop predicts before it changes. `self-improvement.md` §I.12
  requires one falsifiable prediction per iteration, scored in `proposals/LEDGER.md` as `yes`,
  `partial` or `no`; a miss is a finding. `prediction_ledger` fails a page from I15 on with no scored
  row; a twelfth probe proves it. The ledger measures decision quality, the scorecard the artifact.
  Checks `30/30` + probes `12/12`.
- **2026-11-11 (v29).** Iteration I14: elasticity under rigor. `self-improvement.md` §I.11 allows one
  bounded `probe` per iteration — reversible, no check weakened, and it must buy the measurement that
  would rank it next time; a plateau is the signal to spend it. `proposal_rows` enforces one probe and
  requires its proof, metric and rollback; `proposal_index` checks that the generated `INDEX.html`
  lists every page; an eleventh probe (`probe_without_measurement`) proves the path. `SCOPE.md` §2
  states the hinge. Checks `28/28` + probes `11/11`.
- **2026-11-11 (v28).** Iteration I13: the proposal page is checked, not only described. `proposal_rows`
  fails an accepted row without a proof or with `not measured` as its metric, and a page with no
  accepted row; a tenth mutation probe (`proposal_without_proof`) proves the check can fail. §I.10
  names the check. Checks `27/27` + probes `10/10`.
- **2026-11-11 (v27).** Iteration I12: duplicate identity is checked after the fetch. `check_sources.py`
  fails when two rows share an arXiv id, a canonical URL or a `urls/<stem>/` folder; `storage.md` §1.7
  states the rule, and `report.md` §6 states that the tree grows from the question — a new leaf is
  created under the nearest parent, never a source forced into an existing leaf. Verified on the real
  registry (321 rows, 0 duplicates) and on a synthetic duplicate (2 findings).
- **2026-11-11 (v26).** Iteration I11: the loop writes a proposal to itself. `self-improvement.md`
  §I.10 defines generation (one page per iteration, rows with status, subject, proof, metric,
  rollback and falsifier), representation (canonical Markdown, `render_proposal.py` HTML with
  `--check`) and application (only an `accepted` row lands; the closure cites its ids). Proposals are
  published under `SKILLS/research/proposals/`; `check_skills.sh` runs the render check and the
  scorecard gains `self_proposal_contract`. Checks `26/26` + probes `9/9`.
- **2026-11-11 (v25).** Iteration I10: the loop names the decisions it owns. `self-improvement.md`
  gains §I.9, a five-level ladder — L1 execution, L2 strategy, L3 experience, L4 environment, L5
  meta — and the evidence rule: a level is claimed only when a closed cycle shows the decision was
  made and kept without the operator, so editing the procedure is not automatically L5. The scorecard
  gains `autonomy_ladder`. Sources for the mechanism are registered as `S-2026-11-11-011 … -014`
  (AIDE², AREX, HyperAgents, The Last AI Built by Humans). Checks `25/25` + probes `9/9`.
- **2026-11-11 (v24).** Iteration I9, no-quota and renderability. `SCOPE.md` no longer says "minimum
  four": the operator set four as the initial floor, the method encodes no number and pauses on a
  plateau or a budget; the definition of done follows. All 31 compact Markdown table separators in
  the published docs and the template were expanded to `| --- | --- |` (18 files), because a strict
  preview dropped or mangled them; `markdown_tables` now fails a compact separator. Checks `23/23` +
  probes `9/9` = `24/24`.
- **2026-11-11 (v23).** Iteration I8: the loop says how it continues. `self-improvement.md` gains
  §I.8 — every A6 leaves a ranked `06-next.md` queue with a falsifier and a reopen condition; a
  process iteration closes without a new dated report, a research iteration writes one; the loop has
  no terminal "done", only a plateau or a budget pause, both reopenable; self-modification is allowed
  everywhere except storage/payload, publication scope and credentials. The scorecard gains
  `continuation_protocol` and the drift suite gains `version_drift` and `tool_in_agent` (9 probes).
  Checks `22/22` + probes `9/9` = `23/23`.
- **2026-11-11 (v22).** Iteration I7, systematicity. `self-improvement.md` gains §I.7: one iteration
  is one atomic, revertable commit; a useful tool is officialized from `.agent/` scratch to
  `scripts/` before it is relied on; version, changelog and scorecard move together; one branch per
  loop, merged to `main` only green. `agent-repo-workflow` gains a commit-granularity rule (one
  logical change, no formatting with behaviour, the body names the verification). The scorecard
  gains `changelog_version` (front matter and changelog agree) and `tools_official` (the procedure
  names no `.agent/dev` tool). `SCOPE.md` §2 now carries the ratchet: external memory,
  standardization, instrumentation, division of labour, reproducibility, verification, leverage,
  path dependence. Checks `21/21`, probes `7/7`.
- **2026-11-11 (v21).** Iteration I6: a second history-free reader, one high and four medium findings.
  A missing `SOURCES.md` no longer passes two gates when `data/MANIFEST.tsv` proves the archive is
  populated; a row with no `local copy` path is now a problem, not an unchecked row. `render_indices
  --check` now validates the run indexes it claimed to check (exists, lists its report, names only
  on-disk paths, carries the report's keys) — which exposed **46 reports without an index**; all were
  generated by the script. The shipped example index was regenerated from the current generator, so
  the promised example is reproducible. The success criterion no longer depends on the gitignored
  local rule: `README.md` plus the published skill is the reproduction set. Script docstrings now
  cite skill sections instead of dead rule numbers, and `section_refs_resolve` scans `scripts/` too.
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
