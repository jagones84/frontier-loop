#!/usr/bin/env python3
"""Backfill the docling structural copy for every stored PDF (rules §4.2 and §4.3).

A source folder counts as *adequately* processed only when all of this holds (rules §4.2):

- `<stem>.md` exists and is non-empty;
- `index.json` parses, names the same PDF, and its `sha256` matches the bytes on disk;
- `extractor.page_range` is `all` (a `--pages` run is a partial copy, not a stored one);
- every figure and table path listed in `index.json` exists on disk;
- the markdown is in the archive format (`format: archive-markdown/1`, produced by
  `scripts/md_format.py`), which is what makes figures, tables and equations visible in a preview.

Anything else — no index at all, an old `<stem>.assets/` layout, a stale hash after a re-download,
a page-limited run, a missing fragment — is re-run with `scripts/pdf_to_md.py` (whole document).

Usage:
    python3 scripts/backfill_docling.py --status     # inventory only, changes nothing
    python3 scripts/backfill_docling.py              # fix every inadequate folder
    python3 scripts/backfill_docling.py --limit 5    # first five inadequate folders
    python3 scripts/backfill_docling.py --only <stem>
    python3 scripts/backfill_docling.py --redo       # re-run even adequate folders
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.paths import archive_root  # noqa: E402

ROOT = archive_root()
DATA = os.path.join(ROOT, "data")
TOOL = os.path.join(ROOT, "scripts", "pdf_to_md.py")


def sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def source_folders():
    """Yield (folder, pdf) for every physical source folder holding exactly one PDF."""
    seen = set()
    for base, dirs, _files in os.walk(DATA):
        if os.path.basename(base) != "urls":
            continue
        for name in sorted(dirs):
            folder = os.path.join(base, name)
            if os.path.islink(folder):
                continue
            real = os.path.realpath(folder)
            if real in seen or not os.path.isdir(real):
                continue
            pdfs = sorted(n for n in os.listdir(real) if n.endswith(".pdf"))
            if len(pdfs) != 1:
                continue
            seen.add(real)
            yield real, os.path.join(real, pdfs[0])


def problem(folder: str, pdf: str) -> str:
    """Return '' when the structural copy is adequate, else the reason it is not."""
    stem = os.path.splitext(os.path.basename(pdf))[0]
    md = os.path.join(folder, f"{stem}.md")
    index_path = os.path.join(folder, "index.json")
    if not os.path.exists(index_path):
        return "no index.json"
    if not os.path.isfile(md) or os.path.getsize(md) == 0:
        return "no markdown"
    try:
        with open(index_path, encoding="utf-8") as fh:
            index = json.load(fh)
    except (OSError, ValueError) as exc:
        return f"unreadable index.json ({exc})"
    if index.get("source") != os.path.basename(pdf):
        return "index.json names another PDF"
    if index.get("sha256") != sha256(pdf):
        return "index.json sha256 != PDF"
    page_range = (index.get("extractor") or {}).get("page_range", "all")
    if page_range != "all":
        return f"partial page range ({page_range})"
    for entry in index.get("figures", []) + index.get("tables", []):
        if not os.path.exists(os.path.join(folder, entry.get("path", ""))):
            return f"missing fragment {entry.get('path')}"
    with open(md, encoding="utf-8") as fh:
        head = fh.read(800)
    if "format: archive-markdown/1" not in head:
        return "not archive-markdown/1"
    return ""


def inventory():
    rows = []
    for folder, pdf in source_folders():
        rows.append((folder, pdf, problem(folder, pdf)))
    return rows


def report(rows):
    bad = [(f, p, why) for f, p, why in rows if why]
    reasons: dict[str, int] = {}
    for _f, _p, why in bad:
        key = why.split(" (")[0]
        reasons[key] = reasons.get(key, 0) + 1
    print(f"pdf_folders={len(rows)} adequate={len(rows) - len(bad)} inadequate={len(bad)}")
    for key, count in sorted(reasons.items(), key=lambda item: -item[1]):
        print(f"  {count:4d}  {key}")
    return bad


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--status", action="store_true", help="inventory only")
    parser.add_argument("--limit", type=int, default=0, help="stop after N fixes")
    parser.add_argument("--only", default="", help="only this folder stem")
    parser.add_argument("--redo", action="store_true", help="re-run adequate folders too")
    args = parser.parse_args()

    rows = inventory()
    if args.only:
        rows = [row for row in rows if os.path.basename(row[0]) == args.only]
    bad = report(rows)
    if args.status:
        for folder, _pdf, why in bad:
            print(f"TODO {os.path.relpath(folder, ROOT)}  ({why})")
        return 0
    if args.redo:
        bad = [(folder, pdf, why) for folder, pdf, why in rows]
    if args.limit:
        bad = bad[: args.limit]

    failures = 0
    for position, (folder, pdf, why) in enumerate(bad, 1):
        stem = os.path.splitext(os.path.basename(pdf))[0]
        print(f"[{position}/{len(bad)}] {stem} ({why})", flush=True)
        if why == "not archive-markdown/1":
            from md_format import normalize as normalize_markdown

            try:
                normalize_markdown(folder)
                print(f"FMT  {stem}: normalized", flush=True)
            except SystemExit as exc:
                failures += 1
                print(f"FAIL {stem}: {exc}")
            continue
        result = subprocess.run(
            [sys.executable, TOOL, folder],
            capture_output=True,
            text=True,
            cwd=ROOT,
        )
        tail = (result.stdout or "").strip().splitlines()[-1:] or [""]
        if result.returncode != 0:
            failures += 1
            print(f"FAIL {stem}: {result.stderr.strip().splitlines()[-1:] or ['no stderr']}")
            continue
        print(f"OK   {stem}: {tail[0]}", flush=True)
    print(f"done fixed={len(bad) - failures} failed={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
