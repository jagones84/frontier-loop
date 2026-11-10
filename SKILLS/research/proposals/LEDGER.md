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
