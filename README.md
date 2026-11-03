# Research Archive

A source-grounded research archive: every report is a dated Markdown file, every number in it
points at a source registered in [`SOURCES.md`](SOURCES.md), and every quoted source has a
readable copy under `data/sources/`.

## Layout

```
Reserach/
├── README.md                     this file
├── SOURCES.md                    source registry + dedupe ledger (read before any research)
├── data/                         ALL payload lives here
│   ├── reports/                  the report taxonomy — physical home of every report;
│   │                             each leaf has a generated sources/ view + _SOURCES.md
│   │   ├── AI/Harness/…  AI/LLMs/…  ML_Methods/…
│   │   ├── Medical/…  Software_Engineering/…  Robotics_Physical_AI/…
│   │   ├── Data_Knowledge_Systems/…  Systems_Infrastructure/…
│   │   └── Science/…  Policy_and_Society/…  Business/…
│   └── sources/
│       ├── papers/               curated PDFs + pdftotext companions + MANIFEST.tsv
│       ├── web/                  snapshots of official pages
│       ├── transcripts/          one symlink per transcript into ~/Transcriptions, by leaf
│       └── weknora/              KB collections: mirror + code-checkout links + README
├── scripts/                      tooling — outside data/
│   ├── fetch_sources.sh          reads scripts/batches/*.txt (idempotent acquisition)
│   ├── batches/                  acquisition lists: `<arxiv-id> <slug>` or `web <slug> <url>`
│   ├── discover_arxiv.py         arXiv discovery + sweep of data/ (NEW vs PRESENT)
│   ├── weknora_export.py         WeKnora: inventory / download+dedupe / map-to-checkouts
│   ├── links.sh                  recreate the machine-local pointer symlinks
│   ├── link_transcripts.py       link ~/Transcriptions into data/sources/transcripts/
│   ├── check_skills.sh           SKILLS/ validator
│   ├── check_links.py            internal link + symlink validator
│   ├── check_sources.py          registry: cited keys, local copies, duplicates
│   └── render_indices.py         leaf source views + per-run _index.md
├── SKILLS/                       canonical procedures (owned here or symlinked to their owner)
├── config/                       weknora_map.json (harness → local checkout)
├── .trae/rules/project_rules.md  the rules an agent must follow
└── .agent/                       agent state: HANDOFF.md, trash/ (gitignored)
```

Payload in `data/`, tooling in `scripts/`, rules in `.trae/`, agent state in `.agent/`. Nothing
duplicated across those four.

## Where the raw sources are

"Raw source" means the bytes of a primary document, not a citation. **One file reconstructs the whole
archive: [`SOURCES.md`](SOURCES.md).** It holds two tables — the curated registry (one row per
source: title, canonical URL, local copy, recipe, report, status) and, as its last section, a
generated **byte ledger** (one row per raw file: path(s), size, sha256, URL, fetch date, recipe),
covering papers, web snapshots, every transcript pointer and every versioned KB index. Below that is
where those bytes physically sit.

| layer | path | what it is | current |
|---|---|---|---|
| the files | `data/sources/papers/<slug>_<arxivid>.pdf` + `.txt` | the paper and its `pdftotext -layout` companion | 58 + 58 |
| the files | `data/sources/web/<date>_<slug>.html` | snapshot of an official page | 5 |
| the files | `data/sources/transcripts/<leaf>/<file>` | symlink into `~/Transcriptions` (pointer, no bytes here) | 35 |
| the files | `data/sources/weknora/<kb>/` | KB mirror: `_INDEX.md`/`_INDEX.json` versioned, payload gitignored | 2 collections |
| **byte ledger** (generated) | `data/sources/papers/MANIFEST.tsv` | one row per fetched file: `arxiv_id, slug, pdf, bytes, sha256, source_url, fetched_at` | 63 rows |
| **curated registry** | `SOURCES.md` | one row per source: `key, type, source, canonical url, local copy, acquired via, used by, status` | 73 rows |
| **acquisition recipes** | `scripts/batches/*.txt` | `<arxiv-id> <slug>` or `web <slug> <url>`; what `fetch_sources.sh` replays | 2 files |

`SOURCES.md` is the document you hand to someone with an empty machine: registry + ledger + the
recipe in every row. `MANIFEST.tsv` is only the renderer's input — `scripts/render_sources.py`
writes the ledger from it, CI runs `render_sources.py --check` and fails on a stale block. Never
edit the ledger by hand; never edit `MANIFEST.tsv` at all.

```bash
grep '^| S-' SOURCES.md                      # the curated registry
sed -n '/BEGIN GENERATED/,/END GENERATED/p' SOURCES.md   # the byte ledger
python3 scripts/render_sources.py            # refresh the ledger after an acquisition
```

## Repository

Branch `main`, private remote `origin` = <https://github.com/jagones84/research-archive>. CI
(`.github/workflows/checks.yml`) runs the skills validator, the link validator, the source-registry
validator and the manifest check on every push.

- **Git writes run on the DGX**, never from Windows:
  `ssh dgx "git -C /home/jagones/Repositories/Reserach status --short"`. A Windows `git add`
  resolves symlinks into copies and would pull the transcript archive and the skill repos in.
