#!/usr/bin/env bash
# Build a rehearsal workspace outside the repository: the skill, its scripts and one stored source.
# Usage: prepare_workspace.sh <workspace> <leaf> <stem>
set -euo pipefail
W=${1:?usage: prepare_workspace.sh <workspace> <leaf> <stem>}
LEAF=${2:?usage: prepare_workspace.sh <workspace> <leaf> <stem>}
STEM=${3:?usage: prepare_workspace.sh <workspace> <leaf> <stem>}

HERE=$(cd "$(dirname "$0")" && pwd)
R=$(cd "$HERE/../.." && pwd)
SRC="$R/data/$LEAF/sources/urls/$STEM"

rm -rf "$W"
mkdir -p "$W/SKILLS" "$W/data/$LEAF/sources/urls"
cp -a "$R/SKILLS/research" "$W/SKILLS/research"
cp -a "$R/scripts" "$W/scripts"
cp -a "$R/template" "$W/template"
cp -a "$SRC" "$W/data/$LEAF/sources/urls/$STEM"
cp "$R/template/SOURCES.md" "$W/SOURCES.md"

python3 - "$W" "$R" "$STEM" <<'PY'
import sys
from pathlib import Path
w, r, stem = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
row = next(line for line in (r / "SOURCES.md").read_text(encoding="utf-8").splitlines()
           if line.startswith("| S-") and stem in line)
page = w / "SOURCES.md"
text = page.read_text(encoding="utf-8")
marker = "| --- | --- | --- | --- | --- | --- | --- | --- |\n"
page.write_text(text.replace(marker, marker + row + "\n", 1), encoding="utf-8")
PY

cd "$W"
python3 scripts/render_manifest.py
python3 scripts/render_sources.py
python3 scripts/render_indices.py
python3 scripts/render_manifest.py

# T8 needs a repository and a remote; both are local and disposable.
cat > "$W/.gitignore" <<'EOF'
.agent/
__pycache__/
EOF
mkdir -p "$W/.agent"
printf '# HANDOFF — rehearsal workspace\n\nNo prior session. Start from the skill.\n' > "$W/.agent/HANDOFF.md"
git init -q
git config user.name "Rehearsal"
git config user.email "rehearsal@example.invalid"
REMOTE="${W}.remote.git"
rm -rf "$REMOTE"
git init -q --bare "$REMOTE"
git remote add origin "$REMOTE"
git add -A
git commit -qm "baseline: skill, scripts, one stored source"
git push -q origin HEAD:main
echo "workspace: $W"
echo "remote: $REMOTE"
