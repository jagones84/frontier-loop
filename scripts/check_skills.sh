#!/usr/bin/env bash
# Validate the SKILLS/ set. Exit 0 = every skill resolves, declares front-matter, and its
# scripts parse. Run before a commit that touches SKILLS/, and in CI (.github/workflows/checks.yml).
#
#   bash scripts/check_skills.sh
set -u
A=$(cd "$(dirname "$0")/.." && pwd)
S=$A/SKILLS
fail=0

# A pointer skill is a symlink declared in .gitignore: it is machine-local, so its absence in a
# fresh clone is expected (scripts/links.sh recreates it) and must not fail the check. The
# `external/` container holds the runtime procedures the anchored loop uses; it is ignored as a
# whole, so its children count as pointers too.
is_pointer() {
  grep -qx "/SKILLS/$1" "$A/.gitignore" 2>/dev/null \
    || grep -qx "/SKILLS/external/$1" "$A/.gitignore" 2>/dev/null \
    || grep -qx "/SKILLS/external" "$A/.gitignore" 2>/dev/null
}

check_one() {
  entry="$1"
  label="$2"
  skill_name="$3"
  if [ -L "$entry" ] && [ ! -e "$entry" ]; then
    echo "FAIL $label : dangling symlink"
    fail=1
    return
  fi
  if [ ! -e "$entry" ]; then
    echo "WARN $label : pointer not present (run scripts/links.sh)"
    return
  fi
  if [ ! -f "$entry/SKILL.md" ]; then
    echo "FAIL $label : no SKILL.md"
    fail=1
    return
  fi
  fm_name=$(sed -n 's/^name: *//p' "$entry/SKILL.md" | head -1 | tr -d '\r')
  fm_desc=$(sed -n 's/^description: *//p' "$entry/SKILL.md" | head -1 | tr -d '\r')
  if [ -z "$fm_name" ] || [ -z "$fm_desc" ]; then
    echo "FAIL $label : front-matter missing name/description"
    fail=1
    return
  fi
  if [ "$fm_name" != "$skill_name" ] && [ "$skill_name" != "yt-whisper-skill" ]; then
    echo "WARN $label : front-matter name is '$fm_name'"
  fi
  origin=$( [ -L "$entry" ] && echo "link" || echo "owned" )
  echo "ok   $label ($origin)"
}

echo "== resolution + front-matter =="
for entry in "$S"/*; do
  name=$(basename "$entry")
  if [ "$name" = "external" ] && [ -d "$entry" ]; then
    for ext in "$entry"/*; do
      [ -e "$ext" ] || [ -L "$ext" ] || continue
      base=$(basename "$ext")
      check_one "$ext" "external/$base" "$base"
    done
    continue
  fi
  check_one "$entry" "$name" "$name"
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
  [ -e "$rule" ] || continue
  for name in $(grep -oE '`[a-z0-9-]+`' "$rule" | tr -d '`' | sort -u); do
    case "$name" in
      arxiv|tavily|perplexity|rss-feeds|reddit-reading|consulting-analysis|yt-whisper-skill|agent-repo-workflow|research|scientist-world|brainstorming|writing-plans|systematic-debugging|verification-before-completion|source-driven-development)
        if [ -e "$S/$name" ] || [ -e "$S/external/$name" ]; then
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
# is not a second copy inside this repo and is excluded. `.trae/skills/` is the machine-local
# pointer container `links.sh` fills for the IDE, also excluded. Any other SKILL.md outside SKILLS/
# still fails — the check still catches a skill duplicated into this archive or an agent directory.
dupes=$(find "$A" -name SKILL.md -not -path '*/.git/*' -not -path "*/SKILLS/*" -not -path '*/.agent/*' -not -path "*/scientist-world/*" -not -path "*/.trae/skills/*" 2>/dev/null)
if [ -n "$dupes" ]; then echo "FAIL duplicate SKILL.md:"; echo "$dupes"; fail=1; else echo "ok   none"; fi

echo "== result =="
[ "$fail" -eq 0 ] && echo "PASS: SKILLS/ is consistent" || echo "FAILED: see lines above"
exit "$fail"