- **Pointer trees are machine-local and gitignored** (`data/sources/transcripts/`,
  `.trae/skills/`, the symlinked `SKILLS/*`, the WeKnora payload). Recreate them with
  `scripts/links.sh` and the two `weknora_export.py` commands in `data/sources/weknora/README.md`.
- `core.autocrlf=false` + `.gitattributes` (`* -text`): no line-ending conversion, ever.

## Report contract

Every report is one Markdown file at `data/reports/<taxonomy leaf>/YYYY-MM-DD_<slug>.md` and
carries:

- front-matter: `title, date, topic, question, type, sources, confidence, supersedes`
- **Scope and method** — what was searched, what was excluded, and why
- **Findings** — prose, every claim carrying its `S-…` key
- **Evidence table** — one row per source, with the metric name next to every number
- **Negative and contradicting evidence** — mandatory, never empty
- **Open questions** and a **Coverage** note (new / reused / excluded, WeKnora used or not)
- a generated run index `YYYY-MM-DD_<slug>_index.md` with every retrieved and generated path
- the leaf view: `sources/` symlinks plus `_SOURCES.md`, both generated by
  `scripts/render_indices.py`

## Transcripts

`~/Transcriptions` is the canonical archive (where the yt-whisper skill writes) and is never
modified. This repo keeps **one** link per transcript, in the sources store:

```
data/sources/transcripts/<leaf>/<file>.txt   -> symlink to ~/Transcriptions/<Category>/<file>.txt
```

- no `transcripts` folder is ever created under `data/reports/` — a report cites the path;
- `config/transcripts_map.json` decides the leaf (category defaults + per-file overrides);
- unclassified topics go to `data/sources/transcripts/_inbox/`;
- two archive copies of the same video collapse to one link (`duplicate-content`);
- the tree is gitignored; the mapping file is versioned, so placement is reproducible.

## Rules of the road

1. Primary sources only; a blog is a lead, never the owner of a claim.
2. No local copy → no number and no quote in a report.
3. `SOURCES.md` is updated *before* the report is saved. Reuse beats re-research.
4. Transcripts are read in place through `data/sources/transcripts/` symlinks; `~/Transcriptions`
   is never modified.
5. WeKnora ingestion is opt-in only, on explicit request. Mirroring *out* of WeKnora is allowed.
6. `data/sources/` is append-only: corrections create a new dated file, never an in-place edit.
7. Every source row in `SOURCES.md` is **rebuildable from zero**: a resolvable `canonical url`, the
   in-repo `local copy`, and the `acquired via` batch file or script that recreates it. This holds
   for papers, official pages and YouTube transcripts alike.
8. Sources are physically flat and append-only; a report leaf carries a **generated** `sources/`
   view and `_SOURCES.md`, never a copy. `python3 scripts/render_indices.py` rebuilds both.
9. `README.md` and `.trae/rules/project_rules.md` are updated in the same commit as any change to
   layout, scripts or policy — see the next section.

## Rebuild from zero

`SOURCES.md` is the recipe, not just a citation list. On an empty machine:

```bash
# 1. code and knowledge
git clone git@github.com:jagones84/research-archive.git Reserach && cd Reserach

# 2. machine-local pointer trees (transcripts, symlinked skills) — gitignored by design
bash scripts/links.sh

# 3. every curated reading copy, from the batch files that produced them
bash scripts/fetch_sources.sh                       # all of scripts/batches/*.txt
bash scripts/fetch_sources.sh --batch scripts/batches/2026-11-01_harness-oct-wave.txt

# 4. transcript pointers (the canonical .txt files stay in ~/Transcriptions)
python3 scripts/link_transcripts.py --apply

# 5. optional knowledge-base mirrors (WeKnora, on request only)
python3 scripts/weknora_export.py download --kb <kb-id> --dest data/sources/weknora/<slug> \
    --dedupe-roots /home/jagones/Repositories /home/jagones/Transcriptions

# 6. leaf source views and generated indexes
python3 scripts/render_indices.py

# 7. prove the archive is consistent
bash scripts/check_skills.sh && python3 scripts/check_links.py && python3 scripts/check_sources.py
```

To add a source: append one line to a batch file (`<arxiv-id> <slug>` or `web <slug> <url>`), run
step 3, then add the `S-…` row. Never download by hand — a source with no batch line cannot be
rebuilt. Web snapshots are dated by their fetch day; set `DATE=YYYY-MM-DD` to recreate a historical filename.

## Documentation is a deliverable

Both `README.md` and `.trae/rules/project_rules.md` are **outputs of every research run**, updated
from what the run actually taught. A lesson that stays only in `.agent/HANDOFF.md` is lost at the
next context reset.

| file | owns | does not hold |
|---|---|---|
| `README.md` (this file) | the map: tree, every script and its command, rebuild-from-zero, this promise | the step-by-step research procedure |
| `.trae/rules/project_rules.md` | the contract: T0→T8, gates 1-14, evidence and registry policy | command reference, file tree |
| `SOURCES.md` | the registry: one rebuildable row per source | findings |
| `.agent/HANDOFF.md` | state of the last run: done, failed, next | anything needed to *re-do* the work |

Rule of thumb: if this README plus the rules cannot reproduce the last run, the documentation is
incomplete. Bump the rules header version and add a changelog entry in the same commit.
