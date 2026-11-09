#!/usr/bin/env python3
"""Discover arXiv papers and refuse to re-surface anything already stored under `data/`.

The archive rule is "check every subfolder of `data/` before retrieving a source again". This
script makes that mechanical:

1. Build the *present set*: every arXiv id found in a filename under `data/`, in
   `data/MANIFEST.tsv`, in the mirrored `data/_kb/*/_INDEX.*` files, and in `SOURCES.md`.
2. Query the public arXiv API for each requested query, restricted to a date window.
3. Print one TSV line per paper with `NEW` or `PRESENT`, so the operator only fetches `NEW`.

Usage:
    python3 scripts/discover_arxiv.py --from 2026-08-01 --to 2026-11-01 \
        --query 'abs:"agent harness"' --query 'ti:harness' [--limit 100] [--new-only]
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.paths import archive_root  # noqa: E402

ROOT = archive_root()
DATA = os.path.join(ROOT, "data")
# No `\b` after the last digit: arXiv ids are quoted as `2610.40627v1`, and `7v` has no boundary.
ID_RE = re.compile(r"(?<!\d)(\d{4}\.\d{4,5})(?!\d)")
API = "https://export.arxiv.org/api/query"
NS = {"a": "http://www.w3.org/2005/Atom"}


def present_ids() -> set[str]:
    """Every arXiv id already stored anywhere under the repository."""
    found: set[str] = set()
    for base, _dirs, files in os.walk(DATA):
        for name in files:
            if name.endswith((".pdf", ".txt", ".html", ".md", ".json", ".tsv")):
                found.update(ID_RE.findall(name))
    for rel in ("SOURCES.md", "data/MANIFEST.tsv"):
        path = os.path.join(ROOT, rel)
        if os.path.isfile(path):
            with open(path, encoding="utf-8", errors="replace") as fh:
                found.update(ID_RE.findall(fh.read()))
    for base, _dirs, files in os.walk(os.path.join(DATA, "_kb")):
        for name in files:
            if name.startswith("_INDEX"):
                with open(os.path.join(base, name), encoding="utf-8", errors="replace") as fh:
                    found.update(ID_RE.findall(fh.read()))
    return found


def query(q: str, start: int, limit: int) -> list[dict[str, str]]:
    params = {
        "search_query": q,
        "start": str(start),
        "max_results": str(limit),
        "sortBy": "submittedDate",
        "sortOrder": "descending",
    }
    url = f"{API}?{urllib.parse.urlencode(params)}"
    with urllib.request.urlopen(url, timeout=60) as response:
        payload = response.read()
    root = ET.fromstring(payload)
    out: list[dict[str, str]] = []
    for entry in root.findall("a:entry", NS):
        raw_id = entry.findtext("a:id", default="", namespaces=NS)
        match = ID_RE.search(raw_id)
        if not match:
            continue
        out.append({
            "id": match.group(1),
            "published": entry.findtext("a:published", default="", namespaces=NS)[:10],
            "title": " ".join((entry.findtext("a:title", default="", namespaces=NS) or "").split()),
        })
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--from", dest="date_from", required=True)
    parser.add_argument("--to", dest="date_to", required=True)
    parser.add_argument("--query", action="append", required=True)
    parser.add_argument("--limit", type=int, default=100)
    parser.add_argument("--new-only", action="store_true")
    args = parser.parse_args()

    known = present_ids()
    print(f"# already stored ids: {len(known)}")
    print("state\tid\tpublished\ttitle")
    seen: set[str] = set()
    new_count = 0
    for q in args.query:
        # arXiv rejects a parenthesised clause in `search_query`: no wrapping, plain AND.
        full = f'{q} AND submittedDate:[{args.date_from.replace("-", "")}0000 TO {args.date_to.replace("-", "")}2359]'
        try:
            hits = query(full, 0, args.limit)
        except Exception as exc:  # network or parse failure: report, do not invent
            print(f"# ERROR query={q!r}: {exc}", file=sys.stderr)
            continue
        if not hits:
            print(f"# WARNING query={q!r} returned 0 entries", file=sys.stderr)
        for hit in hits:
            if hit["id"] in seen:
                continue
            seen.add(hit["id"])
            state = "PRESENT" if hit["id"] in known else "NEW"
            if state == "NEW":
                new_count += 1
            if args.new_only and state != "NEW":
                continue
            print(f"{state}\t{hit['id']}\t{hit['published']}\t{hit['title']}")
        time.sleep(3)  # arXiv asks for >= 3 s between requests

    print(f"# candidates={len(seen)} new={new_count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
