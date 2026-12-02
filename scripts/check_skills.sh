#!/usr/bin/env bash
# Validate the SKILLS/ set. Exit 0 = every skill resolves, declares front-matter, and its
# scripts parse. Run before a commit that touches SKILLS/; the published CI
# (`.github/workflows/gates.yml`) calls it, and a developer may also keep `.agent/ci/checks.yml`.
#
#   bash scripts/check_skills.sh
set -u
A=$(cd "$(dirname "$0")/.." && pwd)
S=$A/SKILLS
fail=0

# A pointer skill is a symlink declared in .gitignore: it is machine-local, so its absence in a
# fresh clone is expected (the machine's own setup recreates it) and must not fail the check. The
# pointer has to be named, either directly or as a child of `external/`: a blanket
# `/SKILLS/external` entry does NOT make every backticked word in a rule look like a skill.
is_pointer() {
  grep -qx "/SKILLS/$1" "$A/.gitignore" 2>/dev/null \
    || grep -qx "/SKILLS/external/$1" "$A/.gitignore" 2>/dev/null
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
    echo "WARN $label : pointer not present (machine-local symlink, recreated by your own setup)"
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

echo "== proposal value/no-proposal regression tests =="
python3 "$A/scripts/test_check_proposal.py" || fail=1

echo "== rules <-> skills cross-check =="
# Every rule file is scanned, not only project_rules.md: a companion rule that names a skill must
# resolve it too. The archive's rules are one contract split across files.
for rule in "$A"/.trae/rules/*.md; do
  [ -e "$rule" ] || continue
  for name in $(grep -oE '`[a-z0-9-]+`' "$rule" | tr -d '`' | sort -u); do
    if [ -e "$S/$name" ] || [ -e "$S/external/$name" ]; then
      echo "ok   $(basename "$rule")->$name"
    elif is_pointer "$name"; then
      echo "WARN $(basename "$rule")->$name : pointer absent here (expected on a fresh clone)"
    fi
  done
done

echo "== duplicate skill copies inside this repo =="
# The nested scientist-world/ project is a repository of its own: its SKILL.md is the single
# physical copy of that skill, reached from here through the SKILLS/scientist-world symlink, so it
# is not a second copy inside this repo and is excluded. In a rehearsal workspace, `target/` is the
# separate <T> root, not part of <R>'s published skills, so its skills are excluded too. `.trae/skills/`
# is the machine-local pointer container the link setup fills for the IDE, also excluded. Any other
# SKILL.md outside SKILLS/ still fails.
# A nested repository keeps its own SKILL.md: a candidate whose ancestor (below this root) carries
# a `.git` belongs to that repository, not to this one, so it is skipped by name, not by project.
# `data/` is the archive payload: a stored repository legitimately contains SKILL.md files, so a
# snapshot is never a second copy of an installed skill.
dupes=$(find "$A" -name SKILL.md -print 2>/dev/null | while IFS= read -r candidate; do
  case "$candidate" in
    "$A"/SKILLS/*|"$A"/.agent/*|"$A"/.trae/skills/*|"$A"/target/*|"$A"/data/*) continue ;;
  esac
  probe=$(dirname "$candidate")
  nested=0
  while [ "$probe" != "$A" ] && [ "$probe" != "/" ]; do
    if [ -e "$probe/.git" ]; then nested=1; break; fi
    probe=$(dirname "$probe")
  done
  [ "$nested" -eq 0 ] && printf '%s\n' "$candidate"
done)
if [ -n "$dupes" ]; then echo "FAIL duplicate SKILL.md:"; echo "$dupes"; fail=1; else echo "ok   none"; fi

echo "== proposal pages =="
# The self-proposal history is local and gitignored; when it is absent, `--check` says so and passes.
# When it is present, the Markdown is canonical and the HTML must be its render (skill §I.10).
if ! python3 "$A/scripts/render_proposal.py" --check; then fail=1; fi

echo "== pointers resolve through the catalogue =="
# Every external skill is a pointer into the machine's one canonical catalogue, the
# `skills-autodist-skill` store (project_rules §1); `.agent/dev/links.sh` is the only creator. A
# pointer that names an owner checkout directly bypasses the catalogue and is the drift this catches.
# A clone has no pointers (they are gitignored): the loop finds none and the check passes.
for entry in "$S"/*; do
  [ -L "$entry" ] || continue
  t=$(readlink "$entry")
  case "$t" in
    *skills-autodist-skill/*) ;;
    *) echo "FAIL $(basename "$entry") -> $t (not via the catalogue)"; fail=1 ;;
  esac
done
if [ -d "$S/external" ]; then
  for ext in "$S/external"/*; do
    [ -L "$ext" ] || continue
    t=$(readlink "$ext")
    case "$t" in
      *skills-autodist-skill/*) ;;
      *) echo "FAIL external/$(basename "$ext") -> $t (not via the catalogue)"; fail=1 ;;
    esac
  done
fi
[ "$fail" -eq 0 ] && echo "ok   every pointer names the catalogue"

echo "== result =="
[ "$fail" -eq 0 ] && echo "PASS: SKILLS/ is consistent" || echo "FAILED: see lines above"
exit "$fail"
