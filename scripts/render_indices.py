#!/usr/bin/env python3
"""Render the per-argument source view and the per-run retrieval index.

Layout contract (rules §4):

    data/<domain>/<leaf>/reports/…                    the reports
    data/<domain>/<leaf>/sources/downloads/…          pdf / html (one physical copy)
    data/<domain>/<leaf>/sources/extractions/…        pdftotext companions
    data/<domain>/<leaf>/sources/urls.tsv             canonical URLs, one row per source
    data/<domain>/<leaf>/sources/_SOURCES.md          human table

A source cited by more than one leaf lives physically in the first leaf (sorted) and is
symlinked into the others. This script creates and verifies those links and the two indexes.

Usage:
    python3 scripts/render_indices.py                 # rebuild every leaf view
    python3 scripts/render_indices.py --check         # exit 1 if stale (CI)
    python3 scripts/render_indices.py --run --report <path> [--report …] [--batch …] [--slug …]
"""

from __future__ import annotations

import argparse
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DATA = os.path.join(ROOT, "data")
REGISTRY = os.path.join(ROOT, "SOURCES.md")
KEY = re.compile(r"S-\d{4}-\d{2}-\d{2}-\d{3}")
RANGE = re.compile(r"(S-\d{4}-\d{2}-\d{2}-)(\d{3})\s*…\s*(S-\d{4}-\d{2}-\d{2}-)(\d{3})")
VIEW_KINDS = ("downloads", "extractions")


def read(path: str) -> str:
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def repo_path(path: str) -> str:
    return os.path.relpath(path, ROOT)


def leaf_of_source(path: str) -> str:
    """`data/AI/Harness/X/sources/downloads/f.pdf` -> `AI/Harness/X`."""
    marker = "/sources/"
    if path.startswith("data/") and marker in path:
        return path[len("data/"):].split(marker, 1)[0]
    return ""


