# Prediction ledger

One row per iteration from I15 on. `predicted` is written before the change; `observed` and `hit`
(`yes`, `partial`, `no`) after it. A miss is a finding, not a failure. Never edited to match an outcome.

| page | iteration | predicted | observed | hit |
| --- | --- | --- | --- | --- |
| `2026-11-11_i15.md` | I15 | procedure `1357 → 1372` (±10); checks `27 → 28`; probes `11 → 12`; shingles `13` | lines `1369`; checks `28`; probes `12`; shingles `13` | yes |
| `2026-11-11_i16.md` | I16 | procedure `1369 → 1378` (±8); checks `28 → 29`; probes `12 → 13`; shingles `13` | lines `1369` (unchanged — the check lives in a script, not the procedure); checks `29`; probes `13`; shingles `13` | partial |
| `2026-11-11_i17.md` | I17 | procedure `1369` (±3, script-only); checks `29 → 30`; probes `13 → 14`; shingles `13` | lines `1369`; checks `30`; probes `14`; shingles `13` | yes |
| `2026-11-11_i18.md` | I18 | procedure `1369 → 1373` (±5); checks `30 → 31`; probes `14`; shingles `13` | lines `1373`; checks `31`; probes `14`; shingles `13` | yes |
| `2026-11-11_i19.md` | I19 | procedure `1373` (±2, script + payload); eval checks `31`; probes `14`; valid reports `46/51 → 51/51` | lines `1373`; checks `31`; probes `14`; valid reports `51/51` | yes |
| `2026-11-11_i20.md` | I20 | procedure `1373` (±2, script); eval checks `31`; probes `14`; HTML files `6`, broken `0` | lines `1373`; checks `31`; probes `14`; HTML links `10`, broken `0` | yes |
| `2026-11-11_i21.md` | I21 | procedure `1373` (±2, script); eval checks `31`; probes `14 → 15`; shingles `13` | lines `1373`; checks `31`; probes `15`; shingles `13` | yes |
| `2026-11-11_i22.md` | I22 | procedure `1373` (±2, script + pages); eval checks `31`; probes `15`; compact separators `11 → 0` | lines `1373`; checks `31`; probes `15`; separators `13 → 0` — the twelve pages and the ledger, three more files than predicted | partial |
| `2026-11-11_i23.md` | I23 | procedure `1373` (±2, script); eval checks `32 → 33`; probes `15 → 16`; shingles `13` | lines `1373`; checks `33`; probes `16`; shingles `13` | yes |
| `2026-11-11_i24.md` | I24 | procedure `1373` (±2, script); eval checks `33 → 34`; probes `16 → 17`; shingles `13` | lines `1373`; checks `34`; probes `17`; shingles `13` | yes |
| `2026-11-11_i25.md` | I25 | procedure `1373` (±2, script); eval checks `34 → 35`; probes `17 → 18`; shingles `13` | lines `1373`; checks `35`; probes `18`; shingles `13` | yes |
| `2026-11-11_i26.md` | I26 | procedure `1373 → 1395` (±5, §I.13); eval checks `35 → 36`; probes `18 → 19`; self-improvement `351 → 373` | lines `1395`; checks `36`; probes `19`; self-improvement `373` | yes |
| `2026-11-11_i27.md` | I27 | procedure `1395` (±2, script + pages); eval checks `36 → 37`; probes `19 → 20`; shingles `13` | lines `1395`; checks `37`; probes `20`; shingles `13`; 52 row ids | yes |
| `2026-11-11_i28.md` | I28 | procedure `1395` (±2, gate + template); eval checks `37`; probes `20`; reports scanned `51 → 52`, valid `52/52` | lines `1395`; checks `37`; probes `20`; `contract_checked=52`; a temporary `measured` failed gate 3 and was restored | yes |
| `2026-11-11_i29.md` | I29 | procedure `1395 → 1397` (±3); eval checks `37`; probes `20`; TL;DR bullets `n=35`, bare `5 → 0` | lines `1396`; checks `37`; probes `20`; `tldr_bullets=35`, bare `0`; a temporary removal failed gate 3 and was restored | yes |
| `2026-11-11_i30.md` | I30 | procedure `1396` (±2); eval checks `37 → 38`; probes `20 → 21`; batch lines `n=359`, malformed `0` | lines `1396`; checks `38`; probes `21`; 359 lines, malformed `0` | yes |
| `2026-11-11_i31.md` | I31 | procedure `1396 → 1392` (±3); eval checks `38`; probes `21`; shingles `13 → 10` (±1) | lines `1396` (the paths were replaced in place); checks `38`; probes `21`; shingles `4` — three fewer than predicted | partial |
| `2026-11-11_i32.md` | I32 | 14 fixes mapped, `11` instrumented, `3` prose; report passes gate 3 and gate 5 on first run; checks `38`; probes `21` | 14 mapped, `11` / `3` as predicted; the report failed gate 3 twice (two TL;DR bullets) and gate 5 once (no run index) before passing | partial |
| `2026-11-11_i33.md` | I33 | procedure `1396 → 1400` (±4); checks `38`; probes `21`; shingles `4 → 6`; three seeded failures, five legitimate reports green | lines `1400`; checks `38`; probes `21`; shingles `5`; gate 3 `contract_checked=54`; three seeded failures reproduced; the prediction was written after the change (declared in the page) | partial |
| `2026-11-11_i34.md` | I34 | procedure `1400 → 1400` (±0, paid by compression); checks `38 → 39`; probes `21 → 22`; one rehearsal; the consumer's first report rejected by gate 3 at least once, with classes already named in `report.md` | lines `1400`; checks `39`; probes `22`; one rehearsal, gate 3 PASS on its first sandbox round with no rejection; four ambiguities found instead (N16–N19) | partial |
| `2026-11-11_i35.md` | I35 | procedure `1400 → 1400` (±1); rehearsal 2 stores its sources in `<R>` and opens no `SOURCES.md` under `<T>`; one seeded dangling pointer fails gate 3 | lines `1400`; 15 registry rows in `<R>`, no `SOURCES.md` in `<T>`, target code unchanged; seeded pointer FAIL; one real dangling pointer found in a shipped report and repaired; three harness-level ambiguities (N20–N22). I35-4's falsifier was written after its change (declared in the page) | partial |
| `2026-11-11_i36.md` | I36 | procedure `1400 → 1400` (±1, paid by compression); checks `39`; probes `22 → 23`; both records carry `skill: … vNN`; the strip probe fails `consumer_run` | lines `1400`; checks `39`; probes `23`; both records carry the version they ran (v47 and v48); `rehearsal_without_skill` fails as predicted | yes |
