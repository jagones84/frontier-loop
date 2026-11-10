# Implementation and closure — A5 to A6


Hand the target the **evidence package**: report path, source keys, baseline, success metric and
acceptance protocol. The target's rules own the work; when the target is another project you do not
edit its code. When the target is the archive itself, the acceptance proof is its gate list plus CI,
and the change lands as one commit.

Record model, harness, configuration, `n`, environment, cost and date beside the result. **Measure
before you change:** the protocol names the number taken *before* the change, with the same `n`, and
the after number is compared against it, never against nothing. If the run-to-run spread exceeds the
effect, the result is `inconclusive` — not a win. Evidence is the command and its raw output on disk;
a summary of the output is not evidence, and the agent's own judgement is not either. A variable metric
has a floor: `n ≥ 5` with its spread, or the result is labelled `single-run`. **The verifier is not the
author:** where a deterministic command exists, that command is the verifier; where none exists (prose,
a design judgement), acceptance needs a second reader who never saw the author's notes or git history.
**Never run
a benchmark or an eval unless the operator asks.** **A-G6:** the class's acceptance evidence (test
output, the diff and its re-read, row/byte counts, the rendered check) and its protocol are on disk,
`verified by:` names the command or the second reader, and the target's plan or ledger row points at
them.

**The verifier's contract is §10.** It says who may verify, what it is given (never the author's notes
or git history), the one adversarial probe it owes, and the verdict file it writes. A closure whose
verdict does not satisfy V1–V5 is not closed.

**A6 — closure note**, in the target's research workspace:

```markdown
# Closure — <cycle id or anchor>
- Hypothesis: survived / refuted / partial
- Change: <target commit/hash or the artifact's new version> — <what changed>
- Measurement: <raw path> — <protocol, n, environment>
- Effect: <the measured result, with its label>
- Verified by: <command and the output path it wrote | second reader, and what they were given>
- Next anchor: <the implemented artifact, or the boundary exposed>
- Reopen: <parked seed ids and their condition>
```

A local experiment gets no `S-…` row; reference it by path. `data/CYCLES.tsv` is rendered from the
report front matter — never edited by hand. Update `HANDOFF.md` and the report's open questions in
the same session. **A-G7:** the hypothesis verdict, the result path, the commit or the artifact's new
version, and the next anchor are named; an oral-only result is not a closure.
