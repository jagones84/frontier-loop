#!/usr/bin/env bash
# Exercise the video path, the `yt` batch branch of fetch_sources.sh and links.sh idempotency,
# without a download and without touching the real archive: every fixture lives under mktemp.
#
#   bash scripts/tests/test_yt_pipeline.sh
set -u
R=$(cd "$(dirname "$0")/../.." && pwd)
YT=/home/jagones/Repositories/yt-whisper-skill/scripts/yt_archive.py
pass=0
fail=0
ok() { echo "PASS $1"; pass=$((pass + 1)); }
no() { echo "FAIL $1"; fail=$((fail + 1)); }

# --- T1: pack an existing transcript as a source folder ------------------------
TMP=$(mktemp -d)
mkdir -p "$TMP/data"
TRANSCRIPT="$TMP/legacy.txt"
printf 'URL: https://www.youtube.com/watch?v=dQw4w9WgXcQ\nTitle: Test Video\n\nline one\nline two\n' > "$TRANSCRIPT"
OUT=$(python3 "$YT" --root "$TMP" --leaf AI/Test/Leaf --transcript "$TRANSCRIPT" --date 2026-11-09 2>&1)
FOLDER="$TMP/data/AI/Test/Leaf/sources/urls/2026-11-09_test_video_dQw4w9WgXcQ"
if [ -d "$FOLDER" ]; then ok "T1 folder created"; else no "T1 folder missing: $FOLDER"; fi
for f in 2026-11-09_test_video_dQw4w9WgXcQ.txt 2026-11-09_test_video_dQw4w9WgXcQ.md index.json url.txt; do
  if [ -s "$FOLDER/$f" ]; then ok "T1 $f"; else no "T1 $f missing/empty"; fi
done
if printf '%s' "$OUT" | grep -q '^BATCH   yt test_video https://www.youtube.com/watch?v=dQw4w9WgXcQ AI/Test/Leaf$'; then
  ok "T1 batch line is replayable"
else
  no "T1 batch line: $(printf '%s' "$OUT" | grep '^BATCH' || echo none)"
fi
if python3 -c "import json,sys; d=json.load(open('$FOLDER/index.json')); sys.exit(0 if d['video_id']=='dQw4w9WgXcQ' and d['format']=='archive-transcript/1' else 1)"; then
  ok "T1 index.json metadata"
else
  no "T1 index.json metadata"
fi
if grep -q '^> \*\*Source:\*\*' "$FOLDER/2026-11-09_test_video_dQw4w9WgXcQ.md" && ! grep -q '^URL: https' "$FOLDER/2026-11-09_test_video_dQw4w9WgXcQ.md"; then
  ok "T1 legacy header stripped"
else
  no "T1 legacy header not stripped"
fi
rm -rf "$TMP"

# --- T2: fetch_sources.sh routes `yt <slug> <url> <leaf>` correctly ------------
# The real YT_ARCHIVE is a Python script and fetch_sources invokes it with python3, so the stub must
# be Python too: a shell stub would fail on the first line and prove nothing.
STUB=$(mktemp --suffix=.py)
cat > "$STUB" <<'STUBEOF'
import sys
print("STUB_ARGS " + " ".join(sys.argv[1:]))
STUBEOF
chmod +x "$STUB"
BATCH=$(mktemp --suffix=.txt)
printf 'yt test_slug https://www.youtube.com/watch?v=dQw4w9WgXcQ AI/Test/Leaf\n' > "$BATCH"
BEFORE=$(cd "$R" && git status --porcelain --untracked-files=no)
OUT=$(cd "$R" && YT_ARCHIVE="$STUB" bash scripts/fetch_sources.sh --batch "$BATCH" 2>&1)
WANT="--root $R --leaf AI/Test/Leaf --url https://www.youtube.com/watch?v=dQw4w9WgXcQ --slug test_slug"
if printf '%s' "$OUT" | grep -q "STUB_ARGS $WANT"; then
  ok "T2 yt branch passes root/leaf/url/slug in order"
else
  no "T2 yt branch: $(printf '%s' "$OUT" | grep 'STUB_ARGS' || echo none)"
fi
if printf '%s' "$OUT" | grep -q 'FAIL yt'; then no "T2 reported a yt failure"; else ok "T2 no yt failure reported"; fi
# Compare against the state before the run, so a pre-existing edit (or a test being written) does not
# make this fail: the question is whether the batch replay touched a tracked file.
AFTER=$(cd "$R" && git status --porcelain --untracked-files=no)
if [ "$BEFORE" = "$AFTER" ]; then
  ok "T2 replay touched no tracked file"
else
  no "T2 replay changed tracked files: $AFTER"
fi
rm -f "$STUB" "$BATCH"

# --- T3: links.sh is idempotent ------------------------------------------------
OUT=$(cd "$R" && bash scripts/links.sh 2>&1)
if printf '%s' "$OUT" | grep -q '^link '; then no "T3 second run created new links"; else ok "T3 second run created nothing new"; fi
if [ -L "$R/.trae/skills/research" ] && [ -L "$R/.trae/skills/scientist-world" ]; then
  ok "T3 .trae/skills holds the two owned skills"
else
  no "T3 .trae/skills incomplete"
fi

echo "RESULT pass=$pass fail=$fail"
[ "$fail" -eq 0 ]
