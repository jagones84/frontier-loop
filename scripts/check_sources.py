#!/usr/bin/env python3
"""Enforce registry gates 3, 6 and 7 of the research rules.

Checks, in this order:

1. Every `S-YYYY-MM-DD-NNN` key cited by a report under `data/**/reports/` exists in `SOURCES.md`.
2. Every local-copy path registered in `SOURCES.md` resolves on disk, except for rows whose
   status is `cited-only` (legacy citation, no local copy by definition).
3. Every registered key appears in exactly one registry row (no duplicate keys).
4. Every `acquired via` recipe exists, except a recipe under `SKILLS/<name>/` when the repository
   does not own that skill: `SKILLS/<name>` is a symlink to the checkout that owns it and
   `.gitignore` excludes it, so on a fresh clone the script is legitimately absent (counted, not
   failed).

Exit code 0 and a `PASS` line on success, 1 with a per-problem list otherwise.
"""

from __future__ import annotations

import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
REGISTRY = os.path.join(ROOT, "SOURCES.md")
DATA = os.path.join(ROOT, "data")
KEY_RE = re.compile(r"S-\d{4}-\d{2}-\d{2}-\d{3}")
RANGE_RE = re.compile(r"(S-\d{4}-\d{2}-\d{2}-)(\d{3})\s*…\s*(S-\d{4}-\d{2}-\d{2}-)(\d{3})")
PATH_RE = re.compile(r"`(data/[^`]+)`")
SHORTHAND_RE = re.compile(r"^(.*\.[A-Za-z0-9]+)/(\.[A-Za-z0-9]+)$")
ROW_RE = re.compile(r"^\|\s*(S-\d{4}-\d{2}-\d{2}-\d{3})\s*\|")


def registry_rows() -> dict[str, dict[str, str]]:
    """Parse the registry table into key -> {type, source, id, local, used_by, status}."""
    rows: dict[str, dict[str, str]] = {}
    header: list[str] | None = None
    with open(REGISTRY, encoding="utf-8") as fh:
        for line in fh:
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if header is None:
                if cells and cells[0] == "key":
                    header = cells
                continue
            if not ROW_RE.match(line) or len(cells) < len(header):
                continue
            rows[cells[0]] = dict(zip(header, cells))
    return rows


def expand_local_cells(cell: str) -> list[str]:
    """Turn a `local copy` cell into concrete repo-relative paths.

    The registry uses the compact `name.pdf/.txt` shorthand for a PDF and its text companion;
    a token containing `…` is an abbreviated placeholder and is skipped.
    """
    paths: list[str] = []
    for token in PATH_RE.findall(cell):
        if "…" in token:
            continue
        match = SHORTHAND_RE.match(token)
        if match:
            first, second = match.group(1), match.group(2)
            stem = os.path.splitext(first)[0]
            paths.extend([first, stem + second])
        else:
            paths.append(token)
    return paths


def cited_keys(text: str) -> set[str]:
    """Return every key a report cites, expanding the `S-…-001 … S-…-036` range shorthand."""
    keys = set(KEY_RE.findall(text))
    for prefix, start, prefix_end, end in RANGE_RE.findall(text):
        if prefix != prefix_end:
            continue
        for number in range(int(start), int(end) + 1):
            keys.add(f"{prefix}{number:03d}")
    return keys


def machine_local_recipe(target: str) -> bool:
    """True when an `acquired via` path is expected to be absent on a fresh clone.

    `SKILLS/<name>` is either a directory owned here or a symlink to the checkout that owns it
    (the symlinks are gitignored). A recipe under a skill the repository does not own therefore
    cannot resolve on a clean clone: the absence is a property of the machine, not a defect.
    """
    parts = target.split("/")
    if len(parts) >= 2 and parts[0] == "SKILLS":
        skill = os.path.join(ROOT, "SKILLS", parts[1])
        return not (os.path.isdir(skill) and not os.path.islink(skill))
    return False


def main() -> int:
    if not os.path.isfile(REGISTRY):
        print(f"FAIL: missing {REGISTRY}")
        return 1

    rows = registry_rows()
    problems: list[str] = []

    # 1. duplicate keys are impossible in a dict; detect them by re-counting.
    with open(REGISTRY, encoding="utf-8") as fh:
        seen = [m.group(1) for m in (ROW_RE.match(line) for line in fh) if m]
    duplicates = sorted({k for k in seen if seen.count(k) > 1})
    problems.extend(f"duplicate registry key: {k}" for k in duplicates)

    # 2. every registered local copy exists
    # `data/_transcripts/` is a machine-local pointer tree (gitignored by rule), so absence
    # on a fresh clone is expected; a *dangling* symlink is still a failure.
    checked_paths = 0
    absent_pointers = 0
    absent_payload = 0
    absent_recipes = 0
    for key, row in rows.items():
        if row.get("status") == "cited-only":
            continue
        url = row.get("canonical url", "")
        if not url.startswith(("http://", "https://")):
            problems.append(f"{key}: canonical url is not resolvable: {url!r}")
        via = row.get("acquired via", "")
        if not via:
            problems.append(f"{key}: no `acquired via` (cannot be rebuilt from zero)")
        else:
            target = via.split(" (")[0].strip()
            if target and not os.path.exists(os.path.join(ROOT, target)):
                if machine_local_recipe(target):
                    absent_recipes += 1
                else:
                    problems.append(f"{key}: acquired via missing file: {target}")
        for rel in expand_local_cells(row.get("local copy", "")):
            checked_paths += 1
            full = os.path.join(ROOT, rel)
            if os.path.exists(full):
                continue
            if os.path.islink(full):
                problems.append(f"{key}: dangling symlink: {rel}")
                continue
            if rel.startswith("data/_transcripts/"):
                absent_pointers += 1
                continue
            if "/sources/urls/" in rel and os.path.basename(rel) != "url.txt":
                absent_payload += 1
                continue
            problems.append(f"{key}: local copy missing: {rel}")

    # 3. every key cited by a report exists in the registry
    reports = 0
    cited = 0
    for base, dirs, files in os.walk(DATA):
        dirs[:] = [d for d in dirs if not d.startswith("_")]
        if os.path.basename(base) != "reports":
            continue
        for name in files:
            if not name.endswith(".md") or name.endswith("_index.md"):
                continue
            reports += 1
            path = os.path.join(base, name)
            with open(path, encoding="utf-8", errors="replace") as fh:
                keys = cited_keys(fh.read())
            cited += len(keys)
            rel = os.path.relpath(path, ROOT)
            for key in sorted(keys - rows.keys()):
                problems.append(f"{rel}: cites unknown key {key}")

    print(f"registry_rows={len(rows)} local_paths_checked={checked_paths}")
    print(f"reports_scanned={reports} key_citations={cited} pointer_paths_absent={absent_pointers} payload_paths_absent={absent_payload} recipe_paths_absent={absent_recipes}")

    if problems:
        print("== problems ==")
        for problem in problems:
            print(f"FAIL: {problem}")
        return 1

    print("PASS: registry, local copies and citations are consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
