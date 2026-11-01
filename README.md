# Research Archive

A source-grounded research archive: every report is traceable to primary sources whose
reading copies live in this repository.

Start here:

| I want to… | Read |
|---|---|
| understand the rules an agent must follow | [.trae/rules/project_rules.md](.trae/rules/project_rules.md) |
| know whether a source was already researched | [SOURCES.md](SOURCES.md) |
| find a report | the topic taxonomy below |
| know what the last agent was doing | `.agent/HANDOFF.md` (local only, gitignored) |

## Layout

```
Reserach/
├── SOURCES.md                    source registry + dedupe ledger (read before research)
├── _sources/                     raw reading copies (never edited, never rewritten)
│   ├── papers/                   <slug>_<arxivid>.pdf + .txt (pdftotext -layout)
│   │   └── MANIFEST.tsv          generated: sha256, bytes, url, fetched_at
│   ├── web/                      <YYYY-MM-DD>_<slug>.html snapshots of official pages
│   ├── transcripts/              symlinks into ~/Transcriptions (zero-copy)
│   └── weknora/<kb-slug>/        mirror of a WeKnora KB, ordered, `_INDEX.md` per collection
├── scripts/fetch_sources.sh      idempotent acquisition (arXiv PDFs + web + transcript links)
├── scripts/weknora_export.py     WeKnora KB mirror (inventory / download / dedupe-as-symlink)
├── scripts/links.sh              recreate the machine-local pointer symlinks
├── scripts/check_skills.sh       validate SKILLS/ (resolution, front-matter, syntax, rules)
├── AI/ Medical/ Software_Engineering/ …   report taxonomy (see rules § Topic routing)
└── .agent/                       agent state: HANDOFF.md, trash/ (gitignored)
```

## Repository

This folder is the repository itself: branch `main`, root commit `0642b17`.

- **Git writes run on the DGX**, never from Windows:
  `ssh dgx "git -C /home/jagones/Repositories/Reserach status --short"`. A Windows `git add`
  resolves symlinks into copies and would commit the transcript archive and the external skill
  repos into this tree.
- **Pointer trees are machine-local and gitignored** (`Transcriptions/`, `_sources/transcripts/`,
  `.trae/skills/`, the symlinked `SKILLS/*`). Recreate them with `scripts/links.sh`.
- `core.autocrlf=false` + `.gitattributes` (`* -text`): no line-ending conversion, ever.

## Report contract

Every report is one Markdown file under the narrowest taxonomy leaf, named
`YYYY-MM-DD_<slug>.md`, and carries:

- a front-matter block: `title, date, topic, question, type, sources, confidence, supersedes`
- **Scope and method** — what was searched, what was excluded, and why
- **Findings** — prose, every claim carrying its `S-…` key
- **Evidence table** — one row per source, with the metric name next to every number
- **Negative and contradicting evidence** — mandatory section, not optional
- **Open questions** and a **Coverage** note (what was already known / reused)

## Rules of the road

1. Primary sources only; a blog is a lead, never the owner of a claim.
2. No local copy → no number and no quote in a report.
3. `SOURCES.md` is updated *before* the report is saved. Reuse beats re-research.
4. Transcripts are read in place through `_sources/transcripts/` symlinks; the canonical
   archive in `~/Transcriptions` is never modified.
5. WeKnora ingestion is opt-in only, on explicit request.
6. `_sources/` is append-only: corrections create a new dated file, never an in-place edit
   of a reading copy.
