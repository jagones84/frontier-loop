# The report contract


```text
<R>/data/<domain>/<leaf>/reports/YYYY-MM-DD_<slug>.md
```

The leaf is the narrowest applicable topic; the tree is the index (there is no second index file):

```text
AI/
  Harness/{Agent_Architecture_Orchestration, Multi_Agent_Systems, Tool_Use_MCP,
           Memory_Context, Coding_Agents, Browser_Computer_Use, Skills_Workflows,
           Evaluation_Benchmarks, Safety_Security_Governance, Long_Horizon_Reliability}
  LLMs/{Model_Architecture, Training_Fine_Tuning, Inference_Serving,
        Quantization_Compression, Local_Open_Weights, Reasoning, Multimodal,
        Embeddings_Retrieval, Evaluation_Leaderboards, Data_Synthetic_Data}
  ML_Methods/{Reinforcement_Learning_Post_Training, Interpretability, Efficient_Machine_Learning}
Medical/{Clinical_AI, Medical_Imaging, Clinical_Decision_Support, Bioinformatics,
         Drug_Discovery, Healthcare_Workflows, Public_Health_Epidemiology, Biosecurity}
Software_Engineering/{Codebase_Analysis, Debugging_Reliability, Testing_Evaluation,
                      Maintenance_Refactoring, Developer_Tools_IDEs, Security_Supply_Chain}
Robotics_Physical_AI/{Robotics, Embodied_Agents, Autonomous_Systems, Industrial_AI,
                      Simulation_Digital_Twins}
Data_Knowledge_Systems/{Retrieval_RAG, Knowledge_Graphs, Databases_Search, Data_Engineering}
Systems_Infrastructure/{GPU_Hardware, Distributed_Systems, Cloud_Deployment,
                        Networking_Security, Edge_On_Device_AI, Observability_Reliability}
Science/{Scientific_Discovery, Chemistry_Materials, Physics_Astronomy, Climate_Earth_Science}
Policy_and_Society/{AI_Governance_Regulation, Privacy, Societal_Impact, Education_and_Work}
Business/{Market_Competitive_Intelligence, Product_Strategy, Startups_Funding,
         Markets_Investing}
```

A new leaf only for a distinct subject that will recur; nearest parent otherwise. Folder and file
names in English. A report that belongs to two leaves gets **one** home and is linked from the other.
The tree grows from the question, not the reverse: when a subject has no leaf, create one under the
nearest parent, and split a leaf when it stops being one subject. Never force a source into an existing
leaf because that leaf exists.

```yaml
---
title:
date: YYYY-MM-DD
topic: <taxonomy leaf>
question: <one sentence, the question that was asked>
type: landscape | comparison | deep-dive | weekly-watch | audit
sources: [S-YYYY-MM-DD-NNN, ...]        # a closed range is allowed
confidence: high | medium | low | partial (+ one clause; never a compound such as medium-high)
supersedes: <path or none>
# `anchor` and `target` always; question door uses `none` for both; artifact door uses both paths
# `proposal` when one exists; `closure` once the target closes the cycle
anchor: <path to the artifact anchor brief, or none for a question>
target: <target project or path, or none for a question>
proposal: <path to the proposal page or round, or none>
closure: <path to the closure note, or none>
---
```

Mandatory sections, in this order: **Scope** (searched, excluded, why) · **Method** (agents,
sources, dedupe verdict, what was *not* verified) · **TL;DR** (8–10 bullets, each a claim with
its key or locator) · **Findings** (prose; every number carries a key and a label) · **Evidence
table** (key / source / contribution / headline number + metric) · **Negative and contradicting
evidence** (never empty; if none, say you looked and did not find it) · **Open questions** ·
**Coverage and dedupe record** (new / reused / excluded; KB mirror `yes | not requested`). Gate 3
checks these eight headings, in this order, for reports dated 2026-11-11 or later.

