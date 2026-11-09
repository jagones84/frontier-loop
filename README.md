# Research Archive — tooling

The machinery behind a source-grounded research archive: acquisition recipes, a source registry with
provenance, a rendering pipeline that derives every index from the registry, and the procedure an
agent follows to answer a question or run an anchored research cycle.

The **content** of the archive — reports, downloaded sources, generated indexes — is not published
here. It lives on the machine that runs the archive and is rebuilt from the recipes in this
repository: this repository publishes the *method*, not the *data*.

## What is here

| path | what it is |
|---|---|
| `SOURCES.md` | the registry: one row per source (type, title, canonical URL, where it landed, the recipe that fetched it). The byte ledger at its end is a snapshot of the origin machine |
| `scripts/batches/*.txt` | 21 acquisition recipes, one line per source |
| `scripts/` | acquisition, rendering, validation (table below) |
| `SKILLS/research/` | the procedure: `SKILL.md` (entrypoint) + `references/`, one file per stage |
| `SKILLS/agent-repo-workflow/` | git hygiene for an agent working in the tree |
| `.github/workflows/checks.yml` | the seven gates on every push |

## Requirements

`bash`, `python3` (3.10+), `curl`. `pdftotext` produces the text companion of a PDF; `docling` is
needed only for the optional `archive-markdown/1` structural copy.

## Quick start

```bash
git clone https://github.com/jagones84/research-archive.git Reserach
cd Reserach
bash scripts/fetch_sources.sh      # every batch, idempotent and resumable
python3 scripts/render_indices.py  # url.txt, leaf views, run indexes, manifest, cycle ledger
```

Then the gates, all of which must print `PASS`:

```bash
bash scripts/check_skills.sh
python3 scripts/check_links.py
python3 scripts/check_sources.py
python3 scripts/render_sources.py --check
python3 scripts/render_indices.py --check
python3 scripts/render_manifest.py --check
python3 scripts/render_cycles.py --check
```

Before a fetch the gates skip what is not there instead of failing (no manifest → byte ledger
skipped; no `data/` → cycle ledger skipped; a link into `data/` is counted, not an error). No gate
needs a credential.

## Layout

```text
Reserach/
├── README.md
├── SOURCES.md                         registry + byte ledger
├── .gitignore                         the authoritative list of what is not published
├── .gitattributes                     `* -text`: no line-ending conversion
├── .github/workflows/checks.yml        the seven gates
├── scripts/
│   ├── fetch_sources.sh                the only way bytes enter the archive
│   ├── batches/<date>_<topic>.txt      acquisition recipes
│   ├── render_indices.py               url.txt from the registry, leaf views, run indexes
│   ├── render_sources.py               the byte ledger inside SOURCES.md
│   ├── render_manifest.py              data/MANIFEST.tsv
│   ├── render_cycles.py                data/CYCLES.tsv
│   ├── check_skills.sh                 skills well formed, one copy, rule links resolve
│   ├── check_links.py                  markdown links and symlinks resolve
│   ├── check_sources.py                every cited key has a registered, present source
│   ├── discover_arxiv.py               NEW / PRESENT a candidate against the batches
│   ├── pdf_to_md.py                    docling structural copy of one PDF
│   ├── backfill_docling.py             the same for every stored PDF, resumable
│   ├── md_format.py                    normalise and check archive-markdown/1
│   ├── links.sh                        skill symlinks (see Skills)
│   ├── weknora_export.py               optional: mirror an external knowledge base
│   ├── push.sh                         push with a token read from ~/.hermes/.env
│   ├── selftest.sh                     local-only checks the gates cannot run
│   └── tests/                          fixtures for selftest.sh
└── SKILLS/
    ├── research/                       the procedure, owned here
    └── agent-repo-workflow/            git hygiene, owned here
```

Everything below is created on the machine that runs the archive and is **gitignored**:

```text
data/                                  the research payload
├── <domain>/<leaf>/reports/           YYYY-MM-DD_<slug>.md + <slug>_index.md
├── <domain>/<leaf>/sources/urls/<stem>/   one folder per source: url.txt + the bytes
├── <domain>/<leaf>/sources/           _SOURCES.md, _INDEX.tsv (leaf views)
├── MANIFEST.tsv                       every stored byte, with its sha256
└── CYCLES.tsv                         the anchored-cycle ledger
USER_PROMPTS.md                        the operator's own prompt record
.agent/                                HANDOFF, cycles, plans, trash
.trae/                                 the IDE agent's local configuration
scientist-world/                       a nested repository with its own remote
SKILLS/{arxiv,tavily,perplexity,rss-feeds,reddit-reading,consulting-analysis,yt-whisper-skill}
SKILLS/scientist-world  SKILLS/external/   symlinks to their owners
```

## Adding a source

A source enters through a recipe, never by hand:

```bash
# scripts/batches/2026-11-10_example.txt
2609.01234 example-paper AI/Harness/Memory_Context      # arXiv PDF by id
web example-page https://example.org/report AI/Harness  # a page, snapshotted
yt example-talk https://youtu.be/<id> AI/Harness        # a video: transcript + markdown
```

```bash
bash scripts/fetch_sources.sh --batch scripts/batches/2026-11-10_example.txt
# add the S-YYYY-MM-DD-NNN row to SOURCES.md, then
python3 scripts/render_indices.py && python3 scripts/render_sources.py
```

The taxonomy path in the recipe *is* the destination: `AI/Harness/Memory_Context` becomes
`data/AI/Harness/Memory_Context/`. A source cited by two leaves is stored once and symlinked, never
copied. `url.txt` is the primary record; the downloaded bytes are what that URL produced. Generated
files (`_SOURCES.md`, `_INDEX.tsv`, `MANIFEST.tsv`, `CYCLES.tsv`, the ledger) are never edited by
hand — they are re-rendered.

## Skills

| skill | lives in | comes from |
|---|---|---|
| `research` | `SKILLS/research/` | this repository — the procedure |
| `agent-repo-workflow` | `SKILLS/agent-repo-workflow/` | this repository — git hygiene |
| `arxiv`, `consulting-analysis`, `perplexity`, `reddit-reading`, `rss-feeds`, `tavily` | `SKILLS/<name>` (symlink) | `github.com/jagones84/skills-autodist-skill`, under `research/` |
| `yt-whisper-skill` | `SKILLS/yt-whisper-skill` (symlink) | `github.com/jagones84/yt-whisper-skill` |
| `brainstorming`, `writing-plans`, `systematic-debugging`, `verification-before-completion`, `source-driven-development` | `SKILLS/external/` (symlink) | the `superpowers` and `agent-skills` checkouts |

Clone those repositories beside this one and run `bash scripts/links.sh`; it links each skill into
`SKILLS/` and mirrors every skill into `.trae/skills/` for an IDE that only looks there. Nothing
fails without them — `check_skills.sh` prints `WARN` — but the retrieval steps of the procedure name
the discovery skills, and the video path needs `yt-whisper-skill`.

## The gates

`check_skills.sh`, `check_links.py`, `check_sources.py`, `render_sources.py --check`,
`render_indices.py --check`, `render_manifest.py --check`, `render_cycles.py --check`. Seven scripts,
all printing `PASS`, also run in CI. `selftest.sh` is not a gate: it exercises the corners the gates
cannot (video packing, the `yt` branch, `links.sh` idempotency, cycle closure) and needs the
`yt-whisper-skill` checkout.

## License

No license file yet: treat the contents as all rights reserved until one is added.
