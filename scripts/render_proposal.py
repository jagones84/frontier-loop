#!/usr/bin/env python3
"""Render a self-proposal page to a self-contained HTML file beside it.

A self-proposal is the decision page of one loop iteration. The local state root is `.agent` by
default and `RESEARCH_STATE` overrides it; the pages live in `<state>/tester_harness/proposals/`.
The Markdown page is canonical; this script writes `<stem>.html` — no external assets, no script, one
file the operator can open — and `--check` proves the HTML is a render of the Markdown, never a
hand-edited second copy.

Usage:
    python3 scripts/render_proposal.py                 # render every page under proposals/
    python3 scripts/render_proposal.py --check         # exit 1 if an HTML file is stale or missing
    python3 scripts/render_proposal.py <page.md>       # render one page
"""

from __future__ import annotations

import html
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
while ROOT != ROOT.parent and not (ROOT / "SKILLS/research/SKILL.md").exists():
    ROOT = ROOT.parent
STATE = Path(os.environ.get("RESEARCH_STATE", str(ROOT / ".agent")))
PROPOSALS = STATE / "tester_harness/proposals"

FRONT_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
STYLE = """
body{font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif;max-width:1100px;margin:2rem auto;
padding:0 1.2rem;color:#1c1e21;background:#fff}
h1{font-size:1.5rem;margin:0 0 .2rem} .meta{color:#5b6270;font-size:.85rem;margin-bottom:1.4rem}
h2{font-size:1.05rem;margin:1.8rem 0 .5rem;border-bottom:1px solid #e3e6ec;padding-bottom:.2rem}
table{border-collapse:collapse;width:100%;font-size:.86rem}
th,td{border:1px solid #d7dbe3;padding:.42rem .5rem;vertical-align:top;text-align:left}
th{background:#f4f6fa;font-weight:600}
tr:nth-child(even) td{background:#fafbfd}
code{background:#f1f3f7;padding:.05rem .25rem;border-radius:3px;font-size:.85em}
.status-accepted{color:#0a6b2d;font-weight:600} .status-rejected{color:#9a1b1b;font-weight:600}
.status-parked{color:#8a5a00;font-weight:600}
.decision{border-left:4px solid #2b6cb0;background:#f2f7fd;padding:.7rem .9rem;margin:1rem 0}
"""


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def inline(text: str) -> str:
    """Escape HTML, then keep `code` spans and **bold** — the only inline markup a proposal uses."""
    out = html.escape(text)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    return re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", out)


def render(text: str) -> str:
    fm = FRONT_RE.match(text)
    fields: dict[str, str] = {}
    if fm:
        for line in fm.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fields[k.strip()] = v.strip()
        text = text[fm.end():]
    title = fields.get("title", "Self-proposal")
    meta = " · ".join(
        f"{k}: {fields[k]}" for k in ("date", "iteration", "cycle", "status") if k in fields
    )
    body: list[str] = []
    table: list[list[str]] = []
    quote: list[str] = []
    in_list = False

    def flush_table() -> None:
        if table:
            body.append(render_table(table))
            table.clear()

    def flush_quote() -> None:
        if quote:
            body.append(f'<div class="decision">{inline(" ".join(quote))}</div>')
            quote.clear()

    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("|"):
            if in_list:
                body.append("</ul>")
                in_list = False
            flush_quote()
            row = cells(line)
            if all(re.fullmatch(r":?-{3,}:?", c) for c in row):
                continue
            table.append(row)
            continue
        flush_table()
        if line.startswith("> "):
            if in_list:
                body.append("</ul>")
                in_list = False
            quote.append(line[2:].strip())
            continue
        flush_quote()
        if not line or line.startswith("# "):
            continue
        if line.startswith("## "):
            if in_list:
                body.append("</ul>")
                in_list = False
            body.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("- "):
            if not in_list:
                body.append("<ul>")
                in_list = True
            body.append(f"<li>{inline(line[2:])}</li>")
        else:
            body.append(f"<p>{inline(line)}</p>")
    flush_table()
    flush_quote()
    if in_list:
        body.append("</ul>")
    return (
        "<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
        f"<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>{html.escape(title)}"
        f"</title><style>{STYLE}</style></head><body>\n<h1>{inline(title)}</h1>\n"
        f'<div class="meta">{html.escape(meta)}</div>\n' + "\n".join(body) + "\n</body></html>\n"
    )