def registry() -> dict[str, dict[str, object]]:
    rows: dict[str, dict[str, object]] = {}
    for line in read(REGISTRY).splitlines():
        if not line.startswith("| S-"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 8:
            continue
        rows[cells[0]] = {
            "key": cells[0],
            "type": cells[1],
            "title": cells[2],
            "url": cells[3],
            "paths": [p for p in re.findall(r"`([^`]+)`", cells[4]) if p.startswith("data/")],
            "via": cells[5],
            "status": cells[7],
        }
    return rows


def report_keys(path: str) -> set[str]:
    text = read(path)
    keys = set(KEY.findall(text))
    front = text.split("---", 2)[1] if text.startswith("---") else ""
    match = re.search(r"^sources:\s*\[(.*?)\]", front, re.M | re.S)
    if match:
        for p1, a, p2, b in RANGE.findall(match.group(1)):
            if p1 == p2:
                keys |= {f"{p1}{n:03d}" for n in range(int(a), int(b) + 1)}
    return keys


def leaves() -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for base, dirs, files in os.walk(DATA):
        dirs[:] = [d for d in dirs if not d.startswith("_")]
        if os.path.basename(base) != "reports":
            continue
        leaf = os.path.dirname(base)
        found[leaf] = [
            os.path.join(base, name)
            for name in sorted(files)
            if name.endswith(".md") and not name.endswith("_index.md")
        ]
    return found


def taxonomy(leaf: str) -> str:
    return os.path.relpath(leaf, DATA).replace(os.sep, "/")


def expected(leaf: str, reports: list[str], rows: dict[str, dict[str, object]]):
    keys: set[str] = set()
    cited: dict[str, list[str]] = {}
    for report in reports:
        for key in report_keys(report):
            if key in rows:
                keys.add(key)
                cited.setdefault(key, []).append(os.path.basename(report))

    links: dict[str, str] = {}
    urls: list[str] = [
        "key\ttype\tsource\tcanonical_url\tacquired_via\tstatus\tdownload\textraction\tcited_by"
    ]
    table: list[str] = []

    for key in sorted(keys):
        row = rows[key]
        download = extraction = "-"
        for path in row["paths"]:
            owner = leaf_of_source(path)
            kind = os.path.basename(os.path.dirname(path))
            name = os.path.basename(path)
            if kind not in VIEW_KINDS:
                continue
            physical = os.path.join(ROOT, path)
            if not os.path.exists(physical):
                continue
            if owner != taxonomy(leaf):
                link = os.path.join(leaf, "sources", kind, name)
                links[os.path.relpath(link, leaf)] = physical
            if kind == "downloads":
                download = f"downloads/{name}"
            else:
                extraction = f"extractions/{name}"

        users = ", ".join(sorted(set(cited.get(key, []))))
        title = str(row["title"]).replace("\t", " ")
        urls.append(
            f"{key}\t{row['type']}\t{title}\t{row['url']}\t{row['via']}\t"
            f"{row['status']}\t{download}\t{extraction}\t{users}"
        )
        files = []
        if download != "-":
            files.append(f"[pdf/html]({download})")
        if extraction != "-":
            files.append(f"[txt]({extraction})")
        table.append(
            f"| {key} | {row['type']} | {title.replace('|', chr(92) + '|')} | "
            f"{'<br>'.join(files) or '—'} | {row['url']} | {users} |"
        )

    markdown = "\n".join(
        [
            f"# Sources for {taxonomy(leaf)}",
            "",
            "Generated by `scripts/render_indices.py` — do not edit by hand.",
            "Downloads (`pdf`/`html`) and extractions (`txt`) live in this leaf; a source shared",
            "with another leaf is a relative symlink to the leaf that owns the physical copy.",
            "Canonical URLs are in [`urls.tsv`](urls.tsv).",
            "",
            "| key | type | source | files | canonical url | cited by |",
            "|---|---|---|---|---|---|",
            *table,
            "",
        ]
    )
    return markdown, "\n".join(urls) + "\n", links


def apply(leaf: str, markdown: str, urls: str, links: dict[str, str], check: bool) -> list[str]:
    problems: list[str] = []
    sources = os.path.join(leaf, "sources")
    if not check:
        for kind in VIEW_KINDS:
            os.makedirs(os.path.join(sources, kind), exist_ok=True)

    for rel, target in sorted(links.items()):
        path = os.path.join(leaf, rel)
        if check:
            if not os.path.islink(path) or os.path.realpath(path) != target:
                problems.append(f"missing/stale link {repo_path(path)}")
            continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        relative = os.path.relpath(target, os.path.dirname(path))
        if os.path.islink(path):
            if os.readlink(path) == relative:
                continue
            os.unlink(path)
        elif os.path.exists(path):
            problems.append(f"refusing to replace real file {repo_path(path)}")
            continue
        os.symlink(relative, path)

    expected_links = {os.path.normpath(os.path.join(leaf, rel)) for rel in links}
    for kind in VIEW_KINDS:
        folder = os.path.join(sources, kind)
        if not os.path.isdir(folder):
            continue
        for name in os.listdir(folder):
            path = os.path.join(folder, name)
            if os.path.islink(path) and os.path.normpath(path) not in expected_links:
                if check:
                    problems.append(f"stale link {repo_path(path)}")
                else:
                    os.unlink(path)

    for name, text in (("urls.tsv", urls), ("_SOURCES.md", markdown)):
        path = os.path.join(sources, name)
        if check:
            if not os.path.exists(path) or read(path) != text:
                problems.append(f"stale {repo_path(path)}")
        else:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
    return problems


def rebuild(check: bool) -> int:
    rows = registry()
    problems: list[str] = []
    link_count = 0
    for leaf, reports in sorted(leaves().items()):
        markdown, urls, links = expected(leaf, reports, rows)
        problems += apply(leaf, markdown, urls, links, check)
        link_count += len(links)
    if problems:
        for item in problems:
            print(f"FAIL {item}")
        return 1
    print(f"PASS: argument source views current ({link_count} links)")
    return 0


def run_index(reports: list[str], batch: str, slug: str) -> int:
    rows = registry()
    keys: set[str] = set()
    for report in reports:
        keys |= report_keys(report)
    front = read(reports[0]).split("---", 2)[1] if read(reports[0]).startswith("---") else ""
    match = re.search(r"^date:\s*(\d{4}-\d{2}-\d{2})", front, re.M)
    date = match.group(1) if match else "1970-01-01"
    slug = slug or os.path.splitext(os.path.basename(reports[0]))[0].replace(f"{date}_", "")
    destination = os.path.join(os.path.dirname(reports[0]), f"{date}_{slug}_index.md")

    lines = [
        "---",
        f"title: Retrieval and generated-file index — {slug}, {date}",
        f"date: {date}",
        f"topic: {taxonomy(os.path.dirname(os.path.dirname(reports[0])))}",
        "question: Which files did this research run retrieve and generate, with their absolute paths?",
        "type: audit",
        "sources: [" + ", ".join(sorted(keys)) + "]",
        "confidence: high (every path was checked on disk at generation time)",
        "supersedes: none",
        "---",
        "",
        "# Retrieval and generated-file index",
        "",
        "Base path `/home/jagones/Repositories/Reserach` is mounted on the Windows operator",
        "machine as `Z:\\Repositories\\Reserach`; both refer to the same bytes.",
        "",
        "## Retrieved sources",
        "",
        "| key | type | source | local files (absolute path, bytes) | canonical url |",
        "|---|---|---|---|---|",
    ]
    for key in sorted(keys):
        row = rows.get(key)
        if not row:
            continue
        files = []
        for path in row["paths"]:
            absolute = os.path.join(ROOT, path)
            size = f"{os.path.getsize(absolute):,}" if os.path.exists(absolute) else "MISSING"
            files.append(f"`{absolute}` ({size})")
        title = str(row["title"]).replace("|", "\\|")
        lines.append(
            f"| {key} | {row['type']} | {title} | {'<br>'.join(files)} | {row['url']} |"
        )

    lines += ["", "## Generated files", "", "| file (absolute path) | bytes |", "|---|---|"]
    generated = [destination, *reports]
    for leaf in sorted({os.path.dirname(os.path.dirname(r)) for r in reports}):
        generated.append(os.path.join(leaf, "sources", "_SOURCES.md"))
        generated.append(os.path.join(leaf, "sources", "urls.tsv"))
    if batch:
        generated.append(os.path.abspath(batch))
    generated.append(REGISTRY)
    for path in generated:
        size = f"{os.path.getsize(path):,}" if os.path.exists(path) else "MISSING"
        lines.append(f"| `{os.path.abspath(path)}` | {size} |")
    lines.append("")

    with open(destination, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(destination)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--report", action="append", default=[])
    parser.add_argument("--batch", default="")
    parser.add_argument("--slug", default="")
    args = parser.parse_args()

    if args.run:
        reports = [os.path.abspath(p) for p in args.report]
        if not reports:
            print("--run needs at least one --report")
            return 1
        return run_index(reports, os.path.abspath(args.batch) if args.batch else "", args.slug)
    return rebuild(args.check)


if __name__ == "__main__":
    sys.exit(main())
