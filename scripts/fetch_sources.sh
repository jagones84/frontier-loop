#!/usr/bin/env bash
# Raw-source acquisition for the research archive (idempotent, resumable).
# Writes: data/sources/papers/<slug>_<arxivid>.pdf + .txt, data/sources/web/<date>_<slug>.html,
#         data/sources/papers/MANIFEST.tsv (generated: sha256, bytes, source url, fetched_at)
# Never deletes or overwrites an existing PDF that already passes the %PDF check.
set -u

DATE="2026-11-01"
ROOT=""
for d in /home/jagones/Repositories/Reserach /home/Repositories/Reserach; do
  if [ -d "$d" ]; then ROOT="$d"; break; fi
done
if [ -z "$ROOT" ]; then echo "FATAL: archive root not found"; exit 1; fi

PAPERS="$ROOT/data/sources/papers"
WEB="$ROOT/data/sources/web"
MANIFEST="$PAPERS/MANIFEST.tsv"
mkdir -p "$PAPERS" "$WEB"
[ -f "$MANIFEST" ] || printf 'arxiv_id\tslug\tpdf\tbytes\tsha256\tsource_url\tfetched_at\n' > "$MANIFEST"

echo "ROOT=$ROOT"
echo "pdftotext=$(command -v pdftotext || echo MISSING)"
echo "curl=$(command -v curl || echo MISSING)"

fetch_pdf() {
  local id="$1" slug="$2"
  local pdf="$PAPERS/${slug}_${id}.pdf"
  local txt="$PAPERS/${slug}_${id}.txt"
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
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$id" "$slug" "$(basename "$pdf")" "$bytes" "$sha" \
    "https://arxiv.org/pdf/${id}" "$(date -Iseconds)" >> "$MANIFEST"
  echo "OK   ${slug}_${id} ${bytes}B sha=${sha}"
}

fetch_web() {
  local url="$1"
  local name="$2"
  local out="$WEB/${DATE}_${name}.html"
  if [ -s "$out" ]; then echo "SKIP web ${name}"; return 0; fi
  curl -sL --retry 2 --retry-delay 5 -A "research-archive/1.0 (contact: local)" -o "$out" "$url"
  if [ -s "$out" ]; then
    echo "WEB  ${name} $(stat -c '%s' "$out")B url=$url"
    printf 'web\t%s\t%s\t%s\t%s\t%s\t%s\n' "$name" "$(basename "$out")" \
      "$(stat -c '%s' "$out")" "$(sha256sum "$out" | cut -c1-16)" "$url" "$(date -Iseconds)" >> "$MANIFEST"
  else
    echo "FAIL web ${name} ($url)"
  fi
}

# 27 primary papers for the 2026-11-01 harness-evaluation report.
while read -r id slug; do
  [ -z "$id" ] && continue
  fetch_pdf "$id" "$slug"
done <<'EOF'
2601.11868 terminalbench
2609.08149 swebenchpro_verified
2610.24206 swebenchpro_v2
2602.11964 gaia2
2605.26329 jobbench
2610.30537 ple
2605.27922 harnessbench
2606.12344 clawswebench
2605.12673 benchjack
2608.00794 measurement_validity
2608.12645 jagged_judges
2603.03116 procedure_aware
2609.32459 beyond_model
2610.00917 right_fit
2609.20804 harness_design_empirical
2609.40303 how_much_harness
2610.13494 humanize_mle
2610.31778 compaction_friendly
2610.28577 cache_engineering
2610.30499 improve_own_harness
2610.25858 continual_learners
2610.39884 karma
2610.28679 verifierbench
2609.32495 hearsay
2608.15089 statem
2610.13025 evo2
2610.28380 oo_harness
2610.20959 same_context
2610.39685 acoustics_harness
2610.15964 tesearch
EOF

fetch_web "https://www.tbench.ai/leaderboard/terminal-bench/2.1" "terminal-bench-2.1-leaderboard"
fetch_web "https://taubench.com/" "taubench-family"
fetch_web "https://os-world.github.io/" "osworld"
fetch_web "https://webarena.dev/webarena-infinity" "webarena-infinity"
fetch_web "https://www.anthropic.com/engineering/infrastructure-noise" "anthropic-infrastructure-noise"

# Zero-copy provenance for a transcript used by this report: symlink INTO the canonical archive.
TR="$ROOT/data/sources/transcripts/Technology"
mkdir -p "$TR"
SRC="/home/jagones/Transcriptions/Technology/Harness_Explained_Self-Improving_Agents_Without_Tr_pW2ktrJlsyE.txt"
LNK="$TR/Harness_Explained_Self-Improving_Agents_Without_Tr_pW2ktrJlsyE.txt"
if [ -f "$SRC" ]; then
  if [ -L "$LNK" ] || [ -e "$LNK" ]; then echo "SKIP transcript link"; else ln -s "$SRC" "$LNK"; echo "LINK transcript -> $SRC"; fi
else
  echo "WARN transcript source missing: $SRC"
fi

echo "--- counts ---"
echo "papers_pdf=$(ls -1 "$PAPERS"/*.pdf 2>/dev/null | wc -l) papers_txt=$(ls -1 "$PAPERS"/*.txt 2>/dev/null | wc -l) web=$(ls -1 "$WEB"/*.html 2>/dev/null | wc -l)"
echo "manifest_rows=$(wc -l < "$MANIFEST")"
