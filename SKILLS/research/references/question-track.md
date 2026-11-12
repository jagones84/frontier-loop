# Question track — T0 to T8


```text
T0 TRIAGE ──► G1 SCOPE ──► T2 DEDUPE ──► G2 ──► T4 ACQUIRE ──► G3 ─┐
                                                                    │
              T8 ARCHIVE ◄── G6 ◄── T7 REGISTER ◄── G5 ◄── T6 SYNTHESIZE ◄── G4
```

| step | what happens | gate |
| --- | --- | --- |
| **T0 Triage** | Is this research? Which decision does it feed? What is the freshness window? | — |
| **G1 Scope** | Name the question, the leaf and the inclusion/exclusion criteria **before** searching; write `<D>_<slug>_scope.md` beside the report. A scope written after the search is a rationalization. | scope fixed |
| **T2 Dedupe** | §1.7 across all of `data/`, then the registry; verdict per candidate (`reuse` / `refresh` / `new` / `exclude`) | G2: nothing duplicated |
| **T4 Acquire** | The consumer (or up to 2 background agents) classifies each primary source by content, inspects paper pages for a PDF download, and returns canonical URLs, acquisition URLs, dates and claims — never numbers from memory. For a paper, prefer the publisher PDF; storing is §1.5, never a hand download. | — |
| **G3 Local copy** | Every source has the package required by its content type (§1.5): paper → complete PDF package or complete HTML bundle; web → page snapshot; video → transcript + `index.json` | G3: run `test_check_sources.py` and `check_sources.py`; paper packages must pass the type-specific checks below |
| **T5 Verify** | Open the local copy; spot-check the number on the page, not in the abstract; keep contradicting evidence | G4: traceable |
| **T6 Synthesize** | One report, contract in §6, negative evidence mandatory | G5: contract complete |
| **T7 Register** | `SOURCES.md` rows exist **before** the report is saved | G6: registry consistent |
| **T8 Archive** | Report + `_index.md`, `HANDOFF.md` updated, docs synced if behaviour changed, commit/push of the workspace's tracked files (or `push: not run` when `data/` is ignored), `computer://` link to the operator | — |

**Evidence of order:** a run log (or the transcript) records each stage; G1 writes `<D>_<slug>_scope.md` before T2.

**Paper completeness is not a URL check.** `paper` means a scholarly article even when its canonical
URL serves HTML. If its page offers a PDF download, acquire that PDF URL and verify the `%PDF-`
signature, `.txt`, full Docling copy, `index.json`, figures and tables. If no usable PDF exists, G3
accepts HTML only with full article text, a `.txt` reading copy, `paper-html.json`, and every declared
figure/table asset present; compare that inventory with the article itself. A title page, abstract,
snippet or bare HTML snapshot fails G3. Record unavailable full text as negative evidence, do not
claim the paper's findings, and move the report to `partial` when this blocks a required claim.
Historical HTML-only paper rows dated before the contract are reported `LEGACY_UNVERIFIED`; audit
them before relying on full-paper claims.

**Effort budget** (default): at most 2 background agents and ~30 sources per report; stop when two consecutive sources add no claim, and deliver a `partial` report naming the missing axes.
