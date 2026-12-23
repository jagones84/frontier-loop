# Synthetic input — the third door (X0 to X3, then the artifact track)


Material the operator hands over **about** a class — screenshots or photos of
diagrams, infographics, slides; pasted text, notes, concept lists; social
reels/shorts/posts mined for ideas; a paper, article or transcript to apply —
is not the artifact and is not a question. It is a claim set. This door turns
it into one faithful, organised text artefact — the **master** — that the
artifact track (§3) can consume without re-opening the input, and it stops
there: every verdict, screen and proposal is §3's, unchanged.

The master is an input to the cycle, filed with it: §9 gives both homes — the
target's research store beside the other cycle artefacts, or `00-master.md` in
the run folder when the archive is the target. The input as received is kept
read-only beside it under `input/`, named and counted at X0, and read at a hash
like any artifact (§3). The input itself gets **no `S-…` row**: it is
operator-supplied data, not a retrieved source. The sources its topics lead to
are stored and registered normally (§1) when A2 retrieves them.

### 13.0 X0 — intake and inventory

Fix what the input is, what the target is, and what is **not** present,
before any extraction spend:

- **Inventory, exact.** Count the items, name each (file, post, page), its
  type and its provenance — who made it, where it came from. State what the
  set is not: screenshots of a video are not the video; a caption is not a
  frame; a grid thumbnail is not the post. An item that cannot be accounted
  for is named in the master header, not silently skipped.
- **Target and mandate.** The target artifact `<T>`, its class, its trunk
  and HEAD, and the purpose test's two sentences (the entrypoint's opening)
  go in the master header; for this door the first sentence is written about
  the target, with the input as the class material that prompted it. The
  mandate checklist — extraction, storage, augmentation, gap, proposal,
  implementation? — is written here; §5 reconciles against it.
- **Topic split, provisional.** Name the macro-topics the input appears to
  carry (one per subject, or fewer where subjects share a topic). X1
  confirms or corrects the split against what the sources actually show;
  the split recorded at X0 is a claim, not a boundary.

**S-G1:** every input item is in the inventory or named as unaccounted; the
master header carries target, HEAD and the two purpose sentences.

### 13.1 X1 — verbatim extraction

Read every item **as what it is**: an image as an image, a document in full,
a video by its frames (a reel archive's frame extraction and
frame-verification are the owning procedure's stages, not restated here —
the master cites their output). OCR text, captions, filenames and alt-text
are claims to verify against the item itself, never substitutes for reading
it.

- **Verbatim.** Titles, headings, labels, body words, numbers, units, code,
  footnotes and the source lines printed on the artefact — retained in the
  source's own wording, even where it is wrong or marketing. Correction is
  X3's, flagged as correction; the extraction is never silently rewritten.
- **Structure, not just words.** For a diagram or infographic record the
  schema: boxes and panels in reading order, grouping, hierarchy, arrows and
  what they connect, emphasis only where it carries meaning, and any worked
  example with its numbers.
- **One section per subject**, in the input's own order unless a different
  order is declared in the header with its reason; a shared glossary for
  terms repeated across subjects; cross-references where one concept appears
  in several subjects.

### 13.2 X2 — illegibility and the coverage gate

Anything unreadable — cut off at an edge, covered by platform chrome
(like/comment overlays, subtitle popups, follow bars), overlapped, or
ambiguous between two readings — gets an explicit `ILLEGIBLE:` or
`UNCERTAIN:` entry **in place**, with what is visible around it. Chrome is
recorded as chrome where it covers content; it is never extracted as a
concept. Never guess-fill: a completed-looking master with silent holes is
a defect of the run, and any verdict resting on a guessed word is void.

**S-G2 (coverage):** input item count equals master section count; every
section traces to its item; the illegible list is non-empty, or the master
states "nothing illegible" after a deliberate second pass over every item.
A reader can open any item and find its full text — or its `ILLEGIBLE:`
entry — in the master.

### 13.3 X3 — the concept map and the augmentation

**The map.** After the per-subject sections, one map for the whole input:
each concept, the subjects it appears in, and its relations, typed —
`prerequisite-of`, `part-of`, `alternative-to`, `conflicts-with`,
`example-of`. A Mermaid graph or a relation table; prose that says only
"these are related" is not a map. The map is built from read content, never
from word overlap: shared words across subjects are not a shared topic.

**The augmentation.** Research on the door's topics is not a stage of this
door: it is the artifact track's own machinery, run once the master feeds
it (§13.4). Where that research corrects the input — a concept the input
presents as frontier that the corpus shows superseded, two input "concepts"
that are one technique under two names, a printed citation that does not
resolve — the correction is appended to the master's section as an
**augmentation block**, each claim tied to its stored source key, and the
map gains the research-derived relations, marked as such, distinct from the
input-derived ones. The stage-1 text is never edited by augmentation: a diff
of the master across A3 shows additions only. A printed "Sources:" line on
the input is a starting list for A2, verified like any lead (§1.7); a
citation that does not resolve is recorded as unverified in the block, not
repeated as fact.

### 13.4 The hand-off — the master feeds the artifact track

The door ends here. From the master, the run is an ordinary artifact cycle
(§3), with three bindings:

| master artefact | feeds | as |
| --- | --- | --- |
| per-subject sections + topic split | B0 (§3.2) | candidate capability families and their techniques — each still needs its own stored, tiered source before it is a baseline row; the input itself is never a B0 source |
| concept map | B0, A1 | the join key: one technique under two input names is one baseline technique and one ledger row, not two |
| illegible list | A1 | a gap whose only evidence sits under an `ILLEGIBLE:` entry is `unmeasured`, with the re-acquisition (a clean copy of the item) named as its probe — never a verdict |

- **A0 is the target's, unchanged.** The study reads `<T>`, not the master;
  a "gap" found by reading the input alone is a B0/A1 candidate, never a
  ledger row of the artifact's own provenance.
- **Verdict vocabulary is §3.3's.** Per item, the ledger's `DONE / PARTIAL /
  MISSING` with a locator, then the two-lane value screen. A five-way
  working vocabulary a caller brings (already / partial / missing-valuable /
  missing-not-valuable / noise) maps onto it — `missing-valuable` and
  `missing-not-valuable` are the screen's two exits for a `MISSING` row,
  `noise` is a row the screen rejects as no real technique — and is never
  recorded beside it as a second taxonomy.
- **Storage is §1's.** Per-topic frontier research is A2 (§3.4): dedupe
  first, at most four new sources per cycle, full package per §1.5,
  registry row per §1.6. This door adds no archive, no registry and no
  second copy of anything.
- **Coverage is total; the cap is pace, not scope.** Frontier research is
  mandatory for **every** subject of the input: each master section carries
  either an augmentation block with its stored source(s) or the cycle's
  explicit no-source entry. The A2 cap of at most four new sources per cycle
  bounds one cycle's spend, never the mandate's scope — where the input's
  subjects outrun a single cycle's cap, cycles **concatenate inside the same
  mandate** until every subject is covered. A subject left unrun by the cap
  is a mandate line still open, not a closed cycle.
- **Delegated execution**, when the mandate splits the topics across
  specialists, is §14's annex; the upgrade brief (§12) remains the
  instrument that hands rounds to an agent inside `<T>`.

**S-G3:** every master section carries either an augmentation block with at
least one stored source key or the cycle's explicit no-source entry from A2 —
and that coverage is total, the four-source cap never closing the mandate over
an uncovered subject (cycles concatenate until every subject is covered); no
stage-1 text was altered; every B0 family the master proposed is either a
baseline row with its own source or a recorded skip.
