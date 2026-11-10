#!/usr/bin/env python3
"""Keep SOURCES.md self-sufficient: render the byte ledger into it.

`SOURCES.md` is the one document that must let someone rebuild this archive: the curated registry
(what each source means) plus this generated ledger (where every raw byte is, its hash, and the
recipe that recreates it). The ledger is delimited by markers and rewritten in place, so the file
stays hand-editable above and machine-exact below.

Usage:
    python3 scripts/render_sources.py            # rewrite the block
    python3 scripts/render_sources.py --check    # exit 1 if the block is stale (CI)
"""

from __future__ import annotations

import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.paths import archive_root  # noqa: E402

ROOT = archive_root()
REGISTRY = os.path.join(ROOT, "SOURCES.md")
MANIFEST = os.path.join(ROOT, "data", "MANIFEST.tsv")
KB = os.path.join(ROOT, "data", "_kb")

BEGIN = "<!-- BEGIN GENERATED: byte ledger (scripts/render_sources.py) -->"
END = "<!-- END GENERATED: byte ledger -->"

HEADER = (
    "## Byte ledger (generated — do not edit by hand)\n"
    "\n"
    "Every raw byte this archive holds, with the hash that proves it and the recipe that recreates\n"
    "it. Regenerate with `python3 scripts/render_sources.py`; CI fails if this block is stale.\n"
    "\n"
    "| local path(s) | bytes | sha256 (16) | canonical url / source | fetched | recipe |\n"
    "|---|---|---|---|---|---|\n"
)


def short_hash(path: str) -> str:
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


def ledger_rows() -> list[str]:
    rows: list[str] = []

    # 1. papers and web snapshots, from the generated manifest
    if os.path.isfile(MANIFEST):
        with open(MANIFEST, encoding="utf-8") as fh:
            next(fh, None)
            for line in fh:
                cells = line.rstrip("\n").split("\t")
                if len(cells) < 8:
                    continue
                ident, slug, filename, size, sha, url, fetched, leaf = cells[:8]
                base = f"data/{leaf}/sources/urls"
                stem = os.path.dirname(filename) or os.path.splitext(filename)[0]
                extraction = f"`{base}/{stem}/{stem}.txt`"
                if ident == "web":
                    files = f"`{base}/{filename}`"
                    if filename.endswith(".pdf"):
                        files += f" + {extraction}"
                else:
                    files = f"`{base}/{filename}` + {extraction}"
                recipe = "`scripts/batches/` → `fetch_sources.sh`"
                rows.append(f"| {files} | {size} | `{sha}` | {url} | {fetched[:10]} | {recipe} |")

    # 2. mirrored knowledge bases: only the index files, the payload is gitignored
    if os.path.isdir(KB):
        for base, _dirs, files in os.walk(KB):
            for name in sorted(files):
                if not name.startswith("_INDEX"):
                    continue
                full = os.path.join(base, name)
                rel = os.path.relpath(full, ROOT)
                rows.append(
                    f"| `{rel}` | {os.path.getsize(full)} | `{short_hash(full)}` | "
                    f"mirror `{os.path.basename(base)}` | — | manual |"
                )

    return rows


def build_block() -> str:
    rows = ledger_rows()
    return f"{BEGIN}\n{HEADER}" + "\n".join(rows) + f"\n\n_{len(rows)} entries_\n{END}"


def main() -> int:
    check = "--check" in sys.argv
    if not os.path.isfile(REGISTRY):
        if os.path.isfile(MANIFEST):
            print("FAIL: SOURCES.md is missing but data/MANIFEST.tsv exists — registry and payload disagree")
            return 1
        print("PASS: byte ledger skipped (no SOURCES.md — the registry is local content)")
        return 0
    if not os.path.isfile(MANIFEST):
        # The payload is machine-local: without a manifest there is nothing to measure, and a
        # clone must not fail because it has not fetched yet.
        print("PASS: byte ledger skipped (no data/MANIFEST.tsv — the payload is machine-local)")
        return 0
    with open(REGISTRY, encoding="utf-8") as fh:
        text = fh.read()
    block = build_block()

    if BEGIN in text and END in text:
        start = text.index(BEGIN)
        end = text.index(END) + len(END)
        current = text[start:end]
    else:
        current = ""
        start = end = len(text)

    if check:
        if current == block:
            print(f"PASS: byte ledger current ({len(ledger_rows())} entries)")
            return 0
        print("FAIL: byte ledger is stale — run python3 scripts/render_sources.py")
        return 1

    if current:
        text = text[:start] + block + text[end:]
    else:
        text = text.rstrip("\n") + "\n\n" + block + "\n"
    with open(REGISTRY, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"rendered entries={len(ledger_rows())} into {os.path.relpath(REGISTRY, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
