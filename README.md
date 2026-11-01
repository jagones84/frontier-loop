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
│   ├── reports/                  the report taxonomy — physical home of every report
│   │   ├── AI/Harness/…  AI/LLMs/…  ML_Methods/…
│   │   ├── Medical/…  Software_Engineering/…  Robotics_Physical_AI/…
│   │   ├── Data_Knowledge_Systems/…  Systems_Infrastructure/…
│   │   └── Science/…  Policy_and_Society/…  Business/…
│   └── sources/
│       ├── papers/               curated PDFs + pdftotext companions + MANIFEST.tsv
│       ├── web/                  snapshots of official pages
│       ├── transcripts/          1:1 mirror of ~/Transcriptions (symlinks, no copies)
│       └── weknora/              KB collections: mirror + code-checkout links + README
├── scripts/                      tooling — outside data/
│   ├── fetch_sources.sh          arXiv PDFs, web snapshots, transcript pointers (idempotent)
│   ├── weknora_export.py         WeKnora: inventory / download+dedupe / map-to-checkouts
│   ├── links.sh                  recreate the machine-local pointer symlinks
│   ├── link_transcripts.py       merge ~/Transcriptions into the tree (symlinks only)
│   ├── check_skills.sh           SKILLS/ validator
│   └── check_links.py            internal link + symlink validator
├── SKILLS/                       canonical procedures (owned here or symlinked to their owner)
├── config/                       weknora_map.json (harness → local checkout)
├── .trae/rules/project_rules.md  the rules an agent must follow
├── Transcriptions                mount → ~/Transcriptions (external archive, gitignored)
└── .agent/                       agent state: HANDOFF.md, trash/ (gitignored)
```

Payload in `data/`, tooling in `scripts/`, rules in `.trae/`, agent state in `.agent/`. Nothing
duplicated across those four.

## Repository

Branch `main`, private remote `origin` = <https://github.com/jagones84/research-archive>. CI
(`.github/workflows/checks.yml`) runs the skills validator, the link validator and the manifest
check on every push.

- **Git writes run on the DGX**, never from Windows:
  `ssh dgx "git -C /home/jagones/Repositories/Reserach status --short"`. A Windows `git add`
  resolves symlinks into copies and would pull the transcript archive and the skill repos in.
- **Pointer trees are machine-local and gitignored** (`Transcriptions`, `data/sources/transcripts/`,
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

## Transcripts

`~/Transcriptions` is the canonical archive (where the yt-whisper skill writes) and is never
modified. This repo holds **one** link tree, built by `scripts/link_transcripts.py`:

```
data/sources/transcripts/<leaf>/<file>.txt   -> symlink to ~/Transcriptions/<Category>/<file>.txt
data/reports/<leaf>/transcripts              -> symlink to the folder above
```

- **one** symlink per transcript, filed under the research leaf that owns its topic;
- the reports folder gets a **directory** symlink, so the transcript shows up next to the report
  that discusses it without a second copy of the link;
- `config/transcripts_map.json` decides the leaf (category defaults + per-file overrides);
- a transcript with no classified topic goes to `_inbox` (in both views) — visible, not silent;
- two archive copies of the same video collapse to one link (`duplicate-content`);
- both trees are gitignored; the mapping file is versioned, so placement is reproducible.

Canonical categories (`~/Transcriptions/Technology/AIHarness`, `…/Medical`, …) stay untouched: our
tree is a *research* view, not a mirror of the archive.

## Rules of the road

1. Primary sources only; a blog is a lead, never the owner of a claim.
2. No local copy → no number and no quote in a report.
3. `SOURCES.md` is updated *before* the report is saved. Reuse beats re-research.
4. Transcripts are read in place through `data/sources/transcripts/` symlinks; `~/Transcriptions`
   is never modified.
5. WeKnora ingestion is opt-in only, on explicit request. Mirroring *out* of WeKnora is allowed.
6. `data/sources/` is append-only: corrections create a new dated file, never an in-place edit.
