#!/usr/bin/env python3
"""Render `data/CYCLES.tsv` from the anchored reports' front matter.

The archive-side half of the cycle ledger: one row per report that carries `anchor:` — date,
report, anchor, target, proposal and status. It records what the archive handed to a target, not
what the target later measured; the target owns the closure note. Rendered by `render_indices.py`
after the report views, checked in CI, never edited by hand.

Usage:
    python3 scripts/render_cycles.py            # rewrite data/CYCLES.tsv
    python3 scripts/render_cycles.py --check    # exit 1 when it is stale (CI)
"""

from __future__ import annotations

import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(DATA, "CYCLES.tsv")
HEADER = "date\treport\tanchor\ttarget\tproposal\tstatus"
FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def field(front: str, name: str) -> str:
    match = re.search(rf"^{re.escape(name)}:\s*(.*)$", front, re.M)
    if not match:
        return ""
    return match.group(1).strip().strip('"').strip("'")


def rows() -> list[list[str]]:
    found: list[list[str]] = []
    for base, dirs, files in os.walk(DATA):
        dirs[:] = [d for d in dirs if not d.startswith("_")]
        if os.path.basename(base) != "reports":
            continue
        for name in sorted(files):
            if not name.endswith(".md") or name.endswith("_index.md"):
                continue
            path = os.path.join(base, name)
            with open(path, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
            match = FRONT.match(text)
            if not match:
                continue
            front = match.group(1)
            anchor = field(front, "anchor")
            if not anchor or anchor.lower() == "none":
                continue
            date = field(front, "date") or "1970-01-01"
            target = field(front, "target") or "—"
            proposal = field(front, "proposal") or "none"
            status = "proposed" if proposal.lower() != "none" else "report-only"
            found.append([date, os.path.relpath(path, ROOT), anchor, target, proposal, status])
    found.sort(key=lambda row: (row[0], row[1]))
    return found


def build() -> str:
    return "\n".join([HEADER, *("\t".join(row) for row in rows())]) + "\n"


def current() -> str:
    if not os.path.exists(OUT):
        return ""
    with open(OUT, encoding="utf-8") as fh:
        return fh.read()


def write_cycles() -> int:
    text = build()
    count = len(rows())
    if current() == text:
        print(f"PASS: CYCLES.tsv already current ({count} rows)")
        return 0
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"rendered: CYCLES.tsv ({count} rows)")
    return 0


def main() -> int:
    if "--check" in sys.argv:
        count = len(rows())
        if current() == build():
            print(f"PASS: CYCLES.tsv is current ({count} rows)")
            return 0
        print(f"FAIL: CYCLES.tsv is stale ({count} rows would be written)")
        return 1
    return write_cycles()


if __name__ == "__main__":
    sys.exit(main())
