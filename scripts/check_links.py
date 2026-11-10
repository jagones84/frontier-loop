#!/usr/bin/env python3
"""Validate internal links and symlinks in the archive.

Checks:
  1. every relative Markdown link `[..](path)` that points inside the repo resolves;
  2. every `href`/`src` in curated HTML outside the payload resolves;
  3. every symlink under data/ and SKILLS/ resolves to an existing target;
  4. no tracked file references the old `_sources/` layout.

Usage: python3 scripts/check_links.py
Exit 0 = clean, 1 = at least one broken reference.
"""

from __future__ import annotations

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.paths import archive_root, repo_root  # noqa: E402

ROOT = repo_root()
ARCHIVE = archive_root()
SKIP_DIRS = {".git", ".agent", "node_modules", ".venv", "__pycache__", "site-packages"}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
HTML_LINK = re.compile(r"""(?:href|src)=["']([^"']+)["']""")
LOCAL_ONLY = {"data"}  # machine-local tree: absent by design in a clone

failures: list[str] = []


def walk_markdown() -> list[str]:
    """Curated markdown only: the payload under sources/urls/ is third-party content."""
    found = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        # A nested checkout (scientist-world/, a symlinked skill that is its own repository) has its
        # own links, written against its own root: this archive does not own them and cannot check them.
        dirnames[:] = [
            d
            for d in dirnames
            if d not in SKIP_DIRS
            and d not in {"urls", "_kb"}
            and not os.path.exists(os.path.join(dirpath, d, ".git"))
        ]
        for name in filenames:
            if name.endswith(".md"):
                found.append(os.path.join(dirpath, name))
    return found


def check_markdown() -> None:
    checked = 0
    payload_absent = 0
    local_only_absent = 0
    for path in walk_markdown():
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
        except OSError as exc:
            failures.append(f"unreadable: {os.path.relpath(path, ROOT)} ({exc.strerror})")
            continue
        for target in LINK.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "computer://", "file://", "#")):
                continue
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(path), clean))
            checked += 1
            if not os.path.exists(resolved):
                absolute = os.path.abspath(resolved)
                if "/sources/urls/" in absolute and os.path.basename(absolute) != "url.txt":
                    payload_absent += 1
                    continue
                relative = os.path.relpath(absolute, ARCHIVE)
                if relative.split(os.sep)[0] in LOCAL_ONLY:
                    local_only_absent += 1
                    continue
                failures.append(f"markdown: {os.path.relpath(path, ROOT)} -> {target}")
    print(
        f"markdown_links_checked={checked} payload_links_absent={payload_absent} "
        f"local_only_absent={local_only_absent}"
    )


def check_html() -> None:
    """Curated HTML outside the payload: the generated proposal pages and their index."""
    checked = broken = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [
            d for d in dirnames
            if d not in SKIP_DIRS and d not in {"urls", "_kb", "data"}
            and not os.path.exists(os.path.join(dirpath, d, ".git"))
        ]
        for name in filenames:
            if not name.endswith(".html"):
                continue
            path = os.path.join(dirpath, name)
            with open(path, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
            for target in HTML_LINK.findall(text):
                if target.startswith(("http://", "https://", "mailto:", "data:", "javascript:", "#")):
                    continue
                clean = target.split("#", 1)[0]
                if not clean:
                    continue
                checked += 1
                if not os.path.exists(os.path.normpath(os.path.join(dirpath, clean))):
                    broken += 1
                    failures.append(f"html: {os.path.relpath(path, ROOT)} -> {target}")
    print(f"html_links_checked={checked} broken={broken}")


def check_symlinks() -> None:
    checked = 0
    for base in ("data", "SKILLS", ".trae/skills"):
        start = os.path.join(ROOT, base)
        if not os.path.isdir(start) and not os.path.islink(start):
            continue
        for dirpath, dirnames, filenames in os.walk(start):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            for name in list(dirnames) + filenames:
                path = os.path.join(dirpath, name)
                if os.path.islink(path):
                    checked += 1
                    if not os.path.exists(path):
                        failures.append(f"symlink: {os.path.relpath(path, ROOT)} -> {os.readlink(path)}")
    print(f"symlinks_checked={checked}")


def check_legacy_paths() -> None:
    for path in walk_markdown():
        with open(path, encoding="utf-8", errors="replace") as fh:
            for lineno, line in enumerate(fh, 1):
                if "_sources/" in line:
                    failures.append(f"legacy path: {os.path.relpath(path, ROOT)}:{lineno} uses _sources/")
    for name in ("scripts/check_skills.sh", "scripts/fetch_sources.sh", ".agent/ci/checks.yml"):
        path = os.path.join(ROOT, name)
        if os.path.isfile(path):
            with open(path, encoding="utf-8", errors="replace") as fh:
                if "_sources/" in fh.read():
                    failures.append(f"legacy path: {name} uses _sources/")


def main() -> None:
    check_markdown()
    check_html()
    check_symlinks()
    check_legacy_paths()
    if failures:
        print("\nFAILED:")
        for item in failures:
            print("  " + item)
        sys.exit(1)
    print("PASS: links and symlinks are consistent")


if __name__ == "__main__":
    main()
