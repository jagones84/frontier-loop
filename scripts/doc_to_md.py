#!/usr/bin/env python3
"""Structural copy of one office document: Markdown + index.json (anydoc).

For a source folder `data/<domain>/<leaf>/sources/urls/<stem>/` holding a Word, PowerPoint, Excel,
OpenDocument, RTF, EPUB or CSV document this writes

    <stem>.md     the document as GitHub-Flavored Markdown, `archive-document/1` front matter
    index.json    machine-readable inventory: sha256, bytes, headings, tables, extractor

**PDF is not this script's job.** A paper needs page numbers, figures and table fragments as
page-numbered assets — docling writes them (`pdf_to_md.py`, storage §1.2) and anydoc cannot (its PDF
path reads the text layer only, measured 2026-12-08: 0 pages, 0 figures). anydoc is used *beside*
docling, for the office formats docling's default pipeline drops tables on.

Both outputs are derived payload (gitignored), like `<stem>.txt`: the office bytes and `url.txt` stay
the primary artifacts and everything here can be regenerated.

anydoc: `pip install firecrawl-anydoc` (Python) or `npx -y @firecrawl/anydoc` (CLI fallback).
Local, MIT, no OCR (a scanned page raises a need-OCR error; this archive stores text-bearing files).

Usage:
    python3 scripts/doc_to_md.py <source-folder-or-file>
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

OFFICE_EXTS = (
    ".doc", ".docx", ".docm", ".odt", ".rtf", ".epub",
    ".ppt", ".pps", ".pot", ".pptx", ".pptm", ".ppsx", ".ppsm", ".odp",
    ".xls", ".xlsx", ".xlsm", ".xlsb", ".ods", ".csv",
)


def sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def target(doc: str) -> tuple[str, str]:
    """Return (document path, folder) for a file or a folder holding exactly one office file."""
    path = os.path.abspath(doc)
    if os.path.isdir(path):
        files = sorted(n for n in os.listdir(path) if n.lower().endswith(OFFICE_EXTS))
        if len(files) != 1:
            raise SystemExit(f"FAIL: {path} must hold exactly one office file (found {len(files)})")
        return os.path.join(path, files[0]), path
    if not os.path.isfile(path):
        raise SystemExit(f"FAIL: not a file: {path}")
    return path, os.path.dirname(path) or "." 


def convert(path: str) -> str:
    """Convert one office document to GitHub-Flavored Markdown (library first, CLI fallback)."""
    try:
        import anydoc  # noqa: PLC0415 - optional, resolved at call time
    except ImportError:
        anydoc = None
    if anydoc is not None:
        return anydoc.to_markdown(path)
    if shutil.which("npx"):
        proc = subprocess.run(  # noqa: S603 - fixed argv, no shell
            ["npx", "-y", "@firecrawl/anydoc", path],
            capture_output=True, text=True)
        if proc.returncode == 0:
            return proc.stdout
        raise SystemExit(f"FAIL: anydoc could not convert {path}: {proc.stderr.strip()}")
    raise SystemExit("FAIL: anydoc is missing — `pip install firecrawl-anydoc` or have `npx` on PATH")


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__.strip().splitlines()[-1].strip())
        return 2
    doc, folder = target(sys.argv[1])
    if not doc.lower().endswith(OFFICE_EXTS):
        print(f"FAIL: not an office document (use pdf_to_md.py for a PDF): {doc}")
        return 1
    stem = os.path.splitext(os.path.basename(doc))[0]
    md_path = os.path.join(folder, f"{stem}.md")
    index_path = os.path.join(folder, "index.json")

    body = convert(doc).rstrip() + "\n"
    digest = sha256(doc)
    headings = len(re.findall(r"^#{1,6} ", body, re.M))
    tables = len(re.findall(r"^\|[\s:|-]+\|$", body, re.M))
    front = (
        "---\n"
        "format: archive-document/1\n"
        f"source: {os.path.basename(doc)}\n"
        f"sha256: {digest}\n"
        "extractor: anydoc\n"
        "---\n\n"
        f"# {stem}\n\n"
        f"> **Source:** {os.path.basename(doc)}\n\n"
    )
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(front + body)

    index = {
        "format": "archive-document/1",
        "source": os.path.basename(doc),
        "sha256": digest,
        "bytes": os.path.getsize(doc),
        "markdown": os.path.basename(md_path),
        "headings": headings,
        "tables": tables,
        "chars": len(body),
        "extractor": {"tool": "anydoc", "format": os.path.splitext(doc)[1].lstrip(".")},
    }
    with open(index_path, "w", encoding="utf-8") as fh:
        json.dump(index, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    print(f"md={md_path} bytes={len(body)} headings={headings} tables={tables} index={index_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
