#!/usr/bin/env python3
"""Prove a fixture was not modified by a rehearsal.

Usage: python3 harness/verify_target.py [target] [manifest]

The manifest is a JSON object `{relative path: sha256}`; the default is `target-before.json` inside
the target. Exit 0 when the tree matches, 1 when a file changed, appeared or disappeared.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
while ROOT != ROOT.parent and not (ROOT / "SKILLS/research/SKILL.md").exists():
    ROOT = ROOT.parent

target = Path(sys.argv[1] if len(sys.argv) > 1
              else ROOT / "skill_tester_harness/fixtures/mini-agent").resolve()
manifest = Path(sys.argv[2] if len(sys.argv) > 2 else target / "target-before.json")
before = json.loads(manifest.read_text(encoding="utf-8"))
after = {}
for path in sorted(target.rglob("*")):
    if not path.is_file() or path.resolve() == manifest.resolve():
        continue
    rel = path.relative_to(target)
    if rel.parts and rel.parts[0] == ".agent" or "__pycache__" in rel.parts or ".pytest_cache" in rel.parts:
        continue
    after[rel.as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()

print("before files:", sorted(before))
print("after  files:", sorted(after))
print("HASH MATCH" if before == after else "HASH MISMATCH")
raise SystemExit(0 if before == after else 1)
