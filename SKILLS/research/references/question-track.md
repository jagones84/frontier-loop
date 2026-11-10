# Question track — T0 to T8


```text
T0 TRIAGE ──► G1 SCOPE ──► T2 DEDUPE ──► G2 ──► T4 ACQUIRE ──► G3 ─┐
                                                                    │
              T8 ARCHIVE ◄── G6 ◄── T7 REGISTER ◄── G5 ◄── T6 SYNTHESIZE ◄── G4
```

| step | what happens | gate |
| --- | --- | --- |
| **T0 Triage** | Is this research? Which decision does it feed? What is the freshness window? | — |
| **G1 Scope** | Name the question, the leaf and the inclusion/exclusion criteria **before** searching. A scope written after the search is a rationalization. | scope fixed |
| **T2 Dedupe** | §1.7 across all of `data/`, then the registry; verdict per candidate (`reuse` / `refresh` / `new` / `exclude`) | G2: nothing duplicated |
| **T4 Acquire** | Background agents read primary sources and return URLs, ids, dates and claims — never numbers from memory. Storing is §1.5, never a hand download. | — |
| **G3 Local copy** | Every quoted source has its type's reading copy (§1.5): PDF → `.md` + `index.json`; web → snapshot; video → transcript + `index.json` | G3: `%PDF-`/snapshot, `url.txt`, `index.json` when the type has one |
| **T5 Verify** | Open the local copy; spot-check the number on the page, not in the abstract; keep contradicting evidence | G4: traceable |
| **T6 Synthesize** | One report, contract in §6, negative evidence mandatory | G5: contract complete |
| **T7 Register** | `SOURCES.md` rows exist **before** the report is saved | G6: registry consistent |
| **T8 Archive** | Report + `_index.md`, `HANDOFF.md` updated, docs synced if behaviour changed, committed and pushed, `computer://` link to the operator | — |

**Effort budget** (default): at most 2 background agents and ~30 sources per report; stop when two
consecutive sources contribute no new claim; if the budget runs out, deliver a `partial` report with
the missing axes named. Independent source families go to independent agents in one batch.