The report is English, always (quoted text keeps its language under an English gloss); front-matter
paths are repo- or target-relative, never absolute. Gate 3 checks both for the same reports.

Every run also emits its `<D>_<slug>_index.md` beside the report, from
`render_indices.py --run --report <file>` — never hand-assembled; gate 5 fails without it.

**Method states the citation accuracy.** Give the number of keys, how many resolve, and the
spot-check sample (`n` keys; per key, the number re-read at its locator line); the run index repeats
the counts. A key that resolves but does not support the sentence it is attached to is a failed
citation, not a formatting issue.

A filled report and its run index ship under `template/data-example/`: read them for the shape.

No padding: 60 lines that answer the question beat 400 that survey it. A published conclusion changes
in a **new dated file** with `supersedes:`; a pointer repair is a typo fix.

A pointer (`anchor:`, `proposal:`, `closure:`) says `none`, `pending`, or a path that exists; gate 3
resolves it from the archive root or the folder that holds it.

For reports dated **2026-11-14 or later**, `target:` is mandatory. An unanchored question report uses
`anchor: none` and `target: none`; an artifact-cycle report names both the anchor and target. Gate 3
rejects a missing/mismatched pair and a TL;DR outside 8–10 bullets. Earlier reports keep their
existing contract date; do not silently rewrite them.

### 6.1 Reading sources

- **Primary sources only.** A blog, an aggregator or a social post is a **lead**: trace it to the
  owner of the claim.
- **Label every number:** `[author]` (the paper's authors), `[board]` (benchmark maintainers'
  re-run), `[first-party]` (vendor's own experiment), `[local]` (measured here, environment
  recorded).
- Never mix a paper number with a leaderboard number under the same benchmark name; quote the
  metric, the `n`, and the CI when published. Conflicting numbers stay conflicting: report both,
  name the protocol difference, say which one this report relies on. Quotes are verbatim with a
  locator.
- **No fabrication, ever** — an invented citation, id, date or percentage invalidates the report.
  `UNVERIFIED` is acceptable; a guess is not. Secrets never enter a report, a source file or a
  command line.
- **Benchmarks:** never run one unless the operator asks; if asked, record arm, model, harness, task
  set, environment, `n`, cost and date, and report per-task results. A gap under 3 percentage points
  is not a finding; a run where every arm passes everything is `SATURATED`. Treat benchmark papers
  as hypotheses, and prefer sources with an audit trail.
- **An external knowledge-base mirror** is opt-in on explicit request only, is never a dedupe
  store, and is never ingested as a side effect: state `KB mirror: yes | not requested` in the
  coverage section.

| need | use | never |
| --- | --- | --- |
| a paper's claim, mechanism or number | the arXiv `abs`/`pdf` (or DOI) + local copy | a blog summary of it |
| a benchmark's standing | the official leaderboard, snapshotted | an aggregator's table |
| discovery: "what exists on X" | `tavily` / `perplexity`, then trace to the owner | citing the answer itself |
| release tracking | `rss-feeds` | memory of what was released |
| practitioner signal | `reddit-reading`, forums | treating it as evidence of capability |
| a spoken source | `yt-whisper-skill` → transcript, then the paper it describes | quoting it as peer-reviewed |
| specs, vendor behaviour | official docs / spec version URL, snapshotted | a Stack Overflow answer |

### 6.2 Appraising a paper source

For each paper a conclusion rests on, record its research question, method, finding and stated
limitation, and rate its claim `strong | moderate | weak` at the locator, by criteria its type sets:
empirical → design and statistics; theoretical → proof; survey → coverage; systems → deployment. A
`weak` claim carries no load-bearing conclusion or `frontier` tier, whatever the venue, and a paper
is judged against its own question, not the seed that found it.

### 6.3 Synthesizing the corpus

A multi-source report names the themes the corpus holds, where it converges, where it disagrees
(including a protocol difference) and the gap it leaves open; a set too small or too heterogeneous
says so; listing sources one after another is a failed T6. These axes add no heading.
