#!/usr/bin/env python3
"""Structural enrichment of one source PDF: markdown + figures + table fragments (docling).

For a source folder `data/<domain>/<leaf>/sources/urls/<stem>/` this writes

    <stem>.md            headings, paragraphs, real tables as Markdown (figures referenced)
    images/pNNN_KK.png   each figure, page-numbered
    tables/pNNN_tKK.md   each table as its own Markdown fragment, page-numbered
    index.json           machine-readable inventory: pages, headings, tables, figures, hashes

All of it is derived payload (gitignored), like `<stem>.txt`: the PDF and `url.txt` stay the
primary artifacts and everything here can be regenerated.

`pdftotext` (`<stem>.txt`) is the prose reading copy. This structural copy is part of storage, not
an optional extra (storage §1.2): it is what keeps a table, a figure or an equation from disappearing
in plain text. `--pages` is for a narrow re-read, not for a stored article. `index.json` is what
makes retrieval cheap: an agent can decide which page to open without reading the paper.

Formulas: `--formulas` enables docling's formula enrichment, which emits LaTeX in `$$…$$`.
It is a model, not a parser — it garbles dense notation, so every equation you quote must be
re-read on the PDF page. Without the flag each equation is a `<!-- formula-not-decoded -->`
placeholder, which is honest.

Usage:
    python3 scripts/pdf_to_md.py <source-folder-or-pdf> [--formulas] [--pages 1-6]
                                  [--images-scale 1.5]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys

IMAGE_LINK = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def target_paths(source: str) -> tuple[str, str]:
    path = os.path.abspath(source)
    folder = path if os.path.isdir(path) else os.path.dirname(path)
    if os.path.isdir(path):
        pdfs = sorted(name for name in os.listdir(path) if name.endswith(".pdf"))
        if len(pdfs) != 1:
            raise SystemExit(f"FAIL: {path} must hold exactly one .pdf (found {len(pdfs)})")
        path = os.path.join(path, pdfs[0])
    return path, folder


def parse_pages(text: str):
    if not text:
        return None
    try:
        first, last = text.split("-", 1)
        return (int(first), int(last))
    except ValueError as exc:
        raise SystemExit(f"FAIL: --pages expects FIRST-LAST, got {text!r}") from exc


def page_of(item) -> int:
    prov = getattr(item, "prov", None) or []
    return prov[0].page_no if prov else 0


def sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", help="source folder or PDF path")
    parser.add_argument("--formulas", action="store_true", help="enable LaTeX formula enrichment")
    parser.add_argument("--pages", default="", help="page range, e.g. 1-6")
    parser.add_argument("--images-scale", type=float, default=1.5)
    args = parser.parse_args()

    pdf, folder = target_paths(args.source)
    if not pdf.endswith(".pdf") or not os.path.isfile(pdf):
        print(f"FAIL: not a PDF: {pdf}")
        return 1
    stem = os.path.splitext(os.path.basename(pdf))[0]
    md_path = os.path.join(folder, f"{stem}.md")
    images_dir = os.path.join(folder, "images")
    tables_dir = os.path.join(folder, "tables")
    tmp_dir = os.path.join(folder, f".{stem}.tmp")
    index_path = os.path.join(folder, "index.json")

    from pathlib import Path

    from docling_core.types.doc import ImageRefMode

    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import PdfPipelineOptions
    from docling.document_converter import DocumentConverter, PdfFormatOption

    options = PdfPipelineOptions()
    options.do_table_structure = True
    options.do_formula_enrichment = args.formulas
    options.images_scale = args.images_scale
    options.generate_picture_images = True
    converter = DocumentConverter(
        format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=options)}
    )

    pages = parse_pages(args.pages)
    result = converter.convert(pdf, page_range=pages) if pages else converter.convert(pdf)
    doc = result.document

    if os.path.isdir(tmp_dir):
        shutil.rmtree(tmp_dir)
    os.makedirs(tmp_dir, exist_ok=True)
    doc.save_as_markdown(Path(md_path), image_mode=ImageRefMode.REFERENCED,
                         artifacts_dir=Path(tmp_dir))

    # Figures: docling writes hash-named PNGs in document order; rename them by page.
    if os.path.isdir(images_dir):
        shutil.rmtree(images_dir)
    os.makedirs(images_dir, exist_ok=True)
    artifacts = sorted(name for name in os.listdir(tmp_dir) if name.endswith(".png"))
    figures = []
    rename: dict[str, str | None] = {}
    seen: set[str] = set()
    kept = 0
    for position, name in enumerate(artifacts, 1):
        picture = doc.pictures[position - 1] if position - 1 < len(doc.pictures) else None
        page = page_of(picture) if picture is not None else 0
        digest = hashlib.sha256(open(os.path.join(tmp_dir, name), "rb").read()).hexdigest()
        if digest in seen:
            rename[name] = None
            os.remove(os.path.join(tmp_dir, name))
            continue
        seen.add(digest)
        kept += 1
        new_name = f"p{page:03d}_{kept:02d}.png"
        shutil.move(os.path.join(tmp_dir, name), os.path.join(images_dir, new_name))
        rename[name] = new_name
        figures.append({"page": page, "path": f"images/{new_name}"})
    shutil.rmtree(tmp_dir, ignore_errors=True)

    markdown = open(md_path, encoding="utf-8").read()
    if rename:
        def replace(match: re.Match[str]) -> str:
            target = match.group(1)
            name = os.path.basename(target)
            if name not in rename:
                return match.group(0)
            new_name = rename[name]
            return f"![figure](images/{new_name})" if new_name else ""

        markdown = IMAGE_LINK.sub(replace, markdown)
        with open(md_path, "w", encoding="utf-8") as fh:
            fh.write(markdown)

    # Tables: one fragment per table, page-numbered, plus the inline copy in the Markdown.
    if os.path.isdir(tables_dir):
        shutil.rmtree(tables_dir)
    tables = []
    for position, table in enumerate(doc.tables, 1):
        page = page_of(table)
        name = f"p{page:03d}_t{position:02d}.md"
        os.makedirs(tables_dir, exist_ok=True)
        try:
            fragment = table.export_to_markdown(doc=doc)
        except Exception as exc:  # noqa: BLE001 - a broken table is a finding, not a crash
            fragment = f"<!-- table export failed: {exc} -->\n"
        with open(os.path.join(tables_dir, name), "w", encoding="utf-8") as fh:
            fh.write(fragment)
        rows = getattr(getattr(table, "data", None), "num_rows", None)
        cols = getattr(getattr(table, "data", None), "num_cols", None)
        tables.append({"page": page, "rows": rows, "cols": cols, "path": f"tables/{name}"})

    outline = []
    for item in doc.iterate_items():
        if item[0].__class__.__name__ == "SectionHeaderItem":
            outline.append({"page": page_of(item[0]), "text": item[0].text})

    index = {
        "source": os.path.basename(pdf),
        "sha256": sha256(pdf),
        "pages": len(doc.pages),
        "markdown": os.path.basename(md_path),
        "prose": os.path.basename(pdf)[:-4] + ".txt",
        "figures": figures,
        "tables": tables,
        "outline": outline,
        "extractor": {
            "tool": "docling",
            "formulas": bool(args.formulas),
            "images_scale": args.images_scale,
            "page_range": args.pages or "all",
        },
    }
    with open(index_path, "w", encoding="utf-8") as fh:
        json.dump(index, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    # A whole-document copy is stored in the archive Markdown format (storage §1.2); a --pages run is
    # a reading aid, so it stays as docling wrote it.
    if pages is None:
        from md_format import normalize as normalize_markdown

        normalize_markdown(folder)
        markdown = open(md_path, encoding="utf-8").read()

    print(f"md={md_path} bytes={len(markdown)}")
    print(f"figures={len(figures)} tables={len(tables)} pages={index['pages']} index={index_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
