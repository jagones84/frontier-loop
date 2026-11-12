# SOURCES — source registry and dedupe ledger

One row per **canonical** source. Read this file **before** any retrieval, and write the row
**before** the report that cites it.

- **Canonical identity:** a resolvable URL — a DOI as `https://doi.org/<doi>`, `https://arxiv.org/abs/<id>`,
  the owning official page, or the YouTube watch URL of a transcript. A mirror, a blog summary or an
  aggregator is never the identity of a claim.
- **Rebuild from zero:** a row is complete only when `canonical url` resolves, `local copy` exists,
  and `acquired via` names the batch file that recreates it. A row that cannot be re-fetched from
  this file alone is a defect, not a shortcut.

| key | type | source | canonical url | local copy | acquired via | used by | status |
| --- | --- | --- | --- | --- | --- | --- | --- |

One row looks like this — replace every placeholder, never paste it as-is (the leading `|` is what
makes it a row, so this block deliberately has none):

```text
key           S-2026-01-15-001
type          paper
source        <exact title of the work>
canonical url https://arxiv.org/abs/<id>
local copy    `<path>/<stem>.pdf` + `<path>/<stem>.txt` + `<path>/<stem>.md` + `<path>/index.json` + every figure/table asset listed by the index
acquired via  scripts/batches/2026-01-15_<topic>.txt
used by       stored 2026-01-15
status        verified
```

`type` is one of `paper`, `official leaderboard`, `official docs`, `web`, `video`, `dataset`.
`status` is one of the seven in `references/storage.md` §1.7: `new`, `reused`, `stale`, `superseded`,
`cited-only`, `retracted`, `verified`. `used by` names `stored <date>` or the report that cites the source.

<!-- BEGIN GENERATED: byte ledger (scripts/render_sources.py) -->
## Byte ledger (generated — do not edit by hand)

Every raw byte this archive holds, with the hash that proves it and the recipe that recreates it.
Regenerate with `python3 scripts/render_sources.py`; the gate fails if this block is stale.

| local path(s) | bytes | sha256 (16) | canonical url / source | fetched | recipe |
| --- | --- | --- | --- | --- | --- |
_0 entries_
<!-- END GENERATED: byte ledger -->