def render_table(rows: list[list[str]]) -> str:
    head, *rest = rows
    out = ["<table><thead><tr>"] + [f"<th>{inline(c)}</th>" for c in head] + ["</tr></thead><tbody>"]
    for row in rest:
        out.append("<tr>")
        for i, cell in enumerate(row):
            value = inline(cell)
            if i == 1 and cell in ("accepted", "rejected", "parked"):
                value = f'<span class="status-{cell}">{cell}</span>'
            out.append(f"<td>{value}</td>")
        out.append("</tr>")
    out.append("</tbody></table>")
    return "".join(out)


def pages() -> list[Path]:
    return [p for p in sorted(PROPOSALS.glob("*.md")) if p.name != "LEDGER.md"] if PROPOSALS.is_dir() else []


def page_meta(page: Path) -> dict[str, str]:
    match = FRONT_RE.match(page.read_text(encoding="utf-8"))
    fields: dict[str, str] = {}
    if match:
        for line in match.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fields[k.strip()] = v.strip()
    return fields


def render_index(all_pages: list[Path]) -> str:
    """One reading path: every iteration, its status and its decision, linking to the page render."""
    rows = []
    for page in all_pages:
        meta = page_meta(page)
        rows.append(
            "<tr>"
            f'<td><a href="{page.stem}.html">{html.escape(meta.get("iteration", page.stem))}</a></td>'
            f'<td>{html.escape(meta.get("date", ""))}</td>'
            f'<td>{html.escape(meta.get("status", ""))}</td>'
            f'<td>{html.escape(meta.get("title", page.stem))}</td>'
            "</tr>"
        )
    body = "\n".join(rows) or '<tr><td colspan="4">no proposal pages</td></tr>'
    return (
        "<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>Self-proposals — index</title><style>{STYLE}</style></head><body>\n"
        "<h1>Self-proposals — index</h1>\n"
        f'<div class="meta">{len(all_pages)} pages, newest iteration last</div>\n'
        "<table><thead><tr><th>iteration</th><th>date</th><th>status</th><th>title</th></tr></thead>"
        f"<tbody>\n{body}\n</tbody></table>\n</body></html>\n"
    )


def main(argv: list[str]) -> int:
    check = "--check" in argv
    explicit = [Path(a) for a in argv[1:] if a.endswith(".md")]
    if not explicit and not PROPOSALS.is_dir():
        print("no local proposal history; nothing to check" if check else "no local proposal history")
        return 0
    targets = explicit or pages()
    all_pages = pages()
    problems = []
    for page in targets:
        html_path = page.with_suffix(".html")
        expected = render(page.read_text(encoding="utf-8"))
        if check:
            actual = html_path.read_text(encoding="utf-8") if html_path.exists() else ""
            if actual != expected:
                problems.append(f"stale {html_path.relative_to(ROOT)}")
            else:
                print(f"ok   {page.name}")
        else:
            html_path.write_text(expected, encoding="utf-8")
            print(f"rendered {html_path.relative_to(ROOT)}")
    index_path = PROPOSALS / "INDEX.html"
    index = render_index(all_pages)
    if check:
        actual = index_path.read_text(encoding="utf-8") if index_path.exists() else ""
        if actual != index:
            problems.append(f"stale {index_path.relative_to(ROOT)}")
        else:
            print("ok   INDEX.html")
    else:
        index_path.write_text(index, encoding="utf-8")
        print(f"rendered {index_path.relative_to(ROOT)}")
    if problems:
        print("FAIL: " + "; ".join(problems))
        return 1
    print("PASS: proposal pages render" if check else "PASS: proposal pages written")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
