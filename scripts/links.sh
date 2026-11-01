#!/usr/bin/env bash
# Recreate the machine-local symlinks this archive depends on (idempotent).
# They are gitignored on purpose: a symlink committed from Windows becomes a copy,
# which would duplicate ~/Transcriptions and the external skill repositories.
set -u
A=$(cd "$(dirname "$0")/.." && pwd)
S=$A/SKILLS
UP=$A/../skills-autodist-skill/research
TRANS_SRC=/home/jagones/Transcriptions

link() {
  src="$1"
  dst="$2"
  if [ -e "$dst" ] || [ -L "$dst" ]; then
    echo "skip $dst (exists)"
  elif [ -e "$src" ]; then
    mkdir -p "$(dirname "$dst")"
    ln -s "$src" "$dst"
    echo "link $dst -> $src"
  else
    echo "MISSING source for $dst ($src)"
  fi
}

for k in arxiv consulting-analysis perplexity reddit-reading research rss-feeds tavily; do
  link "$UP/$k" "$S/$k"
done
link /home/jagones/Repositories/yt-whisper-skill "$S/yt-whisper-skill"
link "$A/SKILLS/ingest-arxiv-pdfs" "$A/.trae/skills/ingest-arxiv-pdfs"
link "$TRANS_SRC" "$A/Transcriptions"

mkdir -p "$A/_sources/transcripts/Technology"
echo "--- state ---"
ls -l "$A/Transcriptions" "$A/_sources/transcripts/Technology" | sed 's/^/  /'
