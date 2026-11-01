#!/usr/bin/env python3
"""Link the YouTube transcript archive into the research tree — symlinks only, never copies.

Two views are produced:

1. `data/sources/transcripts/<Category>/<file>` — a 1:1 mirror of `~/Transcriptions`,
   useful to see everything the archive holds.
2. `data/reports/<leaf>/transcripts/<file>` — the same transcript, merged into the research
   leaf that owns its topic (mapping in `config/transcripts_map.json`). `_inbox` collects
   transcripts whose topic is not classified yet.

The canonical file is never moved, renamed or edited: every entry here is a symlink to
`/home/jagones/Transcriptions/...`.

Usage:
    python3 scripts/link_transcripts.py            # dry run: show what would be linked
    python3 scripts/link_transcripts.py --apply    # create/refresh the symlinks
"""

from __future__ import annotations

import argparse
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SOURCE = "/home/jagones/Transcriptions"
MIRROR = os.path.join(ROOT, "data", "sources", "transcripts")
REPORTS = os.path.join(ROOT, "data", "reports")
MAP_FILE = os.path.join(ROOT, "config", "transcripts_map.json")
SKIP_DIRS = {".agent", "Scripts", "trash"}
SKIP_SUFFIXES = (".md", ".sh", ".bak")


def load_map() -> dict:
    with open(MAP_FILE, encoding="utf-8") as fh:
        return json.load(fh)


def collect() -> list[tuple[str, str]]:
    """(category-relative key, absolute path) for every transcript file."""
    found: list[tuple[str, str]] = []
    if not os.path.isdir(SOURCE):
        sys.exit(f"FATAL: transcript archive not found at {SOURCE}")
    for name in sorted(os.listdir(SOURCE)):
        path = os.path.join(SOURCE, name)
        if os.path.isfile(path) and name.endswith(".txt"):
            found.append((f"_root/{name}", path))
            continue
        if not os.path.isdir(path) or name in SKIP_DIRS or name.startswith("."):
            continue
        for dirpath, dirnames, filenames in os.walk(path):
            dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and not d.startswith("."))
            for filename in sorted(filenames):
                if not filename.endswith(".txt") or filename.endswith(SKIP_SUFFIXES):
                    continue
                full = os.path.join(dirpath, filename)
                key = os.path.relpath(full, SOURCE)
                found.append((key, full))
    return found


def leaf_for(key: str, mapping: dict) -> str:
    if key in mapping.get("files", {}):
        return mapping["files"][key]
    category = os.path.dirname(key) or "_root"
    return mapping["categories"].get(category, "_inbox")


def ensure_link(target: str, link: str) -> str:
    os.makedirs(os.path.dirname(link), exist_ok=True)
    if os.path.islink(link):
        if os.readlink(link) == target:
            return "unchanged"
        os.remove(link)
        os.symlink(target, link)
        return "refreshed"
    if os.path.exists(link):
        return "SKIPPED (a real file is in the way)"
    os.symlink(target, link)
    return "linked"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()

    mapping = load_map()
    entries = collect()
    stats: dict[str, int] = {}
    leaves: dict[str, int] = {}

    for key, source in entries:
        category = os.path.dirname(key) or "_root"
        mirror_link = os.path.join(MIRROR, category, os.path.basename(key))
        leaf = leaf_for(key, mapping)
        merged_link = os.path.join(REPORTS, leaf, "transcripts", os.path.basename(key))
        leaves[leaf] = leaves.get(leaf, 0) + 1
        if not args.apply:
            print(f"{key:70} -> {leaf}")
            continue
        for link in (mirror_link, merged_link):
            result = ensure_link(source, link)
            stats[result] = stats.get(result, 0) + 1

    print(f"transcripts={len(entries)} leaves={len(leaves)}")
    for leaf, count in sorted(leaves.items()):
        print(f"  {leaf:52} {count:>3}")
    if args.apply:
        print("actions: " + ", ".join(f"{k}={v}" for k, v in sorted(stats.items())))


if __name__ == "__main__":
    main()
