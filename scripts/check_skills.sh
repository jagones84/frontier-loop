#!/usr/bin/env bash
# Validate the SKILLS/ set. Exit 0 = every skill resolves, declares front-matter, and its
# scripts parse. Run before a commit that touches SKILLS/, and in CI once a remote exists.
#
#   bash scripts/check_skills.sh
set -u
A=$(cd "$(dirname "$0")/.." && pwd)
S=$A/SKILLS
fail=0

# A pointer skill is a symlink declared in .gitignore: it is machine-local, so its absence in a
# fresh clone is expected (scripts/links.sh recreates it) and must not fail the check.
is_pointer() {
  grep -qx "/SKILLS/$1" "$A/.gitignore" 2>/dev/null
}

echo "== resolution + front-matter =="
for entry in "$S"/*; do
  name=$(basename "$entry")
  if [ -L "$entry" ] && [ ! -e "$entry" ]; then
    echo "FAIL $name : dangling symlink"
    fail=1
    continue
  fi
  if [ ! -e "$entry" ]; then
    echo "WARN $name : pointer not present (run scripts/links.sh)"
    continue
  fi
  if [ ! -f "$entry/SKILL.md" ]; then
    echo "FAIL $name : no SKILL.md"
    fail=1
    continue
  fi
  fm_name=$(sed -n 's/^name: *//p' "$entry/SKILL.md" | head -1 | tr -d '\r')
  fm_desc=$(sed -n 's/^description: *//p' "$entry/SKILL.md" | head -1 | tr -d '\r')
  if [ -z "$fm_name" ] || [ -z "$fm_desc" ]; then
    echo "FAIL $name : front-matter missing name/description"
    fail=1
    continue
  fi
  if [ "$fm_name" != "$name" ] && [ "$name" != "yt-whisper-skill" ]; then
    echo "WARN $name : front-matter name is '$fm_name'"
  fi
  origin=$( [ -L "$entry" ] && echo "link" || echo "owned" )
  echo "ok   $name ($origin)"
done

echo "== script syntax =="
while IFS= read -r f; do
  python3 -m py_compile "$f" 2>/dev/null || { echo "FAIL py $f"; fail=1; }
done < <(find "$S" -maxdepth 3 -type f -name '*.py' 2>/dev/null)
while IFS= read -r f; do
  bash -n "$f" 2>/dev/null || { echo "FAIL sh $f"; fail=1; }
done < <(find "$S" -maxdepth 3 -type f -name '*.sh' 2>/dev/null)

echo "== rules <-> skills cross-check =="
# Every rule file is scanned, not only project_rules.md: a companion rule that names a skill must
# resolve it too. The archive's rules are one contract split across files.
for rule in "$A"/.trae/rules/*.md; do
  for name in $(grep -oE '`[a-z0-9-]+`' "$rule" | tr -d '`' | sort -u); do
    case "$name" in
      arxiv|tavily|perplexity|rss-feeds|reddit-reading|consulting-analysis|ingest-arxiv-pdfs|yt-whisper-skill|agent-repo-workflow|research|anchored-research)
        if [ -e "$S/$name" ]; then
          echo "ok   $(basename "$rule")->$name"
        elif is_pointer "$name"; then
          echo "WARN $(basename "$rule")->$name : pointer absent here (expected on a fresh clone)"
        else
          echo "FAIL $(basename "$rule") references $name, not in SKILLS/"
          fail=1
        fi
        ;;
    esac
  done
done

echo "== duplicate skill copies inside this repo =="
# The nested scientist-world/ project is a repository of its own: its SKILL.md is the single
# physical copy of that skill, reached from here through the SKILLS/scientist-world symlink, so it
# is not a second copy inside this repo and is excluded. Any other SKILL.md outside SKILLS/ still
# fails — the check still catches a skill duplicated into this archive or an agent directory.
dupes=$(find "$A" -name SKILL.md -not -path '*/.git/*' -not -path "*/SKILLS/*" -not -path '*/.agent/*' -not -path "*/scientist-world/*" 2>/dev/null)
if [ -n "$dupes" ]; then echo "FAIL duplicate SKILL.md:"; echo "$dupes"; fail=1; else echo "ok   none"; fi

echo "== result =="
[ "$fail" -eq 0 ] && echo "PASS: SKILLS/ is consistent" || echo "FAILED: see lines above"
exit "$fail"
