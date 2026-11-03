#!/usr/bin/env bash
# Raw-source acquisition for the research archive (idempotent, resumable).
#
# Layout: every source lives with the argument that cites it.
#   data/<domain>/<leaf>/sources/downloads/<name>.pdf|.html
#   data/<domain>/<leaf>/sources/extractions/<name>.txt
#   data/MANIFEST.tsv   (generated: sha256, bytes, url, fetched_at, owning leaf)
#
# Batch files live in scripts/batches/*.txt, one acquisition per line:
#   <arxiv-id> <slug> <leaf>            -> https://arxiv.org/pdf/<arxiv-id>
#   web <slug> <url> <leaf>             -> snapshot of an official page
# `leaf` is the taxonomy path, e.g. AI/Harness/Memory_Context.
# Lines starting with '#' are ignored.
#
# Usage: fetch_sources.sh [--batch scripts/batches/<file>.txt]
#        no argument -> every batch file, in name order (idempotent: valid files are skipped)
set -u

# Snapshot date prefix for web files. Defaults to the fetch day; override it
# (`DATE=2026-11-01 bash scripts/fetch_sources.sh --batch ...`) to recreate a
# historical path exactly.
DATE="${DATE:-$(date +%F)}"
ROOT=""
for d in /home/jagones/Repositories/Reserach /home/Repositories/Reserach; do
  if [ -d "$d" ]; then ROOT="$d"; break; fi
done
if [ -z "$ROOT" ]; then echo "FATAL: archive root not found"; exit 1; fi

DATA="$ROOT/data"
BATCHES="$ROOT/scripts/batches"
MANIFEST="$DATA/MANIFEST.tsv"
mkdir -p "$DATA" "$BATCHES"
[ -f "$MANIFEST" ] || printf 'arxiv_id\tslug\tpdf\tbytes\tsha256\tsource_url\tfetched_at\tleaf\n' > "$MANIFEST"

echo "ROOT=$ROOT"
echo "pdftotext=$(command -v pdftotext || echo MISSING)"
echo "curl=$(command -v curl || echo MISSING)"

fetch_pdf() {
  local id="$1"
  local slug="$2"
  local leaf="$3"
  local downloads="$DATA/$leaf/sources/downloads"
  local extractions="$DATA/$leaf/sources/extractions"
  local pdf="$downloads/${slug}_${id}.pdf"
  local txt="$extractions/${slug}_${id}.txt"
  mkdir -p "$downloads" "$extractions"
  if [ -s "$pdf" ] && head -c 5 "$pdf" | grep -q '%PDF-'; then
    echo "SKIP ${slug}_${id} (pdf already valid)"
  else
    curl -sL --retry 3 --retry-delay 5 -A "research-archive/1.0 (contact: local)" \
      -o "$pdf" "https://arxiv.org/pdf/${id}"
    if ! head -c 5 "$pdf" | grep -q '%PDF-'; then
      echo "FAIL ${slug}_${id} (not a PDF; first bytes: $(head -c 80 "$pdf" | tr -d '\n'))"
      rm -f "$pdf"
      return 1
    fi
    sleep 2
  fi
  if [ ! -s "$txt" ] || [ "$pdf" -nt "$txt" ]; then
    if command -v pdftotext >/dev/null 2>&1; then
      pdftotext -layout "$pdf" "$txt" && echo "TXT  ${slug}_${id} ($(wc -l < "$txt") lines)"
    else
      echo "WARN ${slug}_${id}: pdftotext missing, no .txt companion"
    fi
  fi
  local bytes sha
  bytes=$(stat -c '%s' "$pdf")
  sha=$(sha256sum "$pdf" | cut -c1-16)
  if grep -q "$(basename "$pdf")" "$MANIFEST" 2>/dev/null; then
    echo "OK   ${slug}_${id} ${bytes}B sha=${sha} (manifest row exists)"
    return 0
  fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$id" "$slug" "$(basename "$pdf")" "$bytes" "$sha" \
    "https://arxiv.org/pdf/${id}" "$(date -Iseconds)" "$leaf" >> "$MANIFEST"
  echo "OK   ${slug}_${id} ${bytes}B sha=${sha}"
}

fetch_web() {
  local slug="$1"
  local url="$2"
  local leaf="$3"
  local downloads="$DATA/$leaf/sources/downloads"
  local extractions="$DATA/$leaf/sources/extractions"
  local out="$downloads/${DATE}_${slug}.html"
  local txt="$extractions/${DATE}_${slug}.txt"
  mkdir -p "$downloads" "$extractions"
  if [ -s "$out" ]; then echo "SKIP web ${slug}"; return 0; fi
  # Browser UA: several vendor sites answer 403 to a bot-style agent string.
  local ua="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0 Safari/537.36"
  curl -sL --retry 2 --retry-delay 5 -A "$ua" -o "$out" "$url"
  if [ ! -s "$out" ]; then echo "FAIL web ${slug} (empty: $url)"; rm -f "$out"; return 1; fi
  # A PDF served behind a .html expectation is stored as a PDF + text companion.
  if head -c 5 "$out" | grep -q '%PDF-'; then
    mv "$out" "${out%.html}.pdf"
    out="${out%.html}.pdf"
    if command -v pdftotext >/dev/null 2>&1; then pdftotext -layout "$out" "$txt"; fi
  fi
  local size
  size=$(stat -c '%s' "$out")
  if [ "$size" -lt 2000 ]; then echo "FAIL web ${slug} (suspiciously small: ${size}B)"; return 1; fi
  echo "WEB  ${slug} ${size}B url=$url"
  printf 'web\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$(basename "$out")" \
    "$size" "$(sha256sum "$out" | cut -c1-16)" "$url" "$(date -Iseconds)" "$leaf" >> "$MANIFEST"
}

run_batch() {
  local file="$1"
  echo "--- batch $(basename "$file") ---"
  while read -r first second third fourth; do
    case "$first" in
      ""|"#"*) continue ;;
      web)
        if [ -z "$fourth" ]; then echo "FAIL web $second: missing leaf"; continue; fi
        fetch_web "$second" "$third" "$fourth"
        ;;
      *)
        if [ -z "$third" ]; then echo "FAIL $first: missing leaf"; continue; fi
        fetch_pdf "$first" "$second" "$third"
        ;;
    esac
  done < "$file"
}

if [ "${1:-}" = "--batch" ]; then
  [ -f "${2:-}" ] || { echo "FATAL: batch file not found: ${2:-}"; exit 1; }
  run_batch "$2"
else
  shopt -s nullglob
  for f in "$BATCHES"/*.txt; do run_batch "$f"; done
fi

echo "--- counts ---"
echo "downloads=$(find "$DATA" -path '*/sources/downloads/*' -type f | wc -l) extractions=$(find "$DATA" -path '*/sources/extractions/*' -type f | wc -l)"
echo "manifest_rows=$(wc -l < "$MANIFEST")"

# Keep the single reconstruction document current (SOURCES.md byte ledger).
if command -v python3 >/dev/null 2>&1 && [ -f "$ROOT/scripts/render_sources.py" ]; then
  python3 "$ROOT/scripts/render_sources.py"
fi
