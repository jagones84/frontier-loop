# The 75-question battery

**Appendix A — the battery.** Answer every **[MUST]** in writing; the rest in one line. Sixteen are
mandatory. If a `[MUST]` cannot be answered, park the row and name the unanswered question.

*A. Problem and evidence*
1. **[MUST]** What exactly breaks or is wasted today, who feels it, and where is the baseline located? One sentence, operator terms.
2. **[MUST]** Is it already solved? DONE / PARTIAL / MISSING, with a locator.
3. **[MUST]** Is the evidence observed locally, first-party, benchmark-reported, or a paper-only hypothesis?
4. What happens if we do nothing for 90 days? Is the cost growing or flat?
5. Is this a symptom of a different defect — a missing owner, a second truth, stale config?
6. Can it be reproduced deterministically? If not, why not?

*B. Value and return*
7. **[MUST]** The expected return versus doing nothing, as a measurable or directly verifiable outcome and a horizon; not "better".
8. Who benefits daily, and how often?
9. What is the smallest version that proves the value? Can it be report-only?
10. What result would falsify the claim and make us drop it?
11. Is the value reachable through config or an existing tool? Name the cheaper path.
12. Is this a capability or hygiene? Both are valid; say which.

*C. Entropy and cost*
13. **[MUST]** What does it add — files, symbols, config keys, endpoints, events, UI, states, branches, dependencies, tests?
14. **[MUST]** Does it create a second truth: a copied value, a second lookup, a duplicate owner, a parallel path?
15. Does it add a concept the operator must learn? Can it reuse an existing one?
16. Does it touch the hot path, and what does it cost there? If not measured, say `not measured`.
17. Is the artifact simpler or more complex after it? What can be deleted in the same change?
18. Is the maintenance surface worth the return over no change? State the net in one sentence; if it is not positive, reject or park the row.
19. Does the acceptance pin behaviour, or only the new shape?
20. Does it create state that can go stale, or a branch that can rot?

*D. Placement and feasibility*
21. **[MUST]** Where does it belong — config, procedure, rule, module, section, route, table? Why not the cheaper one?
22. **[MUST]** What existing hook, field, table or section can it use? Locator.
23. What must be built from zero? Is that the minimum?
24. Does it need a model call, a benchmark, a migration or the network? Is that allowed now?
25. Is it reversible? Name the rollback.
26. Can it sit behind a flag, or is the flag itself entropy?
27. Does it work on every environment the target supports?
28. Does it preserve the target's operating contract — deploy, data home, secrets, permissions?

*E. Safety and failure*
29. **[MUST]** What can break — a gate, a verification, an approval path, a published contract, a truthful UI?
30. What happens on bad input, missing config, a crash, a rate limit, a partial write?
31. Does it widen what the system or the agent can do or see? Is the approval path intact?
32. Does it create a shortcut to evaluation data — labels, tests, hidden files?
33. Does it make a silent failure possible? How is it surfaced?
34. Is the default fail-closed at the boundary?

*F. Dependencies and blast radius*
35. **[MUST]** What depends on it? The impact map, from a grep or a cross-reference sweep.
36. What must change in the same commit, or the thing breaks?
37. Does it depend on another proposal? Which, and why?
38. Does it conflict with an open plan item? Cite the id and its status.
39. Does it duplicate a closed item? Cite the hash or the test; do not reopen it silently.
40. Does it need a migration or backfill? Is that a second project?

*G. Measurement and proof*
41. **[MUST]** What proves it works — a test, a live check, a benchmark, a re-read, a screenshot?
42. Which deterministic gate runs it?
43. Which live or rendered check runs it?
44. What are the baseline and the after? Is it n=1? Say so.
45. What does the proof cost — tokens, minutes, money, reviewer time?
46. If the proof fails, what is next: fix, park or drop?

*H. Alternatives and non-goals*
47. **[MUST]** Two or three alternatives, including "do nothing"; if no change wins, do not propose the row.
48. Why is the chosen one better? State the trade-off.
49. What is explicitly out of scope?
50. What will a reviewer attack first? Answer it in the row.

*I. Decision and ranking*
51. **[MUST]** The rank score, with the six axes shown.
52. What is the tie-break — impact, then reversibility, then lower entropy?
53. What is the decision the operator must make, one-word answerable?
54. What is the order, with one reason per position?

*J. Source-to-target transfer*
55. **[MUST]** Does the source's setting match ours — model, data, benchmark, harness, budget, failure distribution? Name the mismatch.
56. **[MUST]** The claim, exactly, in one sentence a test or a re-read could falsify.
57. What is the minimal reproduction (R1), and what does it cost?
58. Which details are missing from the source (tacit knowledge), and what is the assumption for each?
59. What is adapted, and where does the adaptation stop being valid?
60. Fidelity grade: **A** reproduced here, **B** first-party with code or data, **C** benchmark-reported, **D** paper-only.
61. Where could our version run but mean something else (semantic drift)?
62. Does the source's gain survive a matched baseline and a matched budget?
63. What would the authors say we got wrong?
64. Which part of the claim can be tested without a model or a benchmark? Do that first.
65. If the reproduction fails, is the row dropped, or is the claim parked with the evidence?
66. Does the adaptation add a second mechanism, or replace one? Prefer replace.

*K. Adherence to the target*
67. **[MUST]** Which module or section owns this concern today? Does the change live there?
68. Does it invert a dependency, cross a layer, or create a cycle?
69. Does it use an existing name, or invent a synonym?
70. Is every path, threshold, model and secret in config, not in prose or code?
71. Is the failure mode explicit, and is the boundary fail-closed?
72. Can the change be seen in the log, the record, the UI or the diff?
73. Is the hot path measured, or untouched?
74. Does it widen access, leak a secret, or shortcut evaluation data?
75. Is there a deterministic check for the behaviour, not only the shape?

**Appendix B — fidelity ledger:** one row per source claim (claim, source key, disposition, local
adaptation, row id). **Appendix C — decision record:** the block above. A later round carries its own
A for its full rows, its own B for the claims it adds, and its own C.

**Report front matter** — the block in §6. **Index front matter** — `date, report, slug, batch,
sources, generated` (see any `*_index.md`). **Closure note** — the block in §5.
