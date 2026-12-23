# Store map, commands, done


`<R>` = research root · `<T>` = target root · `<D>` = `YYYY-MM-DD` · `<leaf>` = e.g.
`AI/Harness/Agent_Architecture_Orchestration`.

| artifact | path |
| --- | --- |
| anchor brief | `<T>/.agent/docs/research/<D>_<slug>-anchor.md`, or `<R>/.agent/cycles/<D>_<slug>/00-anchor.md` when this archive is the target |
| orientation note | `<T>/.agent/docs/research/<D>_<slug>-orientation.md`, or `<R>/.agent/cycles/<D>_<slug>/00-orientation.md` when this archive is the target |
| synthetic-input master | `<T>/.agent/docs/research/<D>_<slug>-master.md` (input as received under `input/` beside it), or `<R>/.agent/cycles/<D>_<slug>/00-master.md` when this archive is the target |
| class baseline | `<R>/.agent/cycles/<D>_<slug>/00-baseline.md` |
| seed portfolio | `<R>/.agent/cycles/<D>_<slug>/01-seeds.md` |
| retrieval log | `<R>/.agent/cycles/<D>_<slug>/02-retrieval.md` |
| proposal, when this archive is the target | `<R>/.agent/cycles/<D>_<slug>/03-proposal.md` |
| report | `<R>/data/<leaf>/reports/<D>_<slug>.md` |
| report index | `<R>/data/<leaf>/reports/<D>_<slug>_index.md` |
| source folder | `<R>/data/<leaf>/sources/urls/<stem>/` |
| registry row | `<R>/SOURCES.md` |
| proposal page | `<T>/.agent/docs/proposals/<D>_<topic>.md` (append a round; the extension follows the target's store) |
| no-proposal decision | `<T>/.agent/docs/research/<D>_<slug>-no-proposal.md`, or `<R>/.agent/cycles/<D>_<slug>/03-no-proposal.md` when this archive is the target |
| plan | `<T>/.agent/docs/plans/<D>_<slug>.md` |
| closure note | `<T>/.agent/docs/research/<D>_<slug>-closure.md`, or `<R>/.agent/cycles/<D>_<slug>/05-closure.md` when this archive is the target |
| verdict (§10) | `<T>/.agent/docs/research/<D>_<slug>-verdict.md` — beside the closure, never a report |

**Three roots, never one.** `<R>/.agent` is the research root's state (`HANDOFF.md`, `cycles/`);
`<T>/.agent` the target's store (`docs/{research,proposals,plans}/`); `skill_tester_harness/` the tracked
bench, raw runs in `<R>/.agent/tester_harness/runs/`. A consumer writes in its own roots, never here; no `.agent` in the skill folder. `RESEARCH_STATE` overrides the local state root (default `.agent`) for a checkout whose state lives elsewhere.

`<R>` is fixed once per run, written in the anchor: the workspace's own archive when it holds `SOURCES.md` and `data/`, else the one that ships the skill — one registry, never two.

Cycle folders are numbered by **stage**, not sequence: a target-owned stage is absent, so a non-archive cycle holds `00-baseline`, `01-seeds`, `02-retrieval` in `<R>` and `00-anchor`, `03-proposal`, `04-implementation` in `<T>`.

Nothing durable is published under `.agent/` inside `<R>`; the self-proposal history is deliberately local, and nothing generated is hand-edited.

```bash
cd <R>
# 1. discovery — dedupes against every stored id, prints NEW/PRESENT
python3 scripts/discover_arxiv.py --from <D-per-12m> --to <D> --query 'abs:"agent harness"' --query 'ti:harness' --new-only
# 2. fetch a batch
bash scripts/fetch_sources.sh --batch scripts/batches/<D>_<slug>.txt
# 3. structural copy
python3 scripts/pdf_to_md.py data/<leaf>/sources/urls/<stem>
# 4. register the row by hand, then rebuild the generated views
python3 scripts/render_indices.py
python3 scripts/render_sources.py
# 5. the seven gates — all must print PASS, run on the host that sees the symlinks
bash scripts/check_skills.sh                 # skill shape, rule links, A4 value/no-proposal regressions
python3 scripts/check_links.py               # markdown links and symlinks resolve
python3 scripts/test_check_sources.py && python3 scripts/check_sources.py # G3 package/report regression + registry
python3 scripts/render_sources.py --check    # the byte ledger inside SOURCES.md is current
python3 scripts/render_indices.py --check    # leaf views, url.txt and run indexes are current
python3 scripts/render_manifest.py --check   # MANIFEST.tsv is a render of the folders
python3 scripts/render_cycles.py --check     # CYCLES.tsv is current
# 6. commit and push with your own credentials; never a token in .git/config
git add <the files you touched>; git commit -m "<one imperative line>" --trailer "Source: <S-… §loc>"; git push origin <branch>
```

The message follows `agent-repo-workflow`'s **Commit message** rules; a change born from a stored
source carries its `Source:` trailer, and the non-obvious block carries the same one-line comment.

`python3 scripts/eval_skill.py --probes` is the loop's scorecard, not an eighth gate. G3 also prints
`LEGACY_UNVERIFIED` for pre-contract HTML-only paper rows; these are not full-paper evidence and must
be audited before their findings are reused. G3 enforces the `target:` field and the 8–10 TL;DR
bullets that `report.md` dates from 2026-11-14.

**What "done" looks like:** a research report exists only when A2/A3 ran, and every `sources:` key
resolves; the class baseline exists with a stored source per row; TL;DR bullets carry a key or a
locator (gate 3, reports dated 2026-11-11 or later); the index lists every retrieved source and
generated file; `SOURCES.md` has one row per new source with a local copy that exists. An artifact
cycle ends with either a value-positive proposal or a validated `NO_PROPOSAL` decision. A no-proposal
record names the screened scope, evidence, zero accepted rows and a reopen condition; it does not
invent a report, source retrieval, plan or code change. `CYCLES.tsv` has a row for an anchored report
(rendered, never hand-written); the seven gates print PASS; the closure names `verified by:` and its
verdict file exists; nothing was written outside `<R>` except the brief and, when warranted, the
proposal or no-proposal decision and plan in `<T>`.
