---
name: research
description: Investigate a question against high-trust primary sources, preserve a local reading copy of every source you quote, and capture the findings as one dated Markdown report registered in SOURCES.md. Use when the user wants a topic researched, docs or API facts gathered, a literature/landscape review, or reading legwork delegated to background agents.
---

# Research

This skill is the procedure behind [project_rules.md](../../.trae/rules/project_rules.md) §2.
The rules own the policy; this file owns the order of operations. Both apply.

**Where the store is.** The archive is one repository: `/home/jagones/Repositories/Reserach`
(Windows `Z:\Repositories\Reserach`, same bytes). The links in this file are relative and assume the
reader is already inside it. If you are an agent running from another project, open by absolute path
`<R>/.trae/rules/project_rules.md` and `<R>/WORKFLOW.md`, and write to `<R>/data/<leaf>/reports/`
(report), `<R>/data/<leaf>/sources/urls/<stem>/` (source), `<R>/SOURCES.md` (registry row). Run the
six gates from `<R>`; the exact commands and their expected `PASS:` lines are in
`<R>/SKILLS/anchored-research/SKILL.md` §10.

## 0. If the input is an artifact

When the operator points at a codebase, a document, a dataset, a folder, a transcript or an earlier
report and asks what to research or build from it, this skill runs inside the **A2-A3** stage of
[`anchored-research.md`](../../.trae/rules/anchored-research.md), and
[`SKILLS/anchored-research/SKILL.md`](../anchored-research/SKILL.md) for the step-by-step. Read the
rule first: A0 produces the anchor brief and its gap ledger, A1 the seed portfolio, and only then
does §1 below frame a scope. An anchored report carries `anchor:` and `proposal:` in its front matter and a novelty
ledger. Derive the question from a gap-ledger row; never invent one from the artifact's title.

## 1. Frame before searching

Write down, before any search:

- the question in one sentence, and the decision it feeds;
- the taxonomy leaf (`AI/Harness/…`, `Medical/…`, …) where the report will live;
- the freshness window (fast-moving AI: 90 days; standard: 12 months; stable specs: until a
  version change);
- inclusion and exclusion criteria. A scope written after the search is a rationalization.

## 2. Dedupe, before reading anything new

1. `Grep` [`SOURCES.md`](../../SOURCES.md) for each candidate DOI / arXiv ID / URL / title.
2. `Grep` the taxonomy for the same, and for existing `S-…` keys.
3. Give every candidate a verdict: `reuse` (registered, still current), `refresh` (stale),
   `new`, or `exclude` (adjacent but not overlapping).
4. Never re-research a `verified` row. Never consult WeKnora for dedupe.

## 3. Dispatch background agents

Spin up a background agent so you keep working while it reads
(`general_purpose_task` when web access is needed — a `search` agent cannot reach the web).

Its brief must state:

- primary sources only: the paper's arXiv page, the specification, the official repo/docs;
- return **URL + ID + date + claim** for every item, and the exact metric name for every number;
- `UNVERIFIED` is an acceptable answer, an invented citation is not;
- a fetch log: which URLs actually returned content;
- a "gaps" section: what could not be verified and why.

One agent per independent source family, in one batch. Sequential only when a later source
depends on an earlier answer.

## 4. Preserve the sources

For every source whose numbers or quotes will appear in the report:

```bash
ssh dgx "bash /home/jagones/Repositories/Reserach/scripts/fetch_sources.sh"
```

A batch line carries the owning leaf: `<arxiv-id> <slug> <leaf>` or
`web <slug> <url> <leaf>`. One source is one folder, because the URL is the primary record:
`data/<domain>/<leaf>/sources/urls/<stem>/url.txt` (canonical URL + recipe, rendered from the
registry), `<stem>.pdf|.html` and `<stem>.txt` (downloaded name). The script downloads
`https://arxiv.org/pdf/<id>`, rejects a response without a `%PDF-` signature, extracts
`pdftotext -layout` text and writes `data/MANIFEST.tsv`. It is idempotent — add new lines to
the batch instead of downloading by hand. The whole `urls/` tree is gitignored:
`bash scripts/fetch_sources.sh` puts the bytes back and `python3 scripts/render_indices.py`
re-renders `url.txt` and the leaf `_INDEX.tsv`.

