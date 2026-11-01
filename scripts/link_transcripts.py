#!/usr/bin/env python3
"""Link the YouTube transcript archive into the research tree — symlinks only, never copies.

**One** location, inside the sources store:

    data/sources/transcripts/<leaf>/<file>.txt   -> /home/jagones/Transcriptions/<Category>/<file>.txt

Nothing is created under `data/reports/`: a report cites the transcript by that path. Transcripts
whose topic is not classified land in `data/sources/transcripts/_inbox/`.

The canonical archive `~/Transcriptions` keeps its own category folders and is never touched.

Usage:
    python3 scripts/link_transcripts.py            # dry run
    python3 scripts/link_transcripts.py --apply    # create/refresh links, remove stale layouts
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SOURCE = "/home/jagones/Transcriptions"
TREE = os.path.join(ROOT, "data", "sources", "transcripts")
REPORTS = os.path.join(ROOT, "data", "reports")
MAP_FILE = os.path.join(ROOT, "config", "transcripts_map.json")
SKIP_DIRS = {".agent", "Scripts", "trash"}
INBOX = "_inbox"


def load_map() -> dict:
    with open(MAP_FILE, encoding="utf-8") as fh:
        return json.load(fh)


def collect() -> list[tuple[str, str]]:
    """(archive-relative key, absolute path) for every transcript file."""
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
                if not filename.endswith(".txt"):
                    continue
                full = os.path.join(dirpath, filename)
                found.append((os.path.relpath(full, SOURCE), full))
    return found


def leaf_for(key: str, mapping: dict) -> str:
    if key in mapping.get("files", {}):
        return mapping["files"][key]
    category = os.path.dirname(key) or "_root"
    return mapping["categories"].get(category, INBOX)


def link_file(target: str, link: str) -> str:
    os.makedirs(os.path.dirname(link), exist_ok=True)
    if os.path.islink(link):
        if os.readlink(link) == target:
            return "unchanged"
        os.remove(link)
        os.symlink(target, link)
        return "refreshed"
    if os.path.exists(link):
        return "SKIPPED (real file in the way)"
    os.symlink(target, link)
    return "linked"


def link_dir(target: str, link: str) -> str:
    """Deprecated: kept only to clean up the previous layout (a dir symlink inside data/reports)."""
    if os.path.islink(link):
        os.remove(link)
        return "removed"
    if os.path.isdir(link):
        for child in os.listdir(link):
            child_path = os.path.join(link, child)
            if os.path.islink(child_path):
                os.remove(child_path)
        try:
            os.rmdir(link)
            return "removed"
        except OSError:
            return "SKIPPED (directory not empty)"
    return "absent"


def cleanup_reports_links(reports_root: str) -> int:
    """Remove every `transcripts` entry that the old layout created under data/reports."""
    removed = 0
    for dirpath, dirnames, filenames in os.walk(reports_root, topdown=False):
        for name in list(dirnames):
            if name != "transcripts":
                continue
            path = os.path.join(dirpath, name)
            if link_dir(os.path.join(TREE, "unused"), path) == "removed":
                print(f"removed {os.path.relpath(path, ROOT)}")
                removed += 1
    # `_inbox` under reports existed only to host that link
    inbox = os.path.join(reports_root, INBOX)
    if os.path.isdir(inbox) and not os.listdir(inbox):
        os.rmdir(inbox)
        print("removed data/reports/_inbox (empty)")
    return removed


def prune(tree_root: str, expected: set[str]) -> int:
    """Remove symlinks (and then empty dirs) that are not part of the new layout."""
    removed = 0
    for dirpath, dirnames, filenames in os.walk(tree_root, topdown=False):
        for name in filenames:
            path = os.path.join(dirpath, name)
            if os.path.islink(path) and os.path.abspath(path) not in expected:
                os.remove(path)
                removed += 1
        for name in list(dirnames):
            path = os.path.join(dirpath, name)
            if os.path.islink(path):
                continue
            try:
                os.rmdir(path)
            except OSError:
                pass
    try:
        os.rmdir(tree_root)
    except OSError:
        pass
    return removed


def digest(path: str) -> str:
    import hashlib

    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def unique_link(link: str, source: str, used: dict[str, str]) -> tuple[str, str | None]:
    """Avoid a basename collision inside a leaf.

    Returns (final path, note). Two transcripts with the same basename and the same bytes are
    the same video copied twice in the archive: one link is enough.
    """
    if link not in used:
        used[link] = source
        return link, None
    other = used[link]
    if os.path.getsize(other) == os.path.getsize(source) and digest(other) == digest(source):
        return link, "duplicate-content"
    base, ext = os.path.splitext(link)
    category = os.path.basename(os.path.dirname(source)).lower().replace("-", "_")
    candidate = f"{base}__{category}{ext}"
    used[candidate] = source
    return candidate, "renamed-on-collision"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()

    mapping = load_map()
    entries = collect()
    leaves: dict[str, int] = {}
    expected: set[str] = set()
    stats: dict[str, int] = {}
    used: dict[str, str] = {}

    for key, source in entries:
        leaf = leaf_for(key, mapping)
        leaves[leaf] = leaves.get(leaf, 0) + 1
        file_link = os.path.join(TREE, leaf, os.path.basename(key))
        file_link, note = unique_link(file_link, source, used)
        if note:
            print(f"{note:24} {key}")
        expected.add(os.path.abspath(file_link))
        if not args.apply:
            print(f"{key:78} -> {leaf}")
            continue
        result = link_file(source, file_link)
        stats[result] = stats.get(result, 0) + 1

    if not args.apply:
        print(f"\ntranscripts={len(entries)} leaves={len(leaves)}")
        for leaf, count in sorted(leaves.items()):
            print(f"  {leaf:52} {count:>3}")
        return

    removed = prune(TREE, expected)
    cleaned = cleanup_reports_links(REPORTS)

    # Versioned pointer index: SOURCES.md and any other machine rebuild from this file, because the
    # symlinks themselves are gitignored.
    index_rows = []
    for key, source in entries:
        leaf = leaf_for(key, mapping)
        index_rows.append(f"{leaf}\t{os.path.basename(key)}\t{source}")
    index_path = os.path.join(TREE, "_INDEX.tsv")
    with open(index_path, "w", encoding="utf-8") as fh:
        fh.write("# leaf\tfile\ttarget  (generated by scripts/link_transcripts.py)\n")
        fh.write("\n".join(sorted(index_rows)) + "\n")

    print(f"transcripts={len(entries)} leaves={len(leaves)} orphan_links_removed={removed} "
          f"reports_links_removed={cleaned}")
    for leaf, count in sorted(leaves.items()):
        print(f"  {leaf:52} {count:>3}")
    print("files: " + ", ".join(f"{k}={v}" for k, v in sorted(stats.items())))

    # keep the single reconstruction document current (SOURCES.md byte ledger)
    render = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_sources.py")
    if os.path.isfile(render):
        subprocess.run([sys.executable, render], check=False)


if __name__ == "__main__":
    main()
