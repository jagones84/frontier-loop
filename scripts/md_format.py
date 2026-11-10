#!/usr/bin/env python3
"""Normalise a docling structural copy into the archive Markdown format (archive-markdown/1).

Docling's own export is good for machines and bad for a preview: the paper title is an `##`
section, equations are invisible `<!-- formula-not-decoded -->` comments, figure links carry the
alt text `figure`, and neither figures nor tables say which page they are on. This script rewrites
`<stem>.md` in place, deterministically and idempotently, into the format the rules describe:

- YAML front matter: `title, source, arxiv, canonical_url, published, published_source, pages,
  sha256, figures, tables, formulas, extractor, docling_version, format`;
- `#` document title, then a visible `> **Source:** …` line;
- every figure `![Figure N — p. NNN](images/pNNN_KK.png)` with its caption as
  `*Figure N (p. NNN): …*`;
- every table caption `**Table N (p. NNN):** …` above the GFM table;
- every equation a visible `> _Equation not decoded …_` line, never an HTML comment;
- blank-line runs collapsed to one.

Usage:
    python3 scripts/md_format.py <source folder>
    python3 scripts/md_format.py --all
    python3 scripts/md_format.py --all --check     # exit 1 if a copy is not in the format
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.paths import archive_root  # noqa: E402

ROOT = archive_root()
DATA = os.path.join(ROOT, "data")
FORMAT = "archive-markdown/1"
FORMULA_PLACEHOLDER = (
    "> _Equation not decoded in the structural copy — read it on the PDF page._"
)
IMAGE_LINK = re.compile(r"^!\[[^\]]*\]\((images/[^)]+)\)\s*$")
FIGURE_FILE = re.compile(r"p(\d+)_(\d+)\.png$")
TABLE_FILE = re.compile(r"p(\d+)_t(\d+)\.md$")
CAPTION = re.compile(r"^(Figure|Fig\.|Table)\s+(\d+|[IVXLCDM]+)\s*[:.]\s*(.+)$", re.I)
FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
ARXIV_ID = re.compile(r"(\d{4}\.\d{4,5})$")


def numeral(text: str) -> int:
    """`3` -> 3, `III` -> 3; 0 when it is neither."""
    if text.isdigit():
        return int(text)
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    previous = 0
    for char in reversed(text.upper()):
        value = values.get(char, 0)
        total = total - value if value < previous else total + value
        previous = max(previous, value)
    return total


def docling_version() -> str:
    try:
        from importlib.metadata import version

        return version("docling")
    except Exception:  # noqa: BLE001 - a missing dist is not a formatting failure
        return "unknown"


def yaml_value(text: str) -> str:
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def canonical_url(folder: str, stem: str) -> str:
    record = os.path.join(folder, "url.txt")
    if os.path.exists(record):
        with open(record, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if line.startswith("canonical_url:"):
                    return line.split(":", 1)[1].strip()
    match = ARXIV_ID.search(stem)
    return f"https://arxiv.org/abs/{match.group(1)}" if match else ""


def published(folder: str, stem: str) -> tuple[str, str]:
    """The source's own date, and where it came from.

    `published.txt` is written by `fetch_sources.sh` from the arXiv API (exact day). Without it the
    arXiv id still carries the month (`2611.12122` -> 2026-11), which is finer than the freshness
    window needs. Anything else is `unknown` — citable, never as a frontier claim.
    """
    record = os.path.join(folder, "published.txt")
    if os.path.exists(record):
        with open(record, encoding="utf-8", errors="replace") as fh:
            first = fh.readline().strip()
        if first:
            return first, "record"
    match = ARXIV_ID.search(stem)
    if match:
        digits = match.group(1)[:4]
        return f"20{digits[:2]}-{digits[2:]}", "arxiv-id"
    return "unknown", "unknown"


def folder_assets(folder: str) -> tuple[dict[int, int], dict[int, int]]:
    figures: dict[int, int] = {}
    tables: dict[int, int] = {}
    images = os.path.join(folder, "images")
    if os.path.isdir(images):
        for name in os.listdir(images):
            match = FIGURE_FILE.search(name)
            if match:
                figures[int(match.group(2))] = int(match.group(1))
    table_dir = os.path.join(folder, "tables")
    if os.path.isdir(table_dir):
        for name in os.listdir(table_dir):
            match = TABLE_FILE.search(name)
            if match:
                tables[int(match.group(2))] = int(match.group(1))
    return figures, tables


def strip_own_header(lines: list[str]) -> list[str]:
    """Remove a previous front matter and its source line so the pass is idempotent."""
    while lines and not lines[0].strip():
        lines.pop(0)
    if lines and lines[0].strip() == "---":
        try:
            end = lines.index("---", 1)
        except ValueError:
            return lines
        block = "\n".join(lines[1:end])
        if f"format: {FORMAT}" in block:
            lines = lines[end + 1 :]
    shown = 0
    kept: list[str] = []
    for line in lines:
        if line.strip():
            shown += 1
        if shown <= 3 and line.startswith("> **Source:**"):
            continue
        kept.append(line)
    while kept and not kept[0].strip():
        kept.pop(0)
    return kept


def format_body(lines: list[str], figures: dict[int, int], tables: dict[int, int]) -> list[str]:
    title_at = next((i for i, line in enumerate(lines) if line.strip()), None)
    if title_at is not None and lines[title_at].startswith("## "):
        lines[title_at] = "# " + lines[title_at][3:].strip()

    annotated: list[str] = []
    for line in lines:
        stripped = line.strip()
        caption = CAPTION.match(stripped)
        if caption and stripped == line:
            kind = caption.group(1).lower()
            number = numeral(caption.group(2))
            text = caption.group(3).strip()
            if kind.startswith("fig") and number in figures:
                annotated.append(f"*Figure {number} (p. {figures[number]}): {text}*")
                continue
            if kind == "table" and number in tables:
                annotated.append(f"**Table {number} (p. {tables[number]}):** {text}")
                continue
        annotated.append(line)

    out: list[str] = []
    for line in annotated:
        if line.strip() == "<!-- formula-not-decoded -->":
            out.append(FORMULA_PLACEHOLDER)
            continue
        image = IMAGE_LINK.match(line.strip())
        if image:
            target = image.group(1)
            match = FIGURE_FILE.search(target)
            page = int(match.group(1)) if match else 0
            number = int(match.group(2)) if match else 0
            out.append(f"![Figure {number} — p. {page}]({target})")
            continue
        if line.strip() == "<!-- image -->":
            out.append("> _Image not exported by docling — see the PDF page._")
            continue
        out.append(line)

    collapsed: list[str] = []
    for line in out:
        if not line.strip() and collapsed and not collapsed[-1].strip():
            continue
        collapsed.append(line)
    while collapsed and not collapsed[-1].strip():
        collapsed.pop()
    return collapsed


def normalize(folder: str) -> str:
    """Rewrite `<stem>.md` in archive-markdown/1. Returns the path written."""
    pdfs = sorted(name for name in os.listdir(folder) if name.endswith(".pdf"))
    if len(pdfs) != 1:
        raise SystemExit(f"FAIL: {folder} must hold exactly one .pdf (found {len(pdfs)})")
    stem = pdfs[0][:-4]
    md_path = os.path.join(folder, f"{stem}.md")
    index_path = os.path.join(folder, "index.json")
    if not os.path.exists(md_path):
        raise SystemExit(f"FAIL: no markdown in {folder}")
    if not os.path.exists(index_path):
        raise SystemExit(f"FAIL: no index.json in {folder}")
    with open(index_path, encoding="utf-8") as fh:
        index = json.load(fh)
    extractor = index.get("extractor") or {}
    if extractor.get("page_range", "all") != "all":
        raise SystemExit(f"SKIP: {folder} is a partial copy ({extractor.get('page_range')})")

    with open(md_path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    lines = strip_own_header(lines)
    figures, tables = folder_assets(folder)
    body = format_body(lines, figures, tables)

    title_at = next((i for i, line in enumerate(body) if re.match(r"^#{1,2} ", line)), None)
    if title_at is None:
        body.insert(0, f"# {stem}")
        title_at = 0
    if body[title_at].startswith("## "):
        body[title_at] = "# " + body[title_at][3:].strip()
    title = body[title_at][2:].strip()

    url = canonical_url(folder, stem)
    arxiv = ARXIV_ID.search(stem)
    front = [
        "---",
        f"title: {yaml_value(title)}",
        f"source: {stem}.pdf",
    ]
    if arxiv:
        front.append(f"arxiv: {arxiv.group(1)}")
    if url:
        front.append(f"canonical_url: {url}")
    value, origin = published(folder, stem)
    front.append(f"published: {yaml_value(value)}")
    front.append(f"published_source: {origin}")
    front += [
        f"pages: {index.get('pages', 0)}",
        f"sha256: {index.get('sha256', '')}",
        f"figures: {len(figures)}",
        f"tables: {len(tables)}",
        f"formulas: {'latex' if extractor.get('formulas') else 'placeholders'}",
        "extractor: docling",
        f"docling_version: {docling_version()}",
        f"format: {FORMAT}",
        "---",
        "",
    ]

    link = f"[arXiv:{arxiv.group(1)}]({url})" if arxiv and url else (url or f"`{stem}.pdf`")
    source_line = (
        f"> **Source:** {link} — {index.get('pages', 0)} pages, {len(figures)} figures, "
        f"{len(tables)} tables — `{stem}.pdf`, sha256 `{index.get('sha256', '')[:12]}…` "
        f"({FORMAT} via docling {docling_version()})."
    )
    rest = [line for line in body[:title_at] if line.strip()] + body[title_at + 1 :]
    while rest and not rest[0].strip():
        rest.pop(0)
    document = "\n".join(front + [body[title_at]] + [""] + [source_line, ""] + rest)
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(document.rstrip("\n") + "\n")
    return md_path


def check(folder: str) -> list[str]:
    pdfs = sorted(name for name in os.listdir(folder) if name.endswith(".pdf"))
    if len(pdfs) != 1:
        return [f"{folder}: expected one .pdf"]
    stem = pdfs[0][:-4]
    md_path = os.path.join(folder, f"{stem}.md")
    if not os.path.exists(md_path):
        return [f"{md_path}: missing"]
    with open(md_path, encoding="utf-8") as fh:
        text = fh.read()
    problems: list[str] = []
    front = FRONT_MATTER.match(text)
    if not front or f"format: {FORMAT}" not in front.group(1):
        problems.append(f"{md_path}: no {FORMAT} front matter")
    if not front or "published:" not in front.group(1):
        problems.append(f"{md_path}: no published date")
    if "\n# " not in "\n" + text:
        problems.append(f"{md_path}: no title heading")
    if "<!-- formula-not-decoded -->" in text:
        problems.append(f"{md_path}: invisible formula placeholder")
    for target in re.findall(r"!\[[^\]]*\]\((images/[^)]+)\)", text):
        if not os.path.exists(os.path.join(folder, target)):
            problems.append(f"{md_path}: broken image link {target}")
    return problems


def source_folders():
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
            if len(pdfs) == 1 and os.path.exists(os.path.join(real, "index.json")):
                seen.add(real)
                yield real


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", nargs="?")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    if not args.all and not args.folder:
        parser.error("give a source folder or --all")
    folders = list(source_folders()) if args.all else [os.path.abspath(args.folder)]
    if args.check:
        problems = [item for folder in folders for item in check(folder)]
        for item in problems:
            print(f"FAIL {item}")
        print(f"{'PASS' if not problems else 'FAIL'}: {len(folders)} folders checked")
        return 1 if problems else 0
    written = 0
    failed = 0
    for folder in folders:
        try:
            normalize(folder)
            written += 1
        except SystemExit as exc:
            failed += 1
            print(f"SKIP {exc}")
    print(f"normalized={written} skipped={failed} format={FORMAT}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
