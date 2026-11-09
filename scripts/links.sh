#!/usr/bin/env bash
# Recreate the machine-local symlinks this archive depends on (idempotent).
# Transcript pointers are NOT created here: scripts/link_transcripts.py maintains the quarantine.
# They are gitignored on purpose: a symlink committed from Windows becomes a copy,
# which would duplicate the external skill repositories.
set -u
A=$(cd "$(dirname "$0")/.." && pwd)
S=$A/SKILLS
UP=$A/../skills-autodist-skill/research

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

for k in arxiv consulting-analysis perplexity reddit-reading rss-feeds tavily; do
  link "$UP/$k" "$S/$k"
done
link /home/jagones/Repositories/yt-whisper-skill "$S/yt-whisper-skill"
link "$A/scientist-world/skills/scientist-world" "$S/scientist-world"
link "$A/SKILLS/ingest-arxiv-pdfs" "$A/.trae/skills/ingest-arxiv-pdfs"

# Runtime procedures used by the anchored loop. They are procedures, not archive sources; the
# symlinks are machine-local and the .gitignore excludes the whole container.
EXT="$A/../superpowers/skills"
for k in brainstorming writing-plans systematic-debugging verification-before-completion; do
  link "$EXT/$k" "$S/external/$k"
done
link "$A/../agent-skills/skills/source-driven-development" "$S/external/source-driven-development"

echo "--- state ---"
ls -l "$A/SKILLS" | sed 's/^/  /'
