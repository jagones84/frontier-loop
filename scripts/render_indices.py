#!/usr/bin/env python3
"""Render the per-argument source view, the agent index and the per-run retrieval index.

Layout contract (storage §1.1) — the URL is the primary record, so one folder per source:

    data/<domain>/<leaf>/reports/…                        the reports
    data/<domain>/<leaf>/sources/urls/<stem>/url.txt      canonical URL + recipe (rendered)
    data/<domain>/<leaf>/sources/urls/<stem>/<stem>.pdf|.html  the bytes, downloaded name
    data/<domain>/<leaf>/sources/urls/<stem>/<stem>.txt   pdftotext companion
    data/<domain>/<leaf>/sources/urls/<stem>/<stem>.md    docling structure (optional, on demand)
    data/<domain>/<leaf>/sources/urls/<stem>/images/      figures (optional)
    data/<domain>/<leaf>/sources/urls/<stem>/tables/      table fragments (optional)
    data/<domain>/<leaf>/sources/urls/<stem>/index.json   inventory of the above (optional)
    data/<domain>/<leaf>/sources/_SOURCES.md              human table for the leaf
    data/<domain>/<leaf>/sources/_INDEX.tsv               machine table for an agent

A source cited by more than one leaf lives physically in the first leaf (sorted) and its whole
`urls/<stem>/` folder is symlinked into the others. This script creates and verifies those folder
links, the `url.txt` record, `_SOURCES.md` and `_INDEX.tsv`.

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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.paths import archive_root  # noqa: E402

ROOT = archive_root()
DATA = os.path.join(ROOT, "data")
REGISTRY = os.path.join(ROOT, "SOURCES.md")
KEY = re.compile(r"S-\d{4}-\d{2}-\d{2}-\d{3}")
RANGE = re.compile(r"(S-\d{4}-\d{2}-\d{2}-)(\d{3})\s*…\s*(S-\d{4}-\d{2}-\d{2}-)(\d{3})")
LEGACY_DIRS = ("downloads", "extractions")


def read(path: str) -> str:
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def repo_path(path: str) -> str:
    return os.path.relpath(path, ROOT)


def leaf_of_source(path: str) -> str:
    """`data/AI/Harness/X/sources/urls/<stem>/<file>` -> `AI/Harness/X`."""
    marker = "/sources/"
    if path.startswith("data/") and marker in path:
        return path[len("data/"):].split(marker, 1)[0]
    return ""


def stem_of(path: str) -> str:
    """`data/AI/Harness/X/sources/urls/<stem>/<file>` -> `<stem>`."""
    return os.path.basename(os.path.dirname(path))


def portable(path: str) -> str:
    """Repo-relative when the path is inside the research root, absolute otherwise.

    A generated index must not embed the machine's root: the archive is published and a clone at
    another path would carry a dead absolute path. A path that genuinely lives outside the root
    stays absolute, because that is the honest answer.
    """
    absolute = os.path.abspath(path)
    try:
        inside = os.path.relpath(absolute, ROOT)
    except ValueError:
        return absolute
    return absolute if inside.startswith("..") else inside.replace(os.sep, "/")


def registry() -> dict[str, dict[str, object]]:
    rows: dict[str, dict[str, object]] = {}
    if not os.path.isfile(REGISTRY):
        # The registry is content, not skeleton: a clone starts without one.
        return rows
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
        if os.path.basename(base) == "reports":
            leaf = os.path.dirname(base)
            found.setdefault(leaf, []).extend(
                os.path.join(base, name)
                for name in sorted(files)
                if name.endswith(".md") and not name.endswith(("_index.md", "_scope.md"))
            )
        elif os.path.basename(base) == "urls":
            # A leaf that owns a stored source gets its generated views even before a report
            # exists: data/<domain>/<leaf>/sources/urls -> the leaf is two levels up.
            found.setdefault(os.path.dirname(os.path.dirname(base)), [])
    return found


def taxonomy(leaf: str) -> str:
    return os.path.relpath(leaf, DATA).replace(os.sep, "/")


def url_record(row: dict[str, object], users: str) -> str:
    files = [os.path.basename(p) for p in row["paths"]]
    lines = [
        f"key: {row['key']}",
        f"type: {row['type']}",
        f"title: {row['title']}",
        f"canonical_url: {row['url']}",
        f"acquired_via: {row['via']}",
        f"status: {row['status']}",
        f"local: {', '.join(files) if files else '—'}",
        f"cited_by: {users}",
    ]
    return "\n".join(lines) + "\n"


def expected(leaf: str, reports: list[str], rows: dict[str, dict[str, object]],
             global_cited: dict[str, set[str]]):
    keys: set[str] = set()
    cited: dict[str, list[str]] = {}
    for report in reports:
        for key in report_keys(report):
            if key in rows:
                keys.add(key)
                cited.setdefault(key, []).append(os.path.basename(report))
    # A source owned by this leaf is listed even before a report cites it, with `cited_by` empty:
    # a stored paper no report has used yet must still be findable by grepping `_INDEX.tsv`.
    # Registry-derived (no filesystem probe), so the file stays identical on a clone.
    for key, row in rows.items():
        paths = [p for p in row["paths"] if "/sources/urls/" in p]
        if paths and leaf_of_source(paths[0]) == taxonomy(leaf):
            keys.add(key)

    links: dict[str, str] = {}
    records: dict[str, str] = {}
    table: list[str] = []
    index_rows: list[str] = [
        "key\ttype\ttitle\tcanonical_url\tprose\tstatus\tcited_by"
    ]

    for key in sorted(keys):
        row = rows[key]
        stems: dict[str, list[str]] = {}
        for path in row["paths"]:
            if "/sources/urls/" not in path:
                continue
            stems.setdefault(stem_of(path), []).append(path)
        files: list[str] = []
        all_users = ", ".join(sorted(global_cited.get(key, set())))
        for stem, paths in stems.items():
            owner = leaf_of_source(paths[0])
            physical = os.path.join(ROOT, "data", owner, "sources", "urls", stem)
            if owner != taxonomy(leaf) and os.path.isdir(physical):
                link = os.path.join(leaf, "sources", "urls", stem)
                links[os.path.relpath(link, leaf)] = physical
            else:
                records[physical] = url_record(row, all_users)
            for path in paths:
                files.append(f"[{os.path.basename(path)}](urls/{stem}/{os.path.basename(path)})")

            # Registry-derived only: the payload is gitignored, so a filesystem probe would make
            # this file differ on a clone. Per-source page/table/figure counts live in index.json.
            txt = next((p for p in paths if p.endswith(".txt")), "")
            prose = f"urls/{stem}/{os.path.basename(txt)}" if txt else "-"
            index_rows.append(
                f"{key}\t{row['type']}\t{row['title']}\t{row['url']}\t{prose}\t"
                f"{row['status']}\t{', '.join(sorted(set(cited.get(key, []))))}"
            )

        users = ", ".join(sorted(set(cited.get(key, []))))
        title = str(row["title"]).replace("|", "\\|")
        table.append(
            f"| {key} | {row['type']} | {title} | "
            f"{'<br>'.join(files) or '—'} | {row['url']} | {users} |"
        )

    markdown = "\n".join(
        [
            f"# Sources for {taxonomy(leaf)}",
            "",
            "Generated by `scripts/render_indices.py` — do not edit by hand.",
            "Each source is one folder, `urls/<stem>/`, whose `url.txt` is the primary record",
            "(canonical URL + recipe). The payload keeps its downloaded name (`<stem>.pdf|.html`",
            "plus `<stem>.txt`); a source shared with another leaf is a relative symlink to the folder.",
            "`_INDEX.tsv` is the machine-readable view of this table.",
            "",
            "| key | type | source | files | canonical url | cited by |",
            "|---|---|---|---|---|---|",
            *table,
            "",
        ]
    )
    return markdown, "\n".join(index_rows) + "\n", records, links


def apply(leaf: str, markdown: str, index_tsv: str, records: dict[str, str],
          links: dict[str, str], check: bool) -> list[str]:
    problems: list[str] = []
    sources = os.path.join(leaf, "sources")
    urls_dir = os.path.join(sources, "urls")
    if not check:
        os.makedirs(urls_dir, exist_ok=True)

    for kind in LEGACY_DIRS:
        legacy = os.path.join(sources, kind)
        if os.path.isdir(legacy):
            problems.append(f"legacy folder {repo_path(legacy)} (sources are urls/<stem>/ now)")

    for rel, target in sorted(links.items()):
        path = os.path.join(leaf, rel)
        if check:
            if not os.path.islink(path) or os.path.realpath(path) != os.path.realpath(target):
                problems.append(f"missing/stale link {repo_path(path)}")
            continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        relative = os.path.relpath(target, os.path.dirname(path))
        if os.path.islink(path):
            if os.readlink(path) == relative:
                continue
            os.unlink(path)
        elif os.path.exists(path):
            problems.append(f"refusing to replace real folder {repo_path(path)}")
            continue
        os.symlink(relative, path)

    expected_links = {os.path.normpath(os.path.join(leaf, rel)) for rel in links}
    if os.path.isdir(urls_dir):
        for name in os.listdir(urls_dir):
            path = os.path.join(urls_dir, name)
            if os.path.islink(path) and os.path.normpath(path) not in expected_links:
                if check:
                    problems.append(f"stale link {repo_path(path)}")
                else:
                    os.unlink(path)

    for folder, text in records.items():
        path = os.path.join(folder, "url.txt")
        if check:
            # The whole urls/ tree is gitignored payload: on a clone without it, url.txt is
            # absent by design. Only a missing record *inside an existing folder* is a defect.
            if not os.path.isdir(folder):
                continue
            if not os.path.exists(path) or read(path) != text:
                problems.append(f"stale {repo_path(path)}")
        else:
            os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)

    for name, text in (("_SOURCES.md", markdown), ("_INDEX.tsv", index_tsv)):
        path = os.path.join(sources, name)
        if check:
            if not os.path.exists(path) or read(path) != text:
                problems.append(f"stale {repo_path(path)}")
        else:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)

    legacy_table = os.path.join(sources, "urls.tsv")
    if os.path.exists(legacy_table):
        if check:
            problems.append(f"legacy {repo_path(legacy_table)} (one url.txt per source now)")
        else:
            os.unlink(legacy_table)
    return problems


def rebuild(check: bool) -> int:
    rows = registry()
    tree = leaves()
    global_cited: dict[str, set[str]] = {}
    for reports in tree.values():
        for report in reports:
            for key in report_keys(report):
                global_cited.setdefault(key, set()).add(os.path.basename(report))

    records_all: dict[str, str] = {}
    for key, row in rows.items():
        groups: dict[str, list[str]] = {}
        for path in row["paths"]:
            if "/sources/urls/" not in path:
                continue
            groups.setdefault(stem_of(path), []).append(path)
        users = ", ".join(sorted(global_cited.get(key, set())))
        for stem, paths in groups.items():
            folder = os.path.join(ROOT, "data", leaf_of_source(paths[0]), "sources", "urls", stem)
            records_all[folder] = url_record(row, users)

    problems: list[str] = []
    link_count = 0
    for leaf, reports in sorted(tree.items()):
        markdown, index_tsv, _records, links = expected(leaf, reports, rows, global_cited)
        records = {
            path: text
            for path, text in records_all.items()
            if leaf_of_source(repo_path(path)) == taxonomy(leaf)
        }
        problems += apply(leaf, markdown, index_tsv, records, links, check)
        link_count += len(links)
    if check:
        # The run index is part of the report contract. Comparing every index byte-for-byte with a
        # fresh render would mark history stale whenever the registry grows, so the gate checks the
        # properties that matter: the index exists, lists its report, names only paths on disk, and
        # carries the report's keys.
        for reports in tree.values():
            for report in reports:
                front = read(report).split("---", 2)[1] if read(report).startswith("---") else ""
                match = re.search(r"^date:\s*(\d{4}-\d{2}-\d{2})", front, re.M)
                date = match.group(1) if match else "1970-01-01"
                slug = os.path.splitext(os.path.basename(report))[0].replace(f"{date}_", "")
                destination = os.path.join(os.path.dirname(report), f"{date}_{slug}_index.md")
                if not os.path.exists(destination):
                    problems.append(f"missing run index {repo_path(destination)}")
                    continue
                text = read(destination)
                if os.path.basename(report) not in text:
                    problems.append(f"run index does not list its report: {repo_path(destination)}")
                for rel in re.findall(r"`(data/[^`]+)`", text):
                    if not os.path.exists(os.path.join(ROOT, rel)):
                        problems.append(f"run index names a missing path: {rel}")
                if front:
                    index_front = text.split("---", 2)[1] if text.startswith("---") else ""
                    for key in sorted(report_keys(report)):
                        if key not in index_front:
                            problems.append(f"run index omits {key}: {repo_path(destination)}")
    if not check:
        from render_manifest import write_manifest
        from render_cycles import write_cycles

        if write_manifest() != 0:
            problems.append("render_manifest.py could not render MANIFEST.tsv")
        if write_cycles() != 0:
            problems.append("render_cycles.py could not render CYCLES.tsv")

    if problems:
        for item in problems:
            print(f"FAIL {item}")
        return 1
    print(f"PASS: argument source views current ({link_count} links)")
    return 0


def run_index_text(reports: list[str], batch: str, slug: str) -> tuple[str, str]:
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
        "question: Which files did this research run retrieve and generate, with their paths in the archive?",
        "type: audit",
        "sources: [" + ", ".join(sorted(keys)) + "]",
        "confidence: high (every path was checked on disk at generation time)",
        "supersedes: none",
        "---",
        "",
        "# Retrieval and generated-file index",
        "",
        "Paths are relative to the research root; a file outside the root keeps an",
        "absolute path.",
        "",
        "## Retrieved sources",
        "",
        "| key | type | source | local files (path, bytes) | canonical url |",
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
            files.append(f"`{portable(absolute)}` ({size})")
        title = str(row["title"]).replace("|", "\\|")
        lines.append(
            f"| {key} | {row['type']} | {title} | {'<br>'.join(files)} | {row['url']} |"
        )

    lines += ["", "## Generated files", "", "| file (path) | bytes |", "|---|---|"]
    generated = [destination, *reports]
    for leaf in sorted({os.path.dirname(os.path.dirname(r)) for r in reports}):
        generated.append(os.path.join(leaf, "sources", "_SOURCES.md"))
        generated.append(os.path.join(leaf, "sources", "_INDEX.tsv"))
    if batch:
        generated.append(os.path.abspath(batch))
    generated.append(REGISTRY)
    for path in generated:
        size = f"{os.path.getsize(path):,}" if os.path.exists(path) else "MISSING"
        lines.append(f"| `{portable(os.path.abspath(path))}` | {size} |")
    lines.append("")
    return "\n".join(lines) + "\n", destination


def run_index(reports: list[str], batch: str, slug: str) -> int:
    text, destination = run_index_text(reports, batch, slug)
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(text)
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
        reports = [os.path.join(ROOT, p) if not os.path.isabs(p) and os.path.exists(os.path.join(ROOT, p))
                   else os.path.abspath(p) for p in args.report]
        if not reports:
            print("--run needs at least one --report")
            return 1
        return run_index(reports, os.path.abspath(args.batch) if args.batch else "", args.slug)
    return rebuild(args.check)


if __name__ == "__main__":
    sys.exit(main())
