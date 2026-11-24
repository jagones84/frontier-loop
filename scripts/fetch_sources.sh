#!/usr/bin/env bash
# Raw-source acquisition for the research archive (idempotent, resumable).
#
# The URL is the primary record: every source owns one folder, named after it.
#   data/<domain>/<leaf>/sources/urls/<stem>/url.txt        canonical URL + recipe (versioned)
#   data/<domain>/<leaf>/sources/urls/<stem>/<stem>.pdf|.html
#   data/<domain>/<leaf>/sources/urls/<stem>/<stem>.txt       pdftotext companion
#   data/MANIFEST.tsv   (generated: sha256, bytes, url, fetched_at, owning leaf)
#
# Batch files live in scripts/batches/*.txt, one acquisition per line:
#   <arxiv-id> <slug> <leaf>            -> https://arxiv.org/pdf/<arxiv-id>
#   web <slug> <url> <leaf>             -> snapshot of an official page
#   yt <slug> <url> <leaf>              -> video: transcript + archive-transcript/1 via yt-whisper-skill
#   repo <slug> <url> <leaf>            -> pinned repository package (storage §1.9: commit, licence,
#                                          README/docs/TREE snapshot; the code bytes are not copied)
# `leaf` is the taxonomy path, e.g. AI/Harness/Memory_Context.
# Lines starting with '#' are ignored.
#
# Usage: fetch_sources.sh [--batch scripts/batches/<file>.txt]
#        no argument -> every batch file, in name order (idempotent: valid files are skipped)
set -u

# Snapshot date prefix for web folders. Defaults to the fetch day; override it
# (`DATE=2026-11-01 bash scripts/fetch_sources.sh --batch ...`) to recreate a
# historical path exactly.
DATE="${DATE:-$(date +%F)}"
. "$(cd "$(dirname "$0")" && pwd)/lib/config.sh"
ROOT="$(archive_root)"
mkdir -p "$ROOT/data" "$ROOT/scripts/batches"
echo "ARCHIVE_ROOT=$ROOT"

DATA="$ROOT/data"
BATCHES="$ROOT/scripts/batches"
MANIFEST="$DATA/MANIFEST.tsv"
mkdir -p "$DATA" "$BATCHES"
[ -f "$MANIFEST" ] || printf 'arxiv_id\tslug\tpdf\tbytes\tsha256\tsource_url\tfetched_at\tleaf\n' > "$MANIFEST"

echo "ROOT=$ROOT"
echo "pdftotext=$(command -v pdftotext || echo MISSING)"
echo "curl=$(command -v curl || echo MISSING)"

# A URL record is written only when missing; render_indices.py owns the final content
# (key, title, status) once the source is registered.
write_url_record() {
  local file="$1" url="$2" recipe="$3"
  if [ -s "$file" ]; then return 0; fi
  {
    echo "key: unregistered"
    echo "canonical_url: $url"
    echo "acquired_via: $recipe"
    echo "fetched_at: $(date -Iseconds)"
    echo "status: fetched"
  } > "$file"
}

# The source's own publication date, from the arXiv Atom API, written once as `published.txt`.
# `md_format.py` reads it into the front matter; when the API is unreachable the arXiv id's YYMM is
# the fallback, so a network failure degrades the precision and never blocks the fetch.
fetch_published() {
  local id="$1" folder="$2"
  [ -s "$folder/published.txt" ] && return 0
  local date
  date=$(curl -sL --retry 2 --retry-delay 3 -A "research-archive/1.0 (contact: local)" \
    "https://export.arxiv.org/api/query?id_list=${id}" 2>/dev/null \
    | tr -d '\n' | sed -n 's:.*<published>\([0-9][0-9-]*\)T.*:\1:p' | head -1)
  if [ -n "$date" ]; then
    printf '%s\n' "$date" > "$folder/published.txt"
    echo "DATE ${id} ${date}"
  fi
  return 0
}

