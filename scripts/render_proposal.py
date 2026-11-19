#!/usr/bin/env python3
"""Render a self-proposal page to a self-contained HTML file beside it.

A self-proposal is the decision page of one loop iteration. The local state root is `.agent` by
default and `RESEARCH_STATE` overrides it; the pages live in `<state>/tester_harness/proposals/`.
The Markdown page is canonical; this script writes `<stem>.html` — dark theme, no external assets, no
script, one file the operator can open — and `--check` proves the HTML is a render of the Markdown,
never a hand-edited second copy. A fenced `mermaid` block is rendered to inline SVG with
mermaid-cli (preferred map; skill §4.10); a fenced `svg` block is passed through verbatim; any other
fenced block is shown as escaped code. A machine without `mmdc`/`npx` cannot verify a Mermaid page:
`--check` skips it with a printed note, while a render fails loudly so no page ships without its map.

Usage:
    python3 scripts/render_proposal.py                 # render every page under proposals/
    python3 scripts/render_proposal.py --check         # exit 1 if an HTML file is stale or missing
    python3 scripts/render_proposal.py <page.md>       # render one page
"""

from __future__ import annotations

import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
while ROOT != ROOT.parent and not (ROOT / "SKILLS/research/SKILL.md").exists():
    ROOT = ROOT.parent
STATE = Path(os.environ.get("RESEARCH_STATE", str(ROOT / ".agent")))
PROPOSALS = STATE / "tester_harness/proposals"

FRONT_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
STYLE = """
:root{--bg:#12141a;--bg2:#191c24;--bg3:#20242e;--line:#2c3140;--txt:#e6e8ee;--mut:#9aa3b5;
--acc:#e0985a;--ok:#5fbf8f;--warn:#e0b45a;--bad:#e06c6c}
*{box-sizing:border-box}
body{font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif;max-width:1100px;margin:2rem auto;
padding:0 1.2rem;color:var(--txt);background:var(--bg)}
h1{font-size:1.5rem;margin:0 0 .2rem} .meta{color:var(--mut);font-size:.85rem;margin-bottom:1.4rem}
h2{font-size:1.05rem;margin:1.8rem 0 .5rem;border-bottom:1px solid var(--line);padding-bottom:.2rem}
a{color:#8fb6ff}
table{border-collapse:collapse;width:100%;font-size:.86rem;margin:.6rem 0}
th,td{border:1px solid var(--line);padding:.42rem .5rem;vertical-align:top;text-align:left}
th{background:var(--bg3);color:var(--mut);font-weight:600}
tr:nth-child(even) td{background:#161922}
code{background:var(--bg3);border:1px solid var(--line);border-radius:3px;padding:.05rem .25rem;
font-size:.85em}
pre{background:var(--bg3);border:1px solid var(--line);border-radius:6px;padding:.6rem .8rem;
overflow:auto}
pre code{background:none;border:0;padding:0}
.status-accepted{color:var(--ok);font-weight:600} .status-rejected{color:var(--bad);font-weight:600}
.status-parked{color:var(--warn);font-weight:600}
.decision{border-left:4px solid var(--acc);background:var(--bg2);padding:.7rem .9rem;margin:1rem 0}
figure{margin:14px 0}
svg{width:100%;height:auto;background:var(--bg2);border:1px solid var(--line);border-radius:8px}
figcaption{color:var(--mut);font-size:.78rem;margin-top:.35rem}
.box{fill:var(--bg3);stroke:var(--line);stroke-width:1.2}
.box-yes{fill:#173026;stroke:var(--ok);stroke-width:1.2}
.box-no{fill:#1d1f26;stroke:var(--line);stroke-width:1.2}
.box-dec{fill:#2a2318;stroke:var(--warn);stroke-width:1.2}
.lbl{fill:var(--txt);font:12.5px ui-sans-serif,system-ui,sans-serif}
.sub{fill:var(--mut);font:11.5px ui-sans-serif,system-ui,sans-serif}
.edge{stroke:#59627a;stroke-width:1.3;fill:none;marker-end:url(#arw)}
"""


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def inline(text: str) -> str:
    """Escape HTML, then keep `code` spans and **bold** — the only inline markup a proposal uses."""
    out = html.escape(text)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    return re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", out)


class MermaidUnavailable(RuntimeError):
    """mermaid-cli is not installed on this machine: a check skips, a render fails."""


class MermaidError(RuntimeError):
    """mermaid-cli ran and rejected the diagram: a defect in the page, never skipped."""


def _mermaid_cli() -> list[str]:
    mmdc = shutil.which("mmdc")
    if mmdc:
        return [mmdc]
    npx = shutil.which("npx")
    if npx:
        return [npx, "-y", "@mermaid-js/mermaid-cli@11"]
    raise MermaidUnavailable("mermaid-cli not found: install `mmdc` or make `npx` available")


