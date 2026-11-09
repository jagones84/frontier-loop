# The workflow, in one place

This file is the map. It names **every official file**, what it is for, and **when** to open it in
the two entry tracks. If a file is not listed here, it is not part of the workflow.

> **Working state vs history.** Files under `.agent/` are machine-local working state and are
> gitignored: the handoff, the cycle workspaces, the plans and the reports index live there and are
> not history. `.agent/trash/` is scratch — patch scripts, fragments, diffs, deleted drafts. Nothing
> official ever lives in trash, and anything in it can be deleted without losing work.

## 1. The two entry tracks

```mermaid
flowchart LR
  subgraph Q["Question-first track — project_rules.md section 2"]
    direction LR
    T0["T0 Scope<br/>question + window"] --> TX["T1–T7<br/>discover · dedupe · store · read · key"] --> T8["T8 Report<br/>+ quality gates 1–18"]
  end
  subgraph A["Artifact-first track — anchored-research.md sections 2–8"]
    direction LR
    A0["A0 Anchor brief<br/>+ gap ledger"] --> A1["A1 Seed portfolio<br/>5–9 seeds"] --> A2["A2 Ground<br/>corpus + retrieval log"] --> A3["A3 Anchored report<br/>+ novelty ledger"] --> A4["A4 Proposal<br/>one page, rounds"] --> A5["A5 Implement<br/>in the target"] --> A6["A6 Closure note<br/>= the next anchor"]
  end
  ART["Artifact<br/>codebase · document · dataset · running system · docs site"] --> A0
  T0 --> TX
  A2 -.->|"same retrieval protocol, same store"| TX
  TX -.->|"each cluster enters at G1"| T8
  A6 -.->|"the implemented artifact becomes the next anchor"| A0
  T8 --> OUT["Durable output<br/>data/.../reports/ + SOURCES.md row"]
  A3 --> OUT
```

The tracks share storage, citations and the quality gates; they differ only in where the question
comes from and in whether a proposal follows. A cycle that stops at A3 is a **landscape**, not a
cycle.

## 2. A4, in detail — the one page, the rows, the decision

The fields, the ranking and the mode threshold are defined in
[`.trae/rules/proposal-report.md`](.trae/rules/proposal-report.md); this diagram is the flow it
describes.

```mermaid
flowchart TD
  IN["Rows from A3<br/>seeds that survived"] --> MODE{"Any row touches a gate,<br/>is irreversible, costs > 1 day,<br/>spends money, or rests on<br/>an unreproduced claim?"}
  MODE -->|no| STD["Standard row<br/>12 fields"]
  MODE -->|yes| FULL["Full mode<br/>phases 0–7 + battery A–K<br/>Appendix A / B / C"]
  STD --> RANK["Six-axis ranking<br/>impact + evidence + reversible<br/>− entropy − blast − depends"]
  FULL --> RANK
  RANK --> PAGE{"Does a page already<br/>exist for this topic?"}
  PAGE -->|yes| ROUND["Append a round<br/>new rows · own decision · own plan"]
  PAGE -->|no| NEW["New page in the target's<br/>proposal store"]
  ROUND --> DEC["Operator decision<br/>operator: ids | operator: pending"]
  NEW --> DEC
  DEC --> PLAN["Dated plan<br/>one item per commit"]
  PLAN --> IMPL["A5 implementation<br/>target's own rules"]
  IMPL --> CLOSE["A6 closure note"]
  CLOSE -.->|"next anchor"| IN
```

## 3. Official files — what each one is for, and when

### Rules and map (read before acting)

| file | what it owns | open it when |
|---|---|---|
| [`.trae/rules/project_rules.md`](.trae/rules/project_rules.md) | storage, dedupe, evidence, taxonomy, the report contract, quality gates 1–18, the T0→T8 track | always first; and every time you store, cite or publish a report |
| [`.trae/rules/anchored-research.md`](.trae/rules/anchored-research.md) | the A0→A6 loop, the anchor brief, the seed portfolio, the cycle gates, and what A4 adds to the proposal contract | whenever the input is an artifact |
| [`.trae/rules/proposal-report.md`](.trae/rules/proposal-report.md) | the A4 contract for any target: target adapter, one page per topic and rounds, the twelve-field row, five subject grammars, six-axis ranking, R0–R5, standard/full mode, decision block, checks P1–P6 | before a proposal is written or accepted, anchored run or not |
| [`.trae/rules/scientist-world.md`](.trae/rules/scientist-world.md) | the nested project's boundaries and states | only when the target is `scientist-world/` |
| [`README.md`](README.md) | the short map, the rebuild-from-zero sequence, the sync question | first contact with the repo |
| [`WORKFLOW.md`](WORKFLOW.md) | this file: the whole workflow, every official file, the diagrams | when you are unsure what to open next |