fetch_pdf() {
  local id="$1"
  local slug="$2"
  local leaf="$3"
  local batch="${4:-}"
  local stem="${slug}_${id}"
  local folder="$DATA/$leaf/sources/urls/$stem"
  local pdf="$folder/${stem}.pdf"
  local txt="$folder/${stem}.txt"
  # An id already stored under a DIFFERENT slug is a duplicate PDF (storage §1.7).
  # Two such pairs existed in this archive before 2026-11-19: 2611.22299 and
  # 2610.36114 were each fetched twice under two slugs, and the second copy
  # only surfaced when check_sources.py compared the registry's arXiv ids.
  # The batch line is the moment to refuse, not the gate.
  local other
  other=$(find "$DATA" -type d -name "*_${id}" ! -path "*/$stem" 2>/dev/null | head -1)
  if [ -n "$other" ]; then
    echo "DUP  ${id} already stored as ${other#${DATA}/} — refusing a second copy under '${slug}'"
    return 2
  fi
  mkdir -p "$folder"
  write_url_record "$folder/url.txt" "https://arxiv.org/abs/${id}" "${batch:-scripts/batches/}"
  fetch_published "$id" "$folder"
  if [ -s "$pdf" ] && head -c 5 "$pdf" | grep -q '%PDF-'; then
    echo "SKIP ${stem} (pdf already valid)"
  else
    curl -sL --retry 3 --retry-delay 5 -A "research-archive/1.0 (contact: local)" \
      -o "$pdf" "https://arxiv.org/pdf/${id}"
    if ! head -c 5 "$pdf" | grep -q '%PDF-'; then
      echo "FAIL ${stem} (not a PDF; first bytes: $(head -c 80 "$pdf" | tr -d '\n'))"
      rm -f "$pdf"
      return 1
    fi
    sleep 2
  fi
  if [ ! -s "$txt" ] || [ "$pdf" -nt "$txt" ]; then
    if command -v pdftotext >/dev/null 2>&1; then
      pdftotext -layout "$pdf" "$txt" && echo "TXT  ${stem} ($(wc -l < "$txt") lines)"
    else
      echo "WARN ${stem}: pdftotext missing, no extraction"
    fi
  fi
  local bytes sha
  bytes=$(stat -c '%s' "$pdf")
  sha=$(sha256sum "$pdf" | cut -c1-16)
  if grep -q "${stem}/${stem}.pdf" "$MANIFEST" 2>/dev/null; then
    echo "OK   ${stem} ${bytes}B sha=${sha} (manifest row exists)"
    return 0
  fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$id" "$slug" "${stem}/${stem}.pdf" "$bytes" "$sha" \
    "https://arxiv.org/pdf/${id}" "$(date -Iseconds)" "$leaf" >> "$MANIFEST"
  echo "OK   ${stem} ${bytes}B sha=${sha}"
}

fetch_web() {
  local slug="$1"
  local url="$2"
  local leaf="$3"
  local batch="${4:-}"
  local stem="${DATE}_${slug}"
  local folder="$DATA/$leaf/sources/urls/$stem"
  local out="$folder/${stem}.html"
  local txt="$folder/${stem}.txt"
  mkdir -p "$folder"
  write_url_record "$folder/url.txt" "$url" "${batch:-scripts/batches/}"
  if [ -s "$out" ]; then echo "SKIP web ${stem}"; return 0; fi
  # Browser UA: several vendor sites answer 403 to a bot-style agent string.
  local ua="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0 Safari/537.36"
  curl -sL --retry 2 --retry-delay 5 -A "$ua" -o "$out" "$url"
  if [ ! -s "$out" ]; then echo "FAIL web ${stem} (empty: $url)"; rm -f "$out"; return 1; fi
  # A PDF served behind a .html expectation is stored as a PDF + text companion.
  if head -c 5 "$out" | grep -q '%PDF-'; then
    mv "$out" "$folder/${stem}.pdf"
    out="$folder/${stem}.pdf"
    if command -v pdftotext >/dev/null 2>&1; then pdftotext -layout "$out" "$txt"; fi
  fi
  local size
  size=$(stat -c '%s' "$out")
  if [ "$size" -lt 2000 ]; then echo "FAIL web ${stem} (suspiciously small: ${size}B)"; return 1; fi
  echo "WEB  ${stem} ${size}B url=$url"
  printf 'web\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "${stem}/$(basename "$out")" \
    "$size" "$(sha256sum "$out" | cut -c1-16)" "$url" "$(date -Iseconds)" "$leaf" >> "$MANIFEST"
}

