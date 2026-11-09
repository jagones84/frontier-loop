# Frontier Loop

A methodology for taking a codebase, a document, a dataset or a running system to the **current
research frontier**: study the artifact, locate its gaps (one locator per row), ground them in primary
sources, and leave behind a ranked, verifiable update plan. Every source it reads is stored locally,
so each number in a report resolves to a file and a page.

The procedure is one skill. This repository ships that skill, the scripts it names and the empty
archive it fills; the archive itself (`data/`, `SOURCES.md`, `config/`, `.agent/`, `.trae/`) is
created locally and is gitignored.

## What is here

| path | what it is |
|---|---|
| `SKILLS/research/` | the procedure: `SKILL.md` is the entrypoint, `references/` holds one file per stage |
| `SKILLS/agent-repo-workflow/` | git hygiene, called at A0, A5 and A6 |
| `scripts/` | the tools the procedure names, and nothing more |
| `template/` | the empty archive: registry header, one batch line per source type, and `data-example/` — one complete example of every generated file |
| `config/archive.conf.example` | the one file that says where your archive lives |

The order of operations, the paths, the commands and the seven gates live in
[`SKILLS/research/SKILL.md`](SKILLS/research/SKILL.md) and
[`references/store-map.md`](SKILLS/research/references/store-map.md). This file is the map, not the
procedure.

## Install

```bash
git clone https://github.com/jagones84/frontier-loop.git
cd frontier-loop
mkdir -p data scripts/batches config
cp template/SOURCES.md SOURCES.md
cp config/archive.conf.example config/archive.conf   # ARCHIVE_ROOT=. keeps the archive here
bash scripts/links.sh                                # optional: link the skills this machine has
```

`config/archive.conf` is gitignored. It sets `ARCHIVE_ROOT` (where `data/` and `SOURCES.md` live) and
one `skill <name> <path>` line per skill your agent may call — delete the lines for skills you do not
have; `links.sh` skips them and says so. No credential is needed: the procedure uses none, and the
discovery skills you link bring their own keys.

A batch is a file under `scripts/batches/`, one line per source; the three line shapes are in
`template/batches/example.txt`, and `bash scripts/fetch_sources.sh --batch <file>` is the only way
bytes enter the archive.

## The archive it fills

```text
SOURCES.md                                  the registry: what each source means, plus the byte ledger
data/<domain>/<leaf>/reports/               YYYY-MM-DD_<slug>.md + <slug>_index.md
data/<domain>/<leaf>/sources/urls/<stem>/   one folder per source: url.txt + the bytes
data/<domain>/<leaf>/sources/               _SOURCES.md and _INDEX.tsv, rendered
data/MANIFEST.tsv                           every stored byte, with its sha256, rendered
data/CYCLES.tsv                             the anchored-cycle ledger, rendered
scripts/batches/<date>_<topic>.txt          acquisition recipes, one line per source
config/archive.conf                         this machine's settings (copy of the example)
```

`bash scripts/fetch_sources.sh` creates `data/` from the batches; the render scripts create every
generated file from the registry. `template/data-example/` holds one filled example of each of them —
report, run index, `_SOURCES.md`, `_INDEX.tsv`, `url.txt`, `index.json`, `MANIFEST.tsv`,
`CYCLES.tsv` — so nothing has to be guessed from a description.

## Scripts

| script | used by the procedure to |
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
