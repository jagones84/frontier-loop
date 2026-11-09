---
title: "Example report: what one filled report looks like"
date: 2026-01-15
topic: AI/Example_Leaf
question: Does the example artifact do what its design document declares?
type: audit
sources: [S-2026-01-15-001]
confidence: measured (module probed on the DGX; no live workspace audited)
supersedes: none
anchor: .agent/cycles/2026-01-15_example/00-anchor.md
target: example-target
proposal: .agent/cycles/2026-01-15_example/03-proposal.md
closure: none
---

# Example report: what one filled report looks like

## Scope

`example-target/src/example.py` at commit `0000000`, read against its design document §2.
Searched: the artifact, its references, one outside field. Excluded: marketing pages, because a
vendor page is never the identity of a claim.

## Method

Artifact read at a hash; five seeds from the gap ledger; three sources stored and read primary;
`<tool>` used for discovery only; every number below was spot-checked on the page, not in an
abstract. Not verified: the production configuration, which this archive cannot read.

## TL;DR

- The module returns `None` on success and an error string on failure [S-2026-01-15-001].
- Callers read that as "ok" wherever they test truthiness, so a failed check looks like a pass
  [S-2026-01-15-001].
- Five boundary cases have no fixture.

## Findings

The gate is a conjunction in disguise: success is the absence of a string, so any boolean context
inverts it. Measured: 3 of 9 call sites rely on truthiness. The paper's own §4 reports the same
trap in a different implementation [S-2026-01-15-001], which makes this a class of defect, not a
typo.

## Evidence table

| key | source | contribution | headline number + metric |
|---|---|---|---|
| S-2026-01-15-001 | Example paper | the sentinel-return trap and its frequency | 3 of 9 call sites `[author]` |

## Negative and contradicting evidence

Looked for a counter-example in the artifact's own suite and in the paper's reproduction notes;
found none. One blog claims the trap is harmless — not stored, because it carries no method.

## Open questions

- Does the verifier ever demote a run in production? Needs a `runs/` tree that does not exist.

## Coverage and dedupe record

New: `S-2026-01-15-001`. Reused: none. Excluded: 4 candidates already stored in another leaf.
KB mirror: not requested.
