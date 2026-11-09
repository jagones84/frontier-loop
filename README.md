# Research Archive — skeleton

The reusable machinery of a source-grounded research archive: acquisition scripts, a rendering
pipeline that derives every index from a registry, validation gates, and the procedure an agent
follows to answer a question or run an anchored research cycle.

This repository is **form, not content**. It ships the skeleton — how a source is registered,
fetched, rendered and checked — and nothing about any particular archive: no sources, no
bibliography, no recipes for someone else's topic. Those are local content, listed at the end of the
layout section, and gitignored.

## What is here

| path | what it is |
|---|---|
| `scripts/` | acquisition, rendering, validation, plus `lib/` with the path resolution every script shares |
| `config/archive.conf.example` | the one file that tells the tooling where the archive lives and what to link |
| `SKILLS/research/` | the procedure: `SKILL.md` (entrypoint) + `references/`, one file per stage |
| `SKILLS/agent-repo-workflow/` | git hygiene for an agent working in the tree |
| `.github/workflows/checks.yml` | the seven gates on every push |
| `.gitignore` | the authoritative list of what stays out |

## Requirements

`bash`, `python3` (3.10+), `curl`. `pdftotext` produces the text companion of a PDF; `docling` is
needed only for the optional `archive-markdown/1` structural copy.

## Configuration

One file, copied once and edited: nothing is hardcoded, every path is relative to this repository
unless it starts with a slash.

```bash
cp config/archive.conf.example config/archive.conf
```

| key | meaning |
|---|---|
| `ARCHIVE_ROOT` | where `data/`, `SOURCES.md` and the generated files live. `.` (the default) = this repository; point it at another directory to keep the content elsewhere |
| `YT_ARCHIVE` | the transcript packer used by the `yt` recipe line (optional; video sources need it) |
| `skill <name> <path>` | a skill this checkout links into `SKILLS/` instead of owning; repeat per skill |

`config/archive.conf` is gitignored. A script called without it works: the archive root defaults to
the repository and no skill is linked.

## Quick start

```bash
git clone https://github.com/jagones84/research-archive.git Reserach
cd Reserach
cp config/archive.conf.example config/archive.conf   # then edit ARCHIVE_ROOT if needed
mkdir -p scripts/batches
# write one recipe line per source in scripts/batches/<date>_<topic>.txt (format below)
bash scripts/fetch_sources.sh      # only the batches that exist; idempotent and resumable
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

A gate whose subject is absent skips instead of failing: no registry → registry check skipped, no
manifest → byte ledger skipped, no `data/` → cycle ledger skipped, a link into a local content path is
counted, not an error. No gate needs a credential.

## Layout

```text
Reserach/
├── README.md
├── .gitignore                         the authoritative list of what is not published
├── .gitattributes                     `* -text`: no line-ending conversion
├── .github/workflows/checks.yml        the seven gates
├── config/
│   └── archive.conf.example           copy to config/archive.conf (gitignored) and edit
├── scripts/
│   ├── lib/paths.py                   archive and repository root, in Python
│   ├── lib/config.sh                  the same, in bash
│   ├── fetch_sources.sh                the only way bytes enter an archive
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
│   ├── links.sh                        skill symlinks, from the `skill` lines in the config
│   ├── selftest.sh                     local-only checks the gates cannot run
│   └── tests/                          fixtures for selftest.sh
└── SKILLS/
    ├── research/                       the procedure
    └── agent-repo-workflow/            git hygiene
```

Local content — created by the operator, gitignored, listed so a clone knows what will appear:

```text
config/archive.conf                    this machine's settings
SOURCES.md                             the registry: one row per source + the byte ledger
scripts/batches/<date>_<topic>.txt     acquisition recipes, one line per source
data/                                  the payload
├── <domain>/<leaf>/reports/           YYYY-MM-DD_<slug>.md + <slug>_index.md
├── <domain>/<leaf>/sources/urls/<stem>/   one folder per source: url.txt + the bytes
├── <domain>/<leaf>/sources/           _SOURCES.md, _INDEX.tsv (leaf views)
├── MANIFEST.tsv                       every stored byte, with its sha256
└── CYCLES.tsv                         the anchored-cycle ledger
USER_PROMPTS.md                        the operator's own prompt record
.agent/                                HANDOFF, cycles, plans, trash
.trae/                                 the IDE agent's local configuration
scientist-world/                       a nested repository with its own remote
SKILLS/<linked-skill>                  the symlinks `links.sh` creates from the config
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
copied. `url.txt` is the primary record; the downloaded bytes are what that URL produced.

A registry row is a Markdown table line; the first cell is the key:

```text
| S-2026-11-10-001 | paper | Example paper | https://arxiv.org/abs/2609.01234 | `data/AI/Harness/Memory_Context/sources/urls/<stem>/` | arxiv | fetched | registered |
```

Generated files (`_SOURCES.md`, `_INDEX.tsv`, `MANIFEST.tsv`, `CYCLES.tsv`, the ledger block inside
`SOURCES.md`) are never edited by hand — they are re-rendered.

## Skills

| skill | lives in | comes from |
|---|---|---|
| `research` | `SKILLS/research/` | this repository — the procedure |
| `agent-repo-workflow` | `SKILLS/agent-repo-workflow/` | this repository — git hygiene |
| every other skill named in `config/archive.conf` | `SKILLS/<name>` (symlink) | the path on its `skill` line, resolved against this repository |

`bash scripts/links.sh` reads the `skill <name> <path>` lines and links each one, so a different
checkout links a different set without touching the script. `.gitignore` lists each link target: a
missing pointer is a `WARN` in `check_skills.sh`, never a failure, and the archive runs without any of
them except for discovery and video.

## The gates

`check_skills.sh`, `check_links.py`, `check_sources.py`, `render_sources.py --check`,
`render_indices.py --check`, `render_manifest.py --check`, `render_cycles.py --check`. Seven scripts,
all printing `PASS`, also run in CI. `selftest.sh` is not a gate: it exercises the corners the gates
cannot (video packing, the `yt` branch, `links.sh` idempotency, cycle closure) and needs the
transcript packer named in the config.

## License

No license file yet: treat the contents as all rights reserved until one is added.
