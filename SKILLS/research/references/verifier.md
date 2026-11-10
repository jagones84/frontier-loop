# Verifier — an independent verdict (A6)

The author of a change is the worst judge of it: they know what they meant, which run "looked right",
and which failure they already explained away. A-G6 names `verified by:` in the closure; this file is
what that name has to mean. A verdict that does not satisfy V1–V5 is not a verdict, and a closure that
carries one is not closed.

### V.1 Who verifies

A **different agent family** from the one that wrote the change — another model, not another session of
the same one — or the target's own verifier role when it has one. It is given the history-free export and
nothing else. When no independent agent exists, the verifier is the **deterministic command**, and the
verdict says `independence: command-only`; where neither exists, the row stays `not verified`.

### V.2 What it receives — and nothing else

| it gets | it never gets |
| --- | --- |
| the artifact at the change (a commit, a version, a file set) | the author's notes, drafts, prompts or session log |
| the claim, one sentence: what was supposed to improve | the author's git history or the diff's narrative |
| the exact command, and the before number with its source | the report that argues for the change |
| the raw output path, and the `n` and environment it was taken in | an explanation of why a number moved |

### V.3 What it does

1. **Run the command exactly as written.** If it needs an undocumented environment or a manual step,
   that is a defect in the claim, not something to work around.
2. **Re-derive the number from the raw output**, never from a summary of it.
3. **Compare before and after** with the claim's noise rule; a gap inside the spread is `inconclusive`.
4. **Try to break it once**: the boundary input, the empty case, the load the author did not use, the
   second run. One adversarial probe, recorded whether it passes or fails.
5. **Verdict**: `pass | fail | inconclusive`, and the condition that would change it.

### V.4 What it writes

`<T>/.agent/docs/research/<D>_<slug>-verdict.md` — beside the closure note, never a report:

```markdown
# Verdict — <claim, as received>
- Command: <exact, copy-pasteable>
- Raw output: <path>
- Result: <the number, re-derived from the raw output>
- Before: <the number and where it came from>
- Noise: <spread, or n/a>
- Adversarial probe: <what was tried> → <what happened>
- Verdict: pass | fail | inconclusive
- Would change it: <the condition>
- Independence: different-family | command-only
```

### V.5 Rules

- **It never repairs.** It reports a failure; the author's pass fixes it and sends it back. A `fail`
  returns the row to A5 **once**, with the verdict as the criteria; a second `fail` parks the row and
  says what would reopen it.
- A summary is not evidence; the command's output is. The author's judgement is not evidence at all.
- `n < 5` on a variable metric is `inconclusive` unless the claim itself is labelled `single-run` — and a
  `single-run` result cannot be a `pass` for a row above `R1`.
- A `pass` whose only source is the author's own notes is invalid, whatever it says.
- The verdict is not a report: no `S-…` row, no leaf index entry, no citation. It belongs to the closure.

### V.6 Wiring

| stage | what it does |
| --- | --- |
| A5 | produces the change, the before number, the after number and the raw output |
| A6 | the closure's `verified by:` points at the verdict file; `fail` and `inconclusive` are recorded as they are |
| A4 | a row that cannot reach a verifier stays `not verified` and is ranked as such |