Some corpora arrive as a knowledge base rather than as URLs. Mirror it with
`scripts/weknora_export.py download --kb <id> --dest data/_kb/weknora/<kb-slug> --dedupe-roots …`:
it orders the files, writes `_INDEX.md`, and turns byte-identical files into symlinks instead of
copies. That mirror is a cache, not a curated reading copy.

## 5. Verify in the local copy

Every stored PDF already has a structural copy (rules §4.3). When the claim you need is a table,
a figure or an equation, `pdftotext` is not enough: read the structural copy. The storage step is
`python3 scripts/pdf_to_md.py <source folder>` (add `--pages 1-6` only for a narrow re-read,
`--formulas` opt-in); it writes `<stem>.md`,
`images/pNNN_KK.png`, `tables/pNNN_tKK.md` and `index.json` next to the PDF, and normalises the
markdown to `archive-markdown/1` (YAML front matter, `#` title, page-cited figure and table
captions, visible equation placeholders) with `scripts/md_format.py`. Read `index.json` to pick the
page, open the fragment or figure you need, and with `--formulas` check every LaTeX block against
the page — the model mis-transcribes dense notation. `python3 scripts/md_format.py --all` repairs
an older copy's format in seconds; never hand-edit a structural copy.

Open the PDF text and spot-check the number you intend to quote; an abstract is not the paper.
Record the label (`[author]`, `[board]`, `[first-party]`, `[local]`) and the locator. Actively
hunt for contradicting or negative evidence — a synthesis that lists only additions is biased.

## 6. Write one report

Path: `data/<domain>/<leaf>/reports/YYYY-MM-DD_<slug>.md`. Contract: project rules §3 (front-matter plus the
eight mandatory sections, including the negative-evidence and coverage sections). Every number
carries its `S-…` key. Markdown in English.

## 7. Register and archive

1. Add the `SOURCES.md` rows (`new`, with the owning leaf's local path and status `verified`).
2. Run `python3 scripts/render_indices.py` (writes `urls/<stem>/url.txt`, `_SOURCES.md`, `_INDEX.tsv`)
   and `python3 scripts/render_sources.py` (byte ledger).
3. Generate the run index:
   `python3 scripts/render_indices.py --run --report <report> --batch <batch>`.
4. Re-read the report against the eighteen quality gates in project rules §12.
5. Update `.agent/HANDOFF.md` with what was done, what failed, and where the artifacts are.
6. Deliver the `computer://` link to the operator, plus a 5-line summary of the answer.
7. **Close the cycle.** If the run was anchored, the report is not the end: hand it to A4
   (proposal) and record the `proposal:` path and the A6 closure note when the target implements
   it. See [`anchored-research.md`](../../.trae/rules/anchored-research.md).

## Failure modes seen in practice

| symptom | cause | fix |
|---|---|---|
| report cites a number the PDF does not contain | number taken from a search snippet | re-check in `sources/urls/<stem>/<stem>.txt`, or drop the claim |
| two PDFs disagree | different benchmark revisions / protocols | report both, name the revision |
| download is 3 KB and starts with `<` | arXiv returned HTML (abs/TeX) | use the `/pdf/` endpoint; the `%PDF-` gate catches it |
| `unbound variable` in the fetch script | multi-assignment `local a="$1" b="$2"` under `set -u` | declare one variable per line |
| `grep` says "binary file matches" on a `.txt` reading copy | a `pdftotext` extraction can carry a stray control byte (seen on `artifact_to_capability_2611.04952`) | read it with `grep -a` / `sed -n`; the text is intact, only grep's guess is wrong |
| transcript modified during research | a copy was "cleaned up" | read in place, symlink only, never write |