### Procedures (skills)

| file | stage | open it when |
|---|---|---|
| [`SKILLS/research/SKILL.md`](SKILLS/research/SKILL.md) | T0→T8, and A2–A3 | you have a question, or a seed to ground |
| [`SKILLS/anchored-research/SKILL.md`](SKILLS/anchored-research/SKILL.md) | A0→A6 | you have an artifact; it holds the templates and the 75-question battery |
| [`SKILLS/agent-repo-workflow/SKILL.md`](SKILLS/agent-repo-workflow/SKILL.md) | A0, A5, A6 | reading a codebase read-only, deciding what belongs in a commit, the handoff |
| [`SKILLS/ingest-arxiv-pdfs/SKILL.md`](SKILLS/ingest-arxiv-pdfs/SKILL.md) | A2, T3 | a paper must enter the store without duplication |
| [`SKILLS/scientist-world/SKILL.md`](SKILLS/scientist-world/SKILL.md) | target project | the target is `scientist-world/` |
| `SKILLS/external/brainstorming` | A1 | you need divergence before convergence |
| `SKILLS/external/writing-plans` | A4→A5 | the accepted rows need an executable plan |
| `SKILLS/external/source-driven-development` | A0, A2, A5 | every decision must be grounded in the artifact itself |
| `SKILLS/external/systematic-debugging` | A5 | a result fails and the cause is not obvious |
| `SKILLS/external/verification-before-completion` | A5, A6 | before claiming anything is done |

The `SKILLS/external/` entries are machine-local symlinks recreated by [`scripts/links.sh`](scripts/links.sh);
they are procedures, never sources, and never get an `S-…` row.

### Retrieval tools (scripts)

| script | when |
|---|---|
| [`scripts/discover_arxiv.py`](scripts/discover_arxiv.py) | A2/T1: query arXiv and refuse to re-surface anything already stored |
| [`scripts/fetch_sources.sh`](scripts/fetch_sources.sh) | A2/T3: fetch a batch into `sources/urls/<stem>/` (PDF + `.txt` + `url.txt`) |
| [`scripts/pdf_to_md.py`](scripts/pdf_to_md.py) | A2/T3: the `archive-markdown/1` structural copy (headings, tables, figures) |
| [`scripts/md_format.py`](scripts/md_format.py) | A2/T3: normalise any structural copy to `archive-markdown/1` |
| [`scripts/backfill_docling.py`](scripts/backfill_docling.py) | maintenance: repair legacy copies |
| [`scripts/link_transcripts.py`](scripts/link_transcripts.py) | A2: link a spoken source in place, never copy it |
| [`scripts/weknora_export.py`](scripts/weknora_export.py) | A2: the notebook mirror, read-only |

### Generated ledgers (never hand-edited)

| file | produced by | read it when |
|---|---|---|
| [`data/MANIFEST.tsv`](data/MANIFEST.tsv) | [`scripts/render_manifest.py`](scripts/render_manifest.py) | you need bytes, sha256, or the owning leaf |
| [`data/CYCLES.tsv`](data/CYCLES.tsv) | [`scripts/render_cycles.py`](scripts/render_cycles.py) | you need the anchored handoff: report → anchor → target → proposal |
| `data/<leaf>/sources/_INDEX.tsv`, `_SOURCES.md` | [`scripts/render_indices.py`](scripts/render_indices.py) | you need the leaf view of the sources |
| [`SOURCES.md`](SOURCES.md) | registry hand-curated; byte ledger by [`scripts/render_sources.py`](scripts/render_sources.py) | before any retrieval (dedupe), and when citing |

### Checks (the gate)

| script | proves |
|---|---|
| [`scripts/check_skills.sh`](scripts/check_skills.sh) | every skill is well formed, no duplicate copies, every rule→skill link resolves |
| [`scripts/check_links.py`](scripts/check_links.py) | every markdown link and symlink resolves |
| [`scripts/check_sources.py`](scripts/check_sources.py) | every registry row has a local copy, every cited key exists |
| `render_manifest.py --check`, `render_indices.py --check`, `render_cycles.py --check` | the generated files are current |