def _puppeteer_config(folder: str) -> list[str]:
    """Use the caller's config, else the system Chrome with no sandbox (headless servers)."""
    given = os.environ.get("MERMAID_PUPPETEER_CONFIG")
    if given:
        return ["-p", given]
    chrome = next((p for p in ("/usr/bin/google-chrome", "/usr/bin/chromium",
                               "/usr/bin/chromium-browser") if os.path.exists(p)), "")
    if not chrome:
        return []
    path = os.path.join(folder, "puppeteer.json")
    Path(path).write_text(json.dumps({
        "executablePath": chrome,
        "args": ["--no-sandbox", "--disable-setuid-sandbox", "--disable-dev-shm-usage"],
    }) + "\n", encoding="utf-8")
    return ["-p", path]


def mermaid_svg(source: str) -> str:
    """Render a Mermaid block to inline SVG; deterministic for a pinned CLI version."""
    cli = _mermaid_cli()
    with tempfile.TemporaryDirectory() as folder:
        src = os.path.join(folder, "map.mmd")
        out = os.path.join(folder, "map.svg")
        Path(src).write_text(source.rstrip("\n") + "\n", encoding="utf-8")
        cmd = cli + ["-i", src, "-o", out, "-t", "dark", "-b", "transparent"]
        cmd += _puppeteer_config(folder)
        try:
            run = subprocess.run(cmd, capture_output=True, text=True, timeout=300, cwd=folder)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise MermaidUnavailable(f"mermaid-cli did not run: {exc}") from exc
        if run.returncode != 0 or not os.path.exists(out):
            detail = (run.stderr or run.stdout).strip().splitlines()
            raise MermaidError("mermaid-cli rejected the diagram: " + (detail[-1] if detail else "no output"))
        svg = Path(out).read_text(encoding="utf-8")
    svg = re.sub(r"^\s*<\?xml[^>]*\?>\s*", "", svg)
    return re.sub(r"^\s*<!DOCTYPE[^>]*>\s*", "", svg, flags=re.I)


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
    fence: list[str] = []
    fence_lang = ""
    fence_caption = ""
    in_fence = False
    in_list = False

    def flush_table() -> None:
        if table:
            body.append(render_table(table))
            table.clear()

    def flush_quote() -> None:
        if quote:
            body.append(f'<div class="decision">{inline(" ".join(quote))}</div>')
            quote.clear()

    def flush_fence() -> None:
        """A `mermaid` block renders to SVG, an `svg` block passes through, others show as code."""
        if fence:
            caption = f"<figcaption>{inline(fence_caption)}</figcaption>" if fence_caption else ""
            if fence_lang == "mermaid":
                body.append('<figure class="mermaid">\n' + mermaid_svg("\n".join(fence)) + "\n"
                            + caption + "</figure>")
            elif fence_lang == "svg":
                body.append("<figure>\n" + "\n".join(fence) + "\n" + caption + "</figure>")
            else:
                body.append("<pre><code>" + html.escape("\n".join(fence)) + "</code></pre>")
        fence.clear()

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            body.append("</ul>")
            in_list = False

    for raw in text.splitlines():
        line = raw.rstrip()
        if in_fence:
            if line.startswith("```"):
                flush_fence()
                in_fence = False
            else:
                fence.append(line)
            continue
        if line.startswith("```"):
            close_list()
            flush_table()
            flush_quote()
            fence_lang, _, fence_caption = line.strip("`").strip().partition(" ")
            fence_lang, fence_caption = fence_lang.strip(), fence_caption.strip()
            in_fence = True
            continue
        if line.startswith("|"):
            close_list()
            flush_quote()
            row = cells(line)
            if all(re.fullmatch(r":?-{3,}:?", c) for c in row):
                continue
            table.append(row)
            continue
        flush_table()
        if line.startswith("> "):
            close_list()
            quote.append(line[2:].strip())
            continue
        flush_quote()
        if not line or line.startswith("# "):
            continue
        if line.startswith("## "):
            close_list()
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
    flush_fence()
    close_list()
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
    skipped: list[str] = []
    for page in targets:
        html_path = page.with_suffix(".html")
        try:
            expected = render(page.read_text(encoding="utf-8"))
        except MermaidUnavailable as exc:
            if check:
                skipped.append(f"{page.name}: {exc}")
                continue
            print(f"FAIL {page.name}: {exc}")
            return 2
        except MermaidError as exc:
            print(f"FAIL {page.name}: {exc}")
            return 1
        if check:
            actual = html_path.read_text(encoding="utf-8") if html_path.exists() else ""
            if actual != expected:
                problems.append(f"stale {html_path.relative_to(ROOT)}")
            else:
                print(f"ok   {page.name}")
        else:
            html_path.write_text(expected, encoding="utf-8")
            print(f"rendered {html_path.relative_to(ROOT)}")
    for note in skipped:
        print(f"SKIP mermaid {note}")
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
