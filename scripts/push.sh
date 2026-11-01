#!/usr/bin/env bash
# Push the archive to GitHub without ever writing the token into .git/config or the shell history.
# The token is read at runtime from ~/.hermes/.env and handed to git through a one-shot
# GIT_ASKPASS file (chmod 700, deleted immediately after).
#
#   bash scripts/push.sh            # push the current branch to origin
#   bash scripts/push.sh --tags     # also push tags
set -u
A=$(cd "$(dirname "$0")/.." && pwd)
ENVF=${GITHUB_ENV_FILE:-/home/jagones/.hermes/.env}

if ! git -C "$A" remote get-url origin >/dev/null 2>&1; then
  echo "FATAL: no origin remote"; exit 1
fi

TOKEN=$(python3 - "$ENVF" <<'PY'
import sys
try:
    lines = open(sys.argv[1], encoding="utf-8")
except OSError:
    sys.exit(0)
for line in lines:
    line = line.strip().removeprefix("export ")
    if line.startswith("GITHUB_TOKEN="):
        print(line.split("=", 1)[1].strip().strip('"').strip("'"))
        break
PY
)
if [ -z "$TOKEN" ]; then echo "FATAL: GITHUB_TOKEN not found in $ENVF"; exit 1; fi

ASKPASS=$(mktemp -t askpass.XXXXXX)
chmod 700 "$ASKPASS"
printf '#!/bin/sh\ncase "$1" in\n  *[Uu]sername*) echo x-access-token ;;\n  *[Pp]assword*) echo %s ;;\nesac\n' "$TOKEN" > "$ASKPASS"

branch=$(git -C "$A" branch --show-current)
GIT_ASKPASS="$ASKPASS" GIT_TERMINAL_PROMPT=0 git -C "$A" push -u origin "$branch" "$@"
rc=$?
rm -f "$ASKPASS"
echo "push_exit=$rc branch=$branch"
exit "$rc"
