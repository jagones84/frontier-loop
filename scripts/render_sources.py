#!/usr/bin/env python3
"""Keep SOURCES.md self-sufficient: render the byte ledger into it.

`SOURCES.md` is the one document that must let someone rebuild this archive: the curated registry
(what each source means) plus this generated ledger (where every raw byte is, its hash, and the
recipe that recreates it). The ledger is delimited by markers and rewritten in place, so the file
stays hand-editable above and machine-exact below.

Usage:
    python3 scripts/render_sources.py            # rewrite the block
    python3 scripts/render_sources.py --check    # exit 1 if the block is stale (CI)
"""

from __future__ import annotations

import hashlib
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
REGISTRY = os.path.join(ROOT, "SOURCES.md")
MANIFEST = os.path.join(ROOT, "data", "MANIFEST.tsv")
TRANSCRIPTS = os.path.join(ROOT, "data", "_transcripts")
WEKNORA = os.path.join(ROOT, "data", "_kb", "weknora")

BEGIN = "<!-- BEGIN GENERATED: byte ledger (scripts/render_sources.py) -->"
END = "<!-- END GENERATED: byte ledger -->"

HEADER = (
    "## Byte ledger (generated — do not edit by hand)\n"
    "\n"
    "Every raw byte this archive holds, with the hash that proves it and the recipe that recreates\n"
    "it. Regenerate with `python3 scripts/render_sources.py`; CI fails if this block is stale.\n"
    "\n"
    "| local path(s) | bytes | sha256 (16) | canonical url / source | fetched | recipe |\n"
    "|---|---|---|---|---|---|\n"
)


def short_hash(path: str) -> str:
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


def ledger_rows() -> list[str]:
    rows: list[str] = []

    # 1. papers and web snapshots, from the generated manifest
    if os.path.isfile(MANIFEST):
        with open(MANIFEST, encoding="utf-8") as fh:
            next(fh, None)
            for line in fh:
                cells = line.rstrip("\n").split("\t")
                if len(cells) < 8:
                    continue
                ident, slug, filename, size, sha, url, fetched, leaf = cells[:8]
                base = f"data/{leaf}/sources"
                stem = os.path.splitext(filename)[0]
                if ident == "web":
                    files = f"`{base}/downloads/{filename}`"
                    txt = os.path.join(ROOT, base, "extractions", f"{stem}.txt")
                    if os.path.exists(txt):
                        files += f" + `{base}/extractions/{stem}.txt`"
                else:
                    files = f"`{base}/downloads/{filename}` + `{base}/extractions/{stem}.txt`"
                recipe = "`scripts/batches/` → `fetch_sources.sh`"
                rows.append(f"| {files} | {size} | `{sha}` | {url} | {fetched[:10]} | {recipe} |")

    # 2. transcript pointers: read the versioned index when it exists, so the ledger is identical on
    #    a machine that has not created the gitignored symlinks yet.
    index = os.path.join(TRANSCRIPTS, "_INDEX.tsv")
    if os.path.isfile(index):
        with open(index, encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("#") or not line.strip():
                    continue
                leaf, name, target = line.rstrip("\n").split("\t")
                video = name.rsplit("_", 1)[-1].replace(".txt", "")
                url = f"https://www.youtube.com/watch?v={video}" if len(video) == 11 else "—"
                rows.append(
                    f"| `data/_transcripts/{leaf}/{name}` → `{target}` | 0 (symlink) | — | "
                    f"{url} | — | `scripts/link_transcripts.py` (leaf `{leaf}`) |"
                )
    elif os.path.isdir(TRANSCRIPTS):
        for base, _dirs, files in os.walk(TRANSCRIPTS):
            for name in sorted(files):
                full = os.path.join(base, name)
                if not os.path.islink(full):
                    continue
                rel = os.path.relpath(full, ROOT)
                target = os.readlink(full)
                leaf = os.path.relpath(os.path.dirname(full), TRANSCRIPTS)
                video = name.rsplit("_", 1)[-1].replace(".txt", "")
                url = f"https://www.youtube.com/watch?v={video}" if len(video) == 11 else "—"
                rows.append(
                    f"| `{rel}` → `{target}` | 0 (symlink) | — | {url} | — | "
                    f"`scripts/link_transcripts.py` (leaf `{leaf}`) |"
                )

    # 3. knowledge-base mirrors: only the versioned index, the payload is gitignored
    if os.path.isdir(WEKNORA):
        for base, _dirs, files in os.walk(WEKNORA):
            for name in sorted(files):
                if not name.startswith("_INDEX"):
                    continue
                full = os.path.join(base, name)
                rel = os.path.relpath(full, ROOT)
                rows.append(
                    f"| `{rel}` | {os.path.getsize(full)} | `{short_hash(full)}` | "
                    f"WeKnora KB `{os.path.basename(base)}` | — | "
                    f"`scripts/weknora_export.py download` |"
                )

    return rows


def build_block() -> str:
    rows = ledger_rows()
    return f"{BEGIN}\n{HEADER}" + "\n".join(rows) + f"\n\n_{len(rows)} entries_\n{END}"


def main() -> int:
    check = "--check" in sys.argv
    with open(REGISTRY, encoding="utf-8") as fh:
        text = fh.read()
    block = build_block()

    if BEGIN in text and END in text:
        start = text.index(BEGIN)
        end = text.index(END) + len(END)
        current = text[start:end]
    else:
        current = ""
        start = end = len(text)

    if check:
        if current == block:
            print(f"PASS: byte ledger current ({len(ledger_rows())} entries)")
            return 0
        print("FAIL: byte ledger is stale — run python3 scripts/render_sources.py")
        return 1

    if current:
        text = text[:start] + block + text[end:]
    else:
        text = text.rstrip("\n") + "\n\n" + block + "\n"
    with open(REGISTRY, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"rendered entries={len(ledger_rows())} into {os.path.relpath(REGISTRY, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
