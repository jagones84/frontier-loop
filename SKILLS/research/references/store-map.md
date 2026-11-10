# Store map, commands, done


`<R>` = research root · `<T>` = target root · `<D>` = `YYYY-MM-DD` · `<leaf>` = e.g.
`AI/Harness/Agent_Architecture_Orchestration`.

| artifact | path |
| --- | --- |
| anchor brief | `<T>/.agent/docs/research/<D>_<slug>-anchor.md`, or `<R>/.agent/cycles/<D>_<slug>/00-anchor.md` when this archive is the target |
| class baseline | `<R>/.agent/cycles/<D>_<slug>/00-baseline.md` |
| seed portfolio | `<R>/.agent/cycles/<D>_<slug>/01-seeds.md` |
| retrieval log | `<R>/.agent/cycles/<D>_<slug>/02-retrieval.md` |
| proposal, when this archive is the target | `<R>/.agent/cycles/<D>_<slug>/03-proposal.md` |
| report | `<R>/data/<leaf>/reports/<D>_<slug>.md` |
| report index | `<R>/data/<leaf>/reports/<D>_<slug>_index.md` |
| source folder | `<R>/data/<leaf>/sources/urls/<stem>/` |
| registry row | `<R>/SOURCES.md` |
| proposal page | `<T>/.agent/docs/proposals/<D>_<topic>.md` (append a round; the extension follows the target's store) |
| plan | `<T>/.agent/docs/plans/<D>_<slug>.md` |
| closure note | `<T>/.agent/docs/research/<D>_<slug>-closure.md`, or `<R>/.agent/cycles/<D>_<slug>/05-closure.md` when this archive is the target |
| verdict (§10) | `<T>/.agent/docs/research/<D>_<slug>-verdict.md` — beside the closure, never a report |

Cycle folders are numbered by **stage**, not by sequence: a stage that belongs to the target is
simply absent, so a non-archive cycle holds `00-baseline.md`, `01-seeds.md`, `02-retrieval.md` and —
when the archive keeps a copy — `05-closure.md`, with `00-anchor.md`, `03-proposal.md` and
`04-implementation.md` living in `<T>`.

Nothing durable lives under `.agent/` inside `<R>`: it is gitignored working state. Nothing
generated is edited by hand.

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
bash scripts/check_skills.sh                 # skills well formed, one copy, rule->skill links resolve
python3 scripts/check_links.py               # markdown links and symlinks resolve
python3 scripts/check_sources.py             # registry, local copies, cited keys, report contract (example too)
python3 scripts/render_sources.py --check    # the byte ledger inside SOURCES.md is current
python3 scripts/render_indices.py --check    # leaf views, url.txt and run indexes are current
python3 scripts/render_manifest.py --check   # MANIFEST.tsv is a render of the folders
python3 scripts/render_cycles.py --check     # CYCLES.tsv is current
# 6. commit and push with your own credentials; never a token in .git/config
git add <the files you touched>; git commit -m "<one imperative line>"; git push origin main
```

When the artifact is this procedure, its scorecard is `python3 scripts/eval_skill.py --probes`; it
is not an eighth gate and it does not replace any of the seven.

**What "done" looks like:** the report exists at its path and every `sources:` key resolves; the class
baseline exists at its path with a stored source per row; its
TL;DR bullets each carry a key or a locator — enforced by gate 3 for reports dated 2026-11-11 or
later; the index lists every retrieved source and generated
file; `SOURCES.md` has one row per new source with a local copy that exists; `CYCLES.tsv` has a row
for an anchored report (rendered, never hand-written); the seven gates print PASS; the closure names
`verified by:` and the verdict file it points at exists; `HANDOFF.md` says
where the cycle ended; nothing was written outside `<R>` except the brief, the proposal and the plan
in `<T>`.
