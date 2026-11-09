#!/usr/bin/env bash
# Self-test of the procedure's untested corners: the video packing path, the `yt` batch branch,
# links.sh idempotency, and the two gate behaviours added on 2026-11-09 (cycle `closed` status,
# removed transcript tree). Writes only under mktemp; the archive is left untouched.
#
#   bash scripts/selftest.sh
set -u
T=$(cd "$(dirname "$0")" && pwd)/tests
a=0
b=0

echo "===== video pipeline / yt branch / links idempotency ====="
bash "$T/test_yt_pipeline.sh"
a=$?
echo "===== gate fixtures (cycle closure + transcript pointer) ====="
python3 "$T/test_gates_fixtures.py"
b=$?

echo "===== aggregate ====="
if [ "$a" -eq 0 ] && [ "$b" -eq 0 ]; then
  echo "ALL TESTS PASS"
  exit 0
fi
echo "SOME TESTS FAILED (yt=$a gates=$b)"
exit 1
