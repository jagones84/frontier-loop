# Applying a proposal — the map and the territory

**A proposal is the map, not the territory.** The Markdown page is canonical and the HTML is its
render; both record what was true when the page was written. Applying a row means opening the
**complete sources behind it** — the paper and its table, the `file:line`, the test, the config key —
never the proposal text alone: a row that was true when written can be false by the time it runs.

Before the first edit, per accepted row:

1. Open the row's `proof` and the source it names; read the figure, table or line itself, not prose
   about it, and the complete file rather than an excerpt.
2. Re-locate the `subject` in the live tree: a moved symbol, a renamed key or a new schema version is
   a corrected row, not an improvised edit. When the proof is a repository source, open its
   `index.json` `commit` — never the default branch — and read the file the row names at that commit
   (storage §1.9).
3. **Choose the home from the target's architecture.** Name the package and subfolder that already owns
   this subject and put the file there — never where it is convenient, and never a new top-level folder
   for one subject. A file only a test imports is not a runtime seam; a file the app imports belongs in
   the package that imports it. If the target has a written layout rule, that rule wins.
4. Run the command or test the row names and record what it prints now.
5. Only then edit. If the code, the source and the row disagree, **the live code wins** and the row is
   corrected first — a round on the page when the decision moves, a note in the plan otherwise.
6. If one point is still doubtful — the API changed, the paper's table contradicts its text, the key
   has no documented default — **research that point alone** under A2's rules (primary source, local
   copy, registry row, locator), then return to the row. Never guess, and never widen the round.

### 5B The practice the change must follow

A green suite is not the contract: a test written with the change can be satisfied by an
implementation that leaves the intended behaviour unimplemented (evidence: `S-2026-11-20-006` p. 1),
and a new pass can hide an unrelated regression (`S-2026-11-20-005` §IV.B). Five rules apply to every
accepted row:

| rule | at A5 | evidence |
| --- | --- | --- |
| Reproduce first | run the failing test or the before measurement before editing | §5A step 4 |
| The new test is not the oracle | keep an independent acceptance check — an existing regression, a held-out case, or the operator | `S-2026-11-20-006` p. 1 |
| Keep the suite green | run the suite the row names, not only the new test | `S-2026-11-20-005` §IV.B, §V pp. 9–10 |
| Smallest change | localize, then patch; no unrelated refactor in the same commit | `S-2026-11-20-005` §IV.B |
| Measure the change | report the same metric after as before; a complexity measure steers what agents write | `S-2026-11-20-007` pp. 1, 4 |

The page's decision text is not edited to match what was implemented — the closure **appends** a
resolution per row (§4.9), it does not rewrite the row. The closure note cites the row ids, the sources
re-read and any drift found; a doubt settled by new evidence is a new round when the decision changed,
a line in the closure when it held.
