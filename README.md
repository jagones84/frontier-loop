# Research Archive — skeleton

A research **procedure** plus the scripts it calls. Nothing else.

- `SKILLS/research/` — the skill: `SKILL.md` is the entrypoint and the workflow; `references/` holds
  one file per stage, opened when that stage runs.
- `SKILLS/agent-repo-workflow/` — the git-hygiene procedure the research skill calls at A0, A5 and A6
  (where state ends, what belongs in a commit, the handoff).
- `scripts/` — the tools the skill names, and nothing more.
- `template/` — the archive shape you fill.
- `config/archive.conf.example` — the one file that says where your archive lives.

The archive itself (sources, reports, registry) is not in this repository. It is created locally by
running the workflow, and it is gitignored.

## Install

```bash
git clone https://github.com/jagones84/research-archive.git
# point your agent at SKILLS/research/ (copy the folder or link it into its skills directory)

cd research-archive
mkdir -p data scripts/batches config
cp template/SOURCES.md SOURCES.md
cp config/archive.conf.example config/archive.conf   # ARCHIVE_ROOT=. keeps the archive here
```

`config/archive.conf` is gitignored. It sets `ARCHIVE_ROOT` (where `data/` and `SOURCES.md` live) and
one `skill <name> <path>` line per skill your agent may call. No credential is needed: the workflow
uses none, and the discovery skills you link bring their own keys.

## Workflow

The skill is the authority; this is the same order in commands. Full detail: `SKILLS/research/SKILL.md`
and its `references/`.

| # | step | command | artifact |
|---|---|---|---|
| 1 | choose the leaf and scope | — | the scope line of the report's Method |
| 2 | discover, then write a **batch line** per accepted source | — | `scripts/batches/<date>_<topic>.txt` |
| 3 | fetch the batch | `bash scripts/fetch_sources.sh --batch scripts/batches/<file>.txt` | `data/<domain>/<leaf>/sources/urls/<stem>/` |
| 4 | optional structural copy of a PDF | `python3 scripts/pdf_to_md.py <source-folder>` | `<stem>.md`, `images/`, `tables/`, `index.json` |
| 5 | register the row in the registry | edit `SOURCES.md` | one `S-…` row |
| 6 | render every derived file | `python3 scripts/render_indices.py && python3 scripts/render_sources.py` | `url.txt`, leaf views, `MANIFEST.tsv`, `CYCLES.tsv`, byte ledger |
| 7 | write the report | — | `data/<domain>/<leaf>/reports/<date>_<slug>.md` |
| 8 | emit its index | `python3 scripts/render_indices.py --run --report <report> --batch <batch> --slug <slug>` | `<date>_<slug>_index.md` |
| 9 | gates | the seven commands below | seven `PASS`, then commit and push |

A **batch** is not generated: you write one line per source while doing step 2 — `2609.01234 slug
leaf` for an arXiv id, `web slug url leaf` for a page, `yt slug url leaf` for a video. Batches live
under `scripts/batches/` and are gitignored with the rest of the content.

## The seven gates

```bash
bash scripts/check_skills.sh
python3 scripts/check_links.py
python3 scripts/check_sources.py
python3 scripts/render_sources.py --check
python3 scripts/render_indices.py --check
python3 scripts/render_manifest.py --check
python3 scripts/render_cycles.py --check
```

Each skips its subject when the archive does not have it yet (no registry, no manifest, no `data/`),
so a fresh copy prints `PASS` before the first source is fetched.

## Scripts

| script | used by the workflow to |
|---|---|
| `fetch_sources.sh` | acquire a batch — the only way bytes enter the archive |
| `discover_arxiv.py` | mark a candidate `NEW` or `PRESENT` against the batches |
| `pdf_to_md.py`, `backfill_docling.py` | produce the `archive-markdown/1` copy of a PDF |
| `md_format.py` | normalise and check those structural copies |
| `render_indices.py` | write `url.txt`, the leaf views and a run index |
| `render_sources.py` | write the byte ledger inside `SOURCES.md` |
| `render_manifest.py`, `render_cycles.py` | write `MANIFEST.tsv` and `CYCLES.tsv` |
| `check_skills.sh`, `check_links.py`, `check_sources.py` | validate the tree |
| `links.sh` | link the skills named in `config/archive.conf` |
| `lib/` | the shared path resolution every script uses |

## Requirements

`bash`, `python3` (3.10+), `curl`. `pdftotext` for the text companion of a PDF; `docling` only for the
structural copy.

## License

No license file yet: treat the contents as all rights reserved until one is added.
