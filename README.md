# Frontier Loop

A methodology for taking a codebase, a document, a dataset or a running system to the **current
research frontier**: study the artifact, locate its gaps (one locator per row), ground them in primary
sources, and leave behind a ranked, verifiable update plan. Every source it reads is stored locally,
so each number in a report resolves to a file and a page.

The procedure is one skill. This repository ships that skill, the scripts it names and the empty
archive it fills; the archive itself (`data/`, `SOURCES.md`, `.agent/`, `.trae/`) is created locally
and is gitignored.

## What is here

| path | what it is |
| --- | --- |
| `SKILLS/research/` | the procedure: `SKILL.md` is the entrypoint, `references/` holds one file per stage, `CHANGELOG.md` its history |
| `SKILLS/agent-repo-workflow/` | git hygiene, called at A0, A5 and A6 |
| `skill_tester_harness/` | the tracked test bench: live driver, mocked probe, `fixtures/mini-agent/`, `records/`; the loop's proposal history is local and gitignored |
| `scripts/` | the tools the procedure names, and nothing more |
| `template/` | the empty archive: registry header, one batch line per source type, and `data-example/` — one complete example of every generated file |
| `SCOPE.md` | the project's scope, and the brief for the self-improvement loop |

The order of operations, the paths, the commands and the seven gates live in
[`SKILLS/research/SKILL.md`](SKILLS/research/SKILL.md) and
[`references/store-map.md`](SKILLS/research/references/store-map.md). This file is the map, not the
procedure.

## Install

```bash
git clone https://github.com/jagones84/frontier-loop.git
cd frontier-loop
mkdir -p data scripts/batches
cp template/SOURCES.md SOURCES.md
```

No configuration file: **the repository is the archive**. `data/` and `SOURCES.md` live beside
`scripts/`, so every script finds them from its own path. An archive kept elsewhere is selected with
`ARCHIVE_ROOT=/some/path`; a video batch also needs `YT_ARCHIVE=<path to yt_archive.py>`. No
credential is needed: the procedure uses none. The external skills it names (`arxiv`, `tavily`,
`perplexity`, …) are optional and live in your agent's own skill directory.

A batch is a file under `scripts/batches/`, one line per source; the four line shapes are in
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
```

`bash scripts/fetch_sources.sh` creates `data/` from the batches; the render scripts create every
generated file from the registry. `template/data-example/` holds one filled example of each of them —
report, run index, `_SOURCES.md`, `_INDEX.tsv`, `url.txt`, `index.json`, `MANIFEST.tsv`,
`CYCLES.tsv` — so nothing has to be guessed from a description.

## Scripts

| script | used by the procedure to |
| --- | --- |
| `fetch_sources.sh` | acquire a batch — the only way bytes enter the archive |
| `discover_arxiv.py` | mark a candidate `NEW` or `PRESENT` against the batches |
| `pdf_to_md.py`, `backfill_docling.py` | produce the `archive-markdown/1` copy of a PDF |
| `doc_to_md.py` | produce the `archive-document/1` copy of an office document (Word, PowerPoint, Excel, OpenDocument, RTF, EPUB, CSV) through anydoc |
| `test_check_sources.py` | regression-test complete paper packages and fresh-clone behavior |
| `test_check_proposal.py` | regression-test value-positive A4 rows and explicit no-proposal decisions |
| `md_format.py` | normalise and check those structural copies |
| `render_indices.py` | write `url.txt`, the leaf views and a run index |
| `render_sources.py` | write the byte ledger inside `SOURCES.md` |
| `render_manifest.py`, `render_cycles.py` | write `MANIFEST.tsv` and `CYCLES.tsv` |
| `render_proposal.py` | render the local self-proposal history to one self-contained dark-theme HTML file per page (the workflow map of §4.10 is a `mermaid` block turned into inline SVG by mermaid-cli, or an `svg` block passed through); the state root is `RESEARCH_STATE` (default `.agent`), `--check` proves it is generated, and an absent history is not a failure |
| `check_skills.sh`, `check_links.py`, `check_sources.py` | validate the tree |
| `check_proposal.py` | check A4 value vs no-change, horizon and 16 distinct non-empty `[MUST]` answers, or a located `NO_PROPOSAL` decision |
| `eval_skill.py` | score the procedure itself: checks, cost metrics, and forty-six drift probes with `--probes` |
| `lib/` | the shared path resolution every script uses |

## Requirements

`bash`, `python3` (3.10+), `curl`. `pdftotext` for the text companion of a PDF; `docling` for a PDF's
structural copy; `anydoc` (`pip install firecrawl-anydoc`, or `npx`) for an office document's.

## Continuous integration

`.github/workflows/gates.yml` runs the seven gates and the scorecard on every push and pull request,
against the tracked tree. A fresh clone carries no payload (`data/`, `SOURCES.md`, `scripts/batches/`
are machine-local), so the gates count it absent, not failed; the workflow is green on a clone.

## License

MIT — see [`LICENSE`](LICENSE).
