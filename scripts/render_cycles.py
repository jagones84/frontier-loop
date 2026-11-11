#!/usr/bin/env python3
"""Render `data/CYCLES.tsv` from the anchored reports' front matter.

The archive-side half of the cycle ledger: one row per report that carries `anchor:` — date,
report, anchor, target, proposal, status and closure. It records what the archive handed to a target
and where that target closed it; the measurements stay in the target's own acceptance record.
Rendered by `render_indices.py` after the report views, checked in CI, never edited by hand.

`status` is derived, never typed: `closed` when the report names a `closure:` note, `proposed` when
it names a proposal, `report-only` when the cycle stopped at the report (a landscape).

Malformed handoffs are reported as warnings, not hidden: a `proposal:` without an `anchor:` would
otherwise be invisible, and an anchored report without a `target:` would reach the ledger as `—`
with no named receiver.

Usage:
    python3 scripts/render_cycles.py            # rewrite data/CYCLES.tsv
    python3 scripts/render_cycles.py --check    # exit 1 when it is stale (CI)
"""

from __future__ import annotations

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.paths import archive_root  # noqa: E402

ROOT = archive_root()
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(DATA, "CYCLES.tsv")
HEADER = "date\treport\tanchor\ttarget\tproposal\tstatus\tclosure"
FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def field(front: str, name: str) -> str:
    match = re.search(rf"^{re.escape(name)}:\s*(.*)$", front, re.M)
    if not match:
        return ""
    return match.group(1).strip().strip('"').strip("'")


def scan() -> tuple[list[list[str]], list[str]]:
    """Return the valid rows and the handoff defects found while reading the reports."""
    found: list[list[str]] = []
    problems: list[str] = []
    for base, dirs, files in os.walk(DATA):
        dirs[:] = [d for d in dirs if not d.startswith("_")]
        if os.path.basename(base) != "reports":
            continue
        for name in sorted(files):
            if not name.endswith(".md") or name.endswith(("_index.md", "_scope.md")):
                continue
            path = os.path.join(base, name)
            rel = os.path.relpath(path, ROOT)
            with open(path, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
            match = FRONT.match(text)
            if not match:
                continue
            front = match.group(1)
            proposal = field(front, "proposal") or "none"
            anchor = field(front, "anchor")
            if not anchor or anchor.lower() == "none":
                if proposal.lower() != "none":
                    problems.append(f"{rel}: proposal without anchor")
                continue
            target_value = field(front, "target")
            target = target_value or "—"
            if not target_value:
                problems.append(f"{rel}: anchor without target")
            date = field(front, "date") or "1970-01-01"
            closure = field(front, "closure") or "none"
            if closure.lower() != "none":
                status = "closed"
            else:
                status = "proposed" if proposal.lower() != "none" else "report-only"
            found.append([date, rel, anchor, target, proposal, status, closure])
    found.sort(key=lambda row: (row[0], row[1]))
    return found, problems


def rows() -> list[list[str]]:
    return scan()[0]


def build(found: list[list[str]] | None = None) -> str:
    data = rows() if found is None else found
    return "\n".join([HEADER, *("\t".join(row) for row in data)]) + "\n"


def current() -> str:
    if not os.path.exists(OUT):
        return ""
    with open(OUT, encoding="utf-8") as fh:
        return fh.read()


def write_cycles() -> int:
    found, problems = scan()
    for problem in problems:
        print(f"WARN {problem}")
    text = build(found)
    count = len(found)
    if current() == text:
        print(f"PASS: CYCLES.tsv already current ({count} rows)")
        return 0
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"rendered: CYCLES.tsv ({count} rows)")
    return 0


def main() -> int:
    if not os.path.isdir(os.path.dirname(OUT)):
        # `data/` is machine-local: a clone has no cycle ledger to compare until it renders one.
        print("PASS: CYCLES.tsv skipped (no data/ on this clone)")
        return 0
    if "--check" in sys.argv:
        found, problems = scan()
        for problem in problems:
            print(f"WARN {problem}")
        count = len(found)
        if not os.path.exists(OUT) and not found:
            # A fresh archive has `data/` but no anchored report yet: nothing to compare.
            print("PASS: CYCLES.tsv skipped (no anchored report yet)")
            return 0
        if current() == build(found):
            print(f"PASS: CYCLES.tsv is current ({count} rows)")
            return 0
        print(f"FAIL: CYCLES.tsv is stale ({count} rows would be written)")
        return 1
    return write_cycles()


if __name__ == "__main__":
    sys.exit(main())
