#!/usr/bin/env bash
# Recreate the machine-local symlinks this archive depends on (idempotent).
# Transcripts are sources of a leaf (yt-archive packs them); there is no second tree to link.
# They are gitignored on purpose: a symlink committed from Windows becomes a copy,
# which would duplicate the external skill repositories.
set -u
A=$(cd "$(dirname "$0")/.." && pwd)
S=$A/SKILLS
. "$A/scripts/lib/config.sh"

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
    echo "skip $dst (not on this machine: $src) — point the 'skill' line in config/archive.conf at your own checkout"
  fi
}

# A `skill` path is relative to the repository root unless it starts with a slash.
resolve() {
  case $1 in
    /*) printf '%s\n' "$1" ;;
    *) printf '%s/%s\n' "$A" "$1" ;;
  esac
}

# What to link is declared in config/archive.conf (`skill <name> <path>`), so a different
# checkout links a different set without editing this script.
skill_links | while read -r name path; do
  [ -n "$name" ] && [ -n "$path" ] || continue
  link "$(resolve "$path")" "$S/$name"
done

# An IDE that only looks under .trae/skills/ needs one entry per skill. The container is
# created only when the checkout already has one, so a plain clone stays plain.
if [ -d "$A/.trae" ]; then
  mkdir -p "$A/.trae/skills"
  for entry in "$S"/*; do
    name=$(basename "$entry")
    [ "$name" = "external" ] && continue
    [ -e "$entry" ] || continue
    link "$entry" "$A/.trae/skills/$name"
  done
fi

echo "--- state ---"
ls -l "$A/SKILLS" | sed 's/^/  /'
