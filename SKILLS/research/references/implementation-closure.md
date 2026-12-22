# Implementation and closure — A5 to A6


Hand the target the **evidence package**: report path, source keys, baseline, success metric and
acceptance protocol. The target's rules own the work; when the target is another project you do not
edit its code. When the target is the archive itself, the acceptance proof is its gate list plus CI,
and the change lands as one commit.

Record model, harness, configuration, `n`, environment, cost and date beside the result. **Measure
before you change:** the protocol names the number taken *before* the change, with the same `n`, and
the after number is compared against it, never against nothing. The evidence and independence rules —
raw output, spread, `n ≥ 5`, `single-run`, the second reader — are §10's and are not restated here.
**Never run
a benchmark or an eval unless the operator asks.** **A-G6:** the class's acceptance evidence (test
output, the diff and its re-read, row/byte counts, the rendered check) and its protocol are on disk,
`verified by:` names the command or the second reader, and the target's plan or ledger row points at
them.

**The verifier's contract is §10.** It says who may verify, what it is given (never the author's notes
or git history), the one adversarial probe it owes, and the verdict file it writes. A closure whose
verdict does not satisfy V1–V5 is not closed.

**The proposal page closes with it** (§4.9). In the same change that lands the work, the shipped row
gains its `resolution`, an unapplied row gains its disposition and reason, the decision block leaves
`operator: pending`, and a finished page is marked obsolete rather than deleted — so the page, not the
chat, says what is built.

**A6 — closure note**, in the target's research workspace:

```markdown
# Closure — <cycle id or anchor>
- Hypothesis: survived / refuted / partial
- Change: <target commit/hash or the artifact's new version> — <what changed>; the commit's `Source:` trailer names the key and its locator
- Measurement: <raw path> — <protocol, n, environment>
- Effect: <the measured result, with its label>
- Verified by: <command and the output path it wrote | second reader, and what they were given>
- Next anchor: <the implemented artifact, or the boundary exposed>
- Reopen: <parked seed ids and their condition>
```

**Close against the mandate, not against the plan.** The closure also carries a
**mandate reconciliation**: the mandate quoted from the anchor (the purpose test's two
sentences, §1 of the
entrypoint), then one line per baseline family and per landed, parked or rejected row — `met`,
`unmet — next cycle`, or `blocked — <named external blocker>`. **Anti-triviality:** a cycle whose
only landed rows are hygiene (documentation, formatting, a defect with no capability change) may
not close a mandate that asked for frontier parity; it closes as a defect-lane cycle and the
frontier mandate stays open, its next cycle named. Three **sense questions** are mandatory fields
in the closure, answered in prose, never left to the verdict file: what did the frontier require
that this cycle did not deliver? What does the artifact still lack, technique by technique? What
evidence would reopen or retire each unmet line? A closure without the reconciliation does not
satisfy A-G7.

A local experiment gets no `S-…` row; reference it by path.
 `data/CYCLES.tsv` is rendered from the
report front matter — never edited by hand. Update `HANDOFF.md` and the report's open questions in
the same session. **A-G7:** the hypothesis verdict, the result path, the commit or the artifact's new
version, and the next anchor are named; an oral-only result is not a closure.