# A repository is a pinned reference package (storage §1.9): URL, commit, licence and a documentation
# snapshot. The code bytes are never copied; a later stage opens the recorded commit.
fetch_repo() {
  local slug="$1" url="$2" leaf="$3" batch="${4:-}"
  local stem="${DATE}_${slug}"
  local folder="$DATA/$leaf/sources/urls/$stem"
  local snap="$folder/snapshot"
  mkdir -p "$folder"
  write_url_record "$folder/url.txt" "$url" "${batch:-scripts/batches/}"
  if [ -s "$folder/index.json" ]; then echo "SKIP repo ${stem}"; return 0; fi
  local tmp; tmp=$(mktemp -d)
  if ! git clone --quiet --depth 1 "$url" "$tmp/repo" 2>/dev/null; then
    rm -rf "$tmp"; echo "FAIL repo ${stem} (clone failed: $url)"; return 1
  fi
  local commit; commit=$(git -C "$tmp/repo" rev-parse HEAD)
  mkdir -p "$snap"
  git -C "$tmp/repo" ls-tree -r --name-only HEAD > "$snap/TREE.txt"
  local n=0 rel truncated=0
  while IFS= read -r rel; do
    case "$rel" in
      README|README.*|readme.*|LICENSE*|SKILL.md|*/SKILL.md|AGENTS.md|*/AGENTS.md|CLAUDE.md|*/CLAUDE.md|docs/*) ;;
      *) continue ;;
    esac
    case "$rel" in
      *.md|*.rst|*.txt|README|README.*|readme.*) ;;
      *) continue ;;
    esac
    if [ "$n" -ge 80 ]; then truncated=1; continue; fi
    [ -f "$tmp/repo/$rel" ] || continue
    [ "$(stat -c '%s' "$tmp/repo/$rel")" -le 204800 ] || continue
    mkdir -p "$snap/$(dirname "$rel")"
    cp "$tmp/repo/$rel" "$snap/$rel"
    n=$((n + 1))
  done < "$snap/TREE.txt"
  local licence="unknown" lic_file=""
  for lic_file in LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.md COPYING.txt; do
    if [ -f "$tmp/repo/$lic_file" ]; then cp "$tmp/repo/$lic_file" "$snap/$lic_file"; break; fi
    lic_file=""
  done
  if [ -n "$lic_file" ]; then
    licence=$(head -n 40 "$tmp/repo/$lic_file" | tr '\n' ' ' | sed -nE \
      's/.*(MIT License|Apache License[^ ]*|GNU (Affero )?General Public License[^,.]*|BSD[^,.]*|Mozilla Public License[^,.]*|The Unlicense).*/\1/p' \
      | head -1)
    [ -n "$licence" ] || licence="see ${lic_file}"
  fi
  FOLDER="$folder" REPO_URL="$url" COMMIT="$commit" LICENCE="$licence" SNAP="$snap" READ_AT="$DATE" \
    TRUNCATED="$truncated" \
    python3 - <<'PY'
import json, os
from pathlib import Path
snap = Path(os.environ["SNAP"])
files = sorted(str(p.relative_to(snap)) for p in snap.rglob("*") if p.is_file())
tree = snap / "TREE.txt"
data = {
    "format": "repository/1",
    "canonical_url": os.environ["REPO_URL"],
    "commit": os.environ["COMMIT"],
    "read_at": os.environ["READ_AT"],
    "licence": os.environ["LICENCE"],
    "files": files,
    "tree": "snapshot/TREE.txt",
    "tree_entries": sum(1 for _ in tree.open(encoding="utf-8", errors="replace")) if tree.exists() else 0,
    "snapshot_truncated": os.environ.get("TRUNCATED") == "1",
}
Path(os.environ["FOLDER"], "index.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
PY
  local size; size=$(du -sb "$folder" | cut -f1)
  printf 'repo\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "${stem}/index.json" "$size" \
    "$(sha256sum "$folder/index.json" | cut -c1-16)" "$url" "$(date -Iseconds)" "$leaf" >> "$MANIFEST"
  rm -rf "$tmp"
  echo "REPO ${stem} commit=${commit:0:12} licence=${licence} files=$(find "$snap" -type f | wc -l)"
}

run_batch() {
  local file="$1"
  echo "--- batch $(basename "$file") ---"
  if grep -q $'\r' "$file" 2>/dev/null; then
    echo "WARN $(basename "$file"): CRLF line endings - stripping CR from every line (save batches with LF)"
  fi
  while read -r first second third fourth; do
    case "$first" in
      ""|"#"*) continue ;;
      yt)
        if [ -z "$fourth" ]; then echo "FAIL yt $second: missing leaf"; continue; fi
        if [ -z "${YT_ARCHIVE:-}" ] || [ ! -f "$YT_ARCHIVE" ]; then
          echo "FAIL yt $second: set YT_ARCHIVE to the path of yt_archive.py (video sources need it)"
          continue
        fi
        python3 "$YT_ARCHIVE" --root "$ROOT" --leaf "$fourth" --url "$third" --slug "$second" --date "$DATE"
        ;;
      web)
        if [ -z "$fourth" ]; then echo "FAIL web $second: missing leaf"; continue; fi
        fetch_web "$second" "$third" "$fourth" "scripts/batches/$(basename "$file")"
        ;;
      repo)
        if [ -z "$fourth" ]; then echo "FAIL repo $second: missing leaf"; continue; fi
        fetch_repo "$second" "$third" "$fourth" "scripts/batches/$(basename "$file")"
        ;;
      *)
        if [ -z "$third" ]; then echo "FAIL $first: missing leaf"; continue; fi
        fetch_pdf "$first" "$second" "$third" "scripts/batches/$(basename "$file")"
        ;;
    esac
  done < <(tr -d '\r' < "$file")
}

if [ "${1:-}" = "--batch" ]; then
  [ -f "${2:-}" ] || { echo "FATAL: batch file not found: ${2:-}"; exit 1; }
  run_batch "$2"
else
  shopt -s nullglob
  for f in "$BATCHES"/*.txt; do run_batch "$f"; done
fi

echo "--- counts ---"
echo "url_folders=$(find "$DATA" -path '*/sources/urls/*/url.txt' | wc -l) downloads=$(find "$DATA" -path '*/sources/urls/*/*.pdf' -o -path '*/sources/urls/*/*.html' | wc -l) extractions=$(find "$DATA" -path '*/sources/urls/*/*.txt' ! -name url.txt | wc -l)"
echo "manifest_rows=$(wc -l < "$MANIFEST")"

# Keep the generated views and the single reconstruction document current.
if command -v python3 >/dev/null 2>&1 && [ -f "$ROOT/scripts/render_indices.py" ]; then
  python3 "$ROOT/scripts/render_indices.py"
fi
if command -v python3 >/dev/null 2>&1 && [ -f "$ROOT/scripts/render_sources.py" ]; then
  python3 "$ROOT/scripts/render_sources.py"
fi
