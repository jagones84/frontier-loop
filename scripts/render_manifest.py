#!/usr/bin/env python3
"""Render `data/MANIFEST.tsv` from the source folders — a generated file, never a curated one.

Every column is derivable from the folder itself (storage §1.4):

    arxiv_id    the id suffix of the folder name, or `web` for a page snapshot
    slug        the folder name without `<id>` / without the `YYYY-MM-DD_` web prefix
    pdf         `<stem>/<downloaded file>` — the one .pdf or .html the folder holds
    bytes       its size
    sha256      the first 16 hex characters of its sha256 (same cut `fetch_sources.sh` writes)
    source_url  `https://arxiv.org/pdf/<id>` for a paper, `canonical_url` from url.txt for a page
    fetched_at  the previous MANIFEST value for the same folder, else url.txt, else the file mtime
    leaf        the owning leaf, from the path

Rows are sorted by `(leaf, stem)`, so the file is deterministic and a diff shows exactly which
sources were added or removed. It is produced by `fetch_sources.sh` after acquisition and by
`render_indices.py` after it rewrites `url.txt`; CI runs `--check`. No agent and no human edits it.

A clone without the gitignored payload has no source folder to read, so the check is skipped there
instead of emptying the file — the bytes come back with `fetch_sources.sh`.

Usage:
    python3 scripts/render_manifest.py            # rewrite data/MANIFEST.tsv
    python3 scripts/render_manifest.py --check    # exit 1 when it is stale (CI)
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.paths import archive_root  # noqa: E402

ROOT = archive_root()
DATA = os.path.join(ROOT, "data")
MANIFEST = os.path.join(DATA, "MANIFEST.tsv")
HEADER = "arxiv_id\tslug\tpdf\tbytes\tsha256\tsource_url\tfetched_at\tleaf"
ARXIV_ID = re.compile(r"(\d{4}\.\d{4,5})$")
WEB_PREFIX = re.compile(r"^\d{4}-\d{2}-\d{2}_")


def sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def parse_record(folder: str) -> dict[str, str]:
    record: dict[str, str] = {}
    path = os.path.join(folder, "url.txt")
    if not os.path.exists(path):
        return record
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if ":" in line:
                key, value = line.split(":", 1)
                record[key.strip()] = value.strip()
    return record


def previous_rows() -> dict[tuple[str, str], str]:
    """(leaf, stem) -> fetched_at from the file as it stands, so the timestamp survives a render."""
    seen: dict[tuple[str, str], str] = {}
    if not os.path.exists(MANIFEST):
        return seen
    with open(MANIFEST, encoding="utf-8") as fh:
        next(fh, None)
        for line in fh:
            cells = line.rstrip("\n").split("\t")
            if len(cells) < 8:
                continue
            stem = cells[2].split("/", 1)[0]
            seen[(cells[7], stem)] = cells[6]
    return seen


def folders():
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
            seen.add(real)
            yield real


def render() -> tuple[str, list[str], list[str]]:
    """Return (text, problems, warnings)."""
    known = previous_rows()
    rows: list[list[str]] = []
    problems: list[str] = []
    warnings: list[str] = []
    found: set[tuple[str, str]] = set()

    for folder in folders():
        leaf = os.path.relpath(folder, DATA).split("/sources/urls/", 1)[0]
        stem = os.path.basename(folder)
        downloads = sorted(
            name for name in os.listdir(folder) if name.endswith((".pdf", ".html"))
        )
        # A video source has no PDF or HTML: its payload is the transcript text. A document whose
        # structural copy exists is still a paper/document, never a video.
        is_document = False
        md_copy = os.path.join(folder, f"{stem}.md")
        if os.path.isfile(md_copy):
            with open(md_copy, encoding="utf-8", errors="replace") as fh:
                is_document = "format: archive-markdown/1" in fh.read(1024)
        is_repo = False
        repo_index = os.path.join(folder, "index.json")
        if not downloads and os.path.isfile(repo_index):
            with open(repo_index, encoding="utf-8", errors="replace") as fh:
                is_repo = '"format": "repository/1"' in fh.read()
            if is_repo:
                downloads = ["index.json"]
        is_video = False
        if not downloads and os.path.isfile(os.path.join(folder, f"{stem}.txt")):
            downloads = [f"{stem}.txt"]
            is_video = not is_document
        if len(downloads) != 1:
            problems.append(f"{leaf}/{stem}: {len(downloads)} downloads (expected 1)")
            continue
        download = os.path.join(folder, downloads[0])
        record = parse_record(folder)
        arxiv = None if (is_video or is_repo) else ARXIV_ID.search(stem)
        if arxiv:
            arxiv_id = arxiv.group(1)
            slug = stem[: arxiv.start()].rstrip("_")
            source_url = f"https://arxiv.org/pdf/{arxiv_id}"
        else:
            arxiv_id = "repo" if is_repo else ("video" if is_video else "web")
            slug = stem if is_video else WEB_PREFIX.sub("", stem)
            source_url = record.get("canonical_url", "")
            if not source_url:
                problems.append(f"{leaf}/{stem}: web snapshot without a canonical_url in url.txt")
                continue
        fetched_at = (
            known.get((leaf, stem))
            or record.get("fetched_at", "")
            or datetime.datetime.fromtimestamp(os.path.getmtime(download))
            .astimezone()
            .isoformat(timespec="seconds")
        )
        found.add((leaf, stem))
        rows.append(
            [
                arxiv_id,
                slug,
                f"{stem}/{downloads[0]}",
                str(os.path.getsize(download)),
                sha256(download)[:16],
                source_url,
                fetched_at,
                leaf,
            ]
        )

    for leaf, stem in sorted(set(known) - found):
        warnings.append(f"stale manifest row (no folder): {leaf}/{stem}")

    rows.sort(key=lambda row: (row[7], row[2].split("/", 1)[0]))
    text = "\n".join([HEADER, *("\t".join(row) for row in rows)]) + "\n"
    return text, problems, warnings


def read_current() -> str:
    if not os.path.exists(MANIFEST):
        return ""
    with open(MANIFEST, encoding="utf-8") as fh:
        return fh.read()


def write_manifest() -> int:
    """Render and write the file; 0 when the payload is absent. Called by render_indices.py."""
    if sum(1 for _ in folders()) == 0:
        print("SKIP: no source folders (gitignored payload absent); MANIFEST left as is")
        return 0
    text, problems, warnings = render()
    for warning in warnings:
        print(f"WARN {warning}")
    if problems:
        for problem in problems:
            print(f"FAIL {problem}")
        return 1
    rows = len(text.splitlines()) - 1
    if read_current() == text:
        print(f"PASS: MANIFEST.tsv already current ({rows} rows)")
        return 0
    with open(MANIFEST, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"rendered: MANIFEST.tsv ({rows} rows)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.check:
        return write_manifest()

    if sum(1 for _ in folders()) == 0:
        print("PASS: manifest check skipped (no source payload on this clone)")
        return 0
    text, problems, warnings = render()
    for warning in warnings:
        print(f"WARN {warning}")
    if problems:
        for problem in problems:
            print(f"FAIL {problem}")
        return 1
    rows = len(text.splitlines()) - 1
    if read_current() == text:
        print(f"PASS: MANIFEST.tsv is current ({rows} rows)")
        return 0
    print(f"FAIL: MANIFEST.tsv is stale ({rows} rows would be written)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