All seven run in CI: [`.github/workflows/checks.yml`](.github/workflows/checks.yml).

### Working state (gitignored, not history)

| path | what it holds |
|---|---|
| `.agent/HANDOFF.md` | where the last session stopped, what is open, the traps |
| `.agent/cycles/<date>_<slug>/` | one anchored run: `00-anchor.md`, `01-seeds.md`, `02-retrieval.md`, and — only when this archive is the target — `03-proposal.md` and `05-closure.md` (the latter mirrors `<T>/.agent/docs/research/<D>_<slug>-closure.md`) |
| `.agent/plans/` | dated plans that are not the target's own |
| `.agent/trash/` | scratch only: patch scripts, fragments, diffs. Safe to delete |
| `<target>/.agent/docs/research/*-anchor.md` | the anchor brief, when the target is another project |
| `<target>/.agent/docs/proposals/*` | the proposal page or round, in the target's own store |

## 4. What to open, by the task in front of you

| if the task is… | open first | then |
|---|---|---|
| "answer this question" | `project_rules.md` §2 | `SKILLS/research/SKILL.md` |
| "look at this codebase/document and find what is worth researching" | `anchored-research.md` §2 | `SKILLS/anchored-research/SKILL.md` §1 |
| "turn these findings into changes" | `proposal-report.md` | `SKILLS/anchored-research/SKILL.md` §5 (full mode if any row qualifies) |
| "execute what was accepted" | the target's rules | `SKILLS/external/writing-plans`, then the target's own procedure |
| "store this paper" | `project_rules.md` §4 | `scripts/fetch_sources.sh` → `scripts/pdf_to_md.py` → `SOURCES.md` row |
| "did we already research this?" | `SOURCES.md` | `scripts/discover_arxiv.py` |
| "is the archive consistent?" | `project_rules.md` §12 | the check scripts, or CI |
| "where did the last session stop?" | `.agent/HANDOFF.md` | `data/CYCLES.tsv` |

## 5. The gates, in one line each

| gate | stage | it passes when |
|---|---|---|
| G1–G6 | T0→T8 | scope fixed, sources keyed and stored, report written to contract, cited, deduped |
| A-G1 | A0 | every claim about the artifact has a locator in its class's grammar; inferences are labelled |
| A-G2 | A1 | 5–9 seeds, ≥3 gap classes, a falsifier each, the choice recorded (`operator:` or pending) |
| A-G3 | A2 | corpus keyed, deduped, logged; coverage floor met or the gap named |
| A-G4 | A3 | nearest prior work per surviving seed; negative section non-empty |
| A-G5 | A4 | located subject per row, impact map, proof, evidence level, metric, rollback, plan path, recorded decision; checks P1–P6 of `proposal-report.md` §10 pass |
| A-G6 | A5 | the class's acceptance evidence and its protocol are on disk, and the target's row points at them |
| A-G7 | A6 | the closure names the verdict, the result path, the commit or the new version, and the next anchor |
| 1–18 | always | `project_rules.md` §12 |

## 6. The daily sequence

```text
1  read .agent/HANDOFF.md                        (where we are)
2  pick a track                                   question → project_rules §2
                                                  artifact → anchored-research §2
3  run the stage's procedure                      SKILLS/…
4  write the artifact the stage owes              brief · seeds · retrieval log · report · page
5  run the seven gates                            bash scripts/check_skills.sh; python3 scripts/check_*.py; the four render_* --check
6  commit one change, then push                   git add <files>; git commit; bash scripts/push.sh
7  update .agent/HANDOFF.md and data/CYCLES.tsv    (the handoff is the next session's first read)
```

## 7. Rules of the map

- One fact, one home: storage and citations are `project_rules.md`; the loop is `anchored-research.md`;
  the procedure is the matching `SKILLS/…`; the generated ledgers are never edited by hand.
- The archive owns the **method**; the target owns the **store**, its local values and the
  implementation. The archive never edits another project's code.
- A blank in an artifact is better than a guess: `not verified`, `operator: pending`, `location not
  found — grep <term>` are all valid cells.
- Skills and rules and READMEs stay synced. `WORKFLOW.md` is part of that test: if a file moves and
  this page is not updated, the page is wrong.
