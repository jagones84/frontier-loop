#!/usr/bin/env python3
"""Enforce registry, paper-package and report contracts (storage §1.5–§1.7).

Checks, in this order:

1. Every `S-YYYY-MM-DD-NNN` key cited by a report under `data/**/reports/` exists in `SOURCES.md`.
2. Every local-copy path registered in `SOURCES.md` resolves on disk, except for rows whose
   status is `cited-only` (legacy citation, no local copy by definition).
3. Every registered key appears in exactly one registry row (no duplicate keys), and every source
   appears in exactly one row (no duplicate arXiv id, canonical URL or `urls/<stem>/` folder).
4. Every `acquired via` recipe exists, except a recipe under `SKILLS/<name>/` when `.gitignore`
   marks that skill machine-local: it is then a symlink to the checkout that owns it, so on a
   fresh clone the script is legitimately absent (counted, not failed). A misspelled skill name
   still fails.
5. A paper has a full PDF/Docling package or a complete, manifested HTML bundle. Pre-contract
   HTML-only rows are reported as legacy and are not treated as verified full-text packages.
6. Every report under `data/**/reports/` carries the six base front-matter fields, its date matches
   its filename, and its confidence is one of `high | medium | low | partial`.
7. Reports dated 2026-11-14 or later also require `target:`, a consistent anchor/target pair, and
   exactly 8–10 TL;DR bullets.

Exit code 0 and a `PASS` line on success, 1 with a per-problem list otherwise.
"""

from __future__ import annotations

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.paths import archive_root, repo_root  # noqa: E402

ROOT = archive_root()
REPO = repo_root()
REGISTRY = os.path.join(ROOT, "SOURCES.md")
DATA = os.path.join(ROOT, "data")
KEY_RE = re.compile(r"S-\d{4}-\d{2}-\d{2}-\d{3}")
RANGE_RE = re.compile(r"(S-\d{4}-\d{2}-\d{2}-)(\d{3})\s*…\s*(S-\d{4}-\d{2}-\d{2}-)(\d{3})")
PATH_RE = re.compile(r"`(data/[^`]+)`")
SHORTHAND_RE = re.compile(r"^(.*\.[A-Za-z0-9]+)/(\.[A-Za-z0-9]+)$")
ROW_RE = re.compile(r"^\|\s*(S-\d{4}-\d{2}-\d{2}-\d{3})\s*\|")
ARXIV_RE = re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", re.I)
REPORT_FM_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
REPORT_FIELDS = ("date", "topic", "question", "type", "sources", "confidence")
ALLOWED_CONFIDENCE = ("high", "medium", "low", "partial")
REPORT_SECTIONS = ("Scope", "Method", "TL;DR", "Findings", "Evidence table",
                   "Negative and contradicting evidence", "Open questions",
                   "Coverage and dedupe record")
# A report is English; the count is a stopword density, not a language guess.
NON_ENGLISH = re.compile(
    r"\b(il|lo|la|gli|le|che|non|per|con|una|del|della|dei|delle|sono|più|anche|questo|"
    r"questa|come|dove|senza|tra|fra)\b", re.I)
ABS_PATH = re.compile(r"(?:/home/|/Users/|[A-Z]:\\)\S+")
# From this date a report is held to the contract below; earlier ones predate it.
CONTRACT_FROM = "2026-11-11"
FRONT_MATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
MACHINE_LOCAL_SKILL_RE = re.compile(r"^/SKILLS/([A-Za-z0-9._-]+)/?$", re.M)
PAPER_HTML_CONTRACT_FROM = "2026-11-13"
REPORT_VALUE_CONTRACT_FROM = "2026-11-14"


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


def machine_local_skills() -> set[str]:
    """Skill names `.gitignore` declares machine-local (symlinks to the checkout that owns them)."""
    try:
        with open(os.path.join(REPO, ".gitignore"), encoding="utf-8") as fh:
            return set(MACHINE_LOCAL_SKILL_RE.findall(fh.read()))
    except OSError:
        return set()


def machine_local_recipe(target: str, unowned: set[str]) -> bool:
    """True when an `acquired via` path is expected to be absent on a fresh clone.

    Only a recipe naming a skill `.gitignore` marks machine-local qualifies: those are symlinks to
    the checkout that owns them, so the file cannot exist on a clean clone. A misspelled skill name,
    or a recipe inside a skill owned here, still fails.
    """
    parts = target.split("/")
    return len(parts) >= 2 and parts[0] == "SKILLS" and parts[1] in unowned


def paper_package_problem(root: str, key: str, row: dict[str, str]) -> tuple[str, bool]:
    """Check a paper's full reading package; return (problem, legacy_html_unverified)."""
    if row.get("type") != "paper":
        return "", False

    paths = expand_local_cells(row.get("local copy", ""))
    pdfs = [p for p in paths if p.lower().endswith(".pdf")]
    htmls = [p for p in paths if p.lower().endswith((".html", ".htm"))]
    if len(pdfs) > 1 or len(htmls) > 1 or (pdfs and htmls):
        return "paper local copy must identify one PDF package or one HTML package", False

    if pdfs:
        pdf = os.path.join(root, pdfs[0])
        if not os.path.isfile(pdf):
            return "", False
        with open(pdf, "rb") as fh:
            if fh.read(5) != b"%PDF-":
                return f"paper source is not a valid PDF: {pdfs[0]}", False
        stem = os.path.splitext(pdf)[0]
        text_path = stem + ".txt"
        if not os.path.isfile(text_path) or os.path.getsize(text_path) == 0:
            return f"paper PDF lacks non-empty text companion: {os.path.relpath(text_path, root)}", False
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from backfill_docling import problem as docling_problem  # noqa: E402

        reason = docling_problem(os.path.dirname(pdf), pdf)
        if reason:
            return f"paper PDF package incomplete: {reason}", False
        return "", False

    if not htmls:
        return "paper requires a PDF package or a complete full-text HTML package", False

    # Pre-contract HTML records are surfaced for audit without retroactively blocking this gate.
    key_date = key[2:12] if KEY_RE.fullmatch(key) else ""
    if key_date < PAPER_HTML_CONTRACT_FROM:
        return "", True

    html_rel = htmls[0]
    html_path = os.path.join(root, html_rel)
    folder = os.path.dirname(html_path)
    stem = os.path.splitext(os.path.basename(html_rel))[0]
    text_rel = os.path.join(os.path.dirname(html_rel), stem + ".txt")
    manifest_rel = os.path.join(os.path.dirname(html_rel), "paper-html.json")
    manifest_path = os.path.join(root, manifest_rel)
    required_paths = {html_rel, text_rel, manifest_rel}
    if not required_paths.issubset(set(paths)):
        return "paper HTML local copy must list its HTML, text companion and paper-html.json", False
    if not os.path.isfile(text_rel if os.path.isabs(text_rel) else os.path.join(root, text_rel)):
        return f"paper HTML lacks text companion: {text_rel}", False
    if os.path.getsize(os.path.join(root, text_rel)) == 0:
        return f"paper HTML has empty text companion: {text_rel}", False
    if not os.path.isfile(manifest_path):
        return f"paper HTML is not a complete bundle: missing {manifest_rel}", False
    try:
        with open(manifest_path, encoding="utf-8") as fh:
            manifest = json.load(fh)
    except (OSError, ValueError) as exc:
        return f"paper HTML manifest is unreadable: {exc}", False

    if manifest.get("format") != "paper-html/1":
        return "paper HTML manifest must use format paper-html/1", False
    if manifest.get("canonical_url") != row.get("canonical url"):
        return "paper HTML manifest canonical_url does not match SOURCES.md", False
    if manifest.get("full_text_html") != os.path.basename(html_rel):
        return "paper HTML manifest does not identify the registered full-text HTML", False
    if manifest.get("text_copy") != os.path.basename(text_rel):
        return "paper HTML manifest does not identify the text companion", False

    coverage = manifest.get("coverage")
    if not isinstance(coverage, dict) or coverage.get("full_text") != "complete":
        return "paper HTML manifest must attest coverage.full_text=complete", False
    for kind in ("figures", "tables"):
        if coverage.get(kind) not in {"complete", "none"}:
            return f"paper HTML manifest must attest coverage.{kind}=complete|none", False

    assets = manifest.get("assets")
    if not isinstance(assets, list):
        return "paper HTML manifest assets must be a list", False
    seen = {"figure": 0, "table": 0}
    for asset in assets:
        if not isinstance(asset, dict):
            return "paper HTML manifest contains a malformed asset", False
        kind = asset.get("kind")
        locator, url, asset_rel = asset.get("locator"), asset.get("url"), asset.get("path")
        if kind not in seen or not all(isinstance(v, str) and v.strip()
                                       for v in (locator, url, asset_rel)):
            return "paper HTML assets require kind, locator, source URL and local path", False
        asset_path = os.path.realpath(os.path.join(folder, asset_rel))
        if os.path.commonpath([os.path.realpath(folder), asset_path]) != os.path.realpath(folder):
            return f"paper HTML asset path escapes its source folder: {asset_rel}", False
        if not url.startswith(("http://", "https://")):
            return f"paper HTML asset has an invalid source URL: {url}", False
        if not os.path.isfile(asset_path) or os.path.getsize(asset_path) == 0:
            return f"paper HTML asset is missing or empty: {asset_rel}", False
        seen[kind] += 1

    for kind, count in seen.items():
        state = coverage[f"{kind}s"]
        if (state == "none" and count) or (state == "complete" and not count):
            return f"paper HTML {kind} inventory disagrees with coverage.{kind}s={state}", False
    return "", False


def main() -> int:
    if not os.path.isfile(REGISTRY):
        # A clone starts without a registry. A populated archive that lost it is a failure: the
        # manifest proves bytes exist, and no row can be checked without the registry.
        if os.path.isfile(os.path.join(ROOT, "data/MANIFEST.tsv")):
            print("FAIL: SOURCES.md is missing but data/MANIFEST.tsv exists — the registry is required")
            return 1
        print("PASS: registry skipped (no SOURCES.md — the registry is local content)")
        return 0

    rows = registry_rows()
    problems: list[str] = []

    # 1. duplicate keys are impossible in a dict; detect them by re-counting.
    with open(REGISTRY, encoding="utf-8") as fh:
        seen = [m.group(1) for m in (ROW_RE.match(line) for line in fh) if m]
    duplicates = sorted({k for k in seen if seen.count(k) > 1})
    problems.extend(f"duplicate registry key: {k}" for k in duplicates)

    # 1b. one row per source: the same paper under two slugs is a defect even when both rows pass.
    # Dedupe on the arXiv id first (abs and pdf of one id are one source), then on the canonical URL,
    # then on the source folder: a second row pointing at the same `urls/<stem>/` is the same bytes.
    by_id: dict[str, str] = {}
    by_url: dict[str, str] = {}
    by_dir: dict[str, str] = {}
    for key, row in rows.items():
        url = row.get("canonical url", "").strip()
        match = ARXIV_RE.search(url)
        if match:
            if match.group(1) in by_id:
                problems.append(f"{key}: duplicate arXiv id {match.group(1)} (also {by_id[match.group(1)]})")
            else:
                by_id[match.group(1)] = key
        normal = url.lower()
        normal = re.sub(r"^https?://(www\.)?", "", normal).rstrip("/")
        if normal:
            if normal in by_url:
                problems.append(f"{key}: duplicate canonical url (also {by_url[normal]})")
            else:
                by_url[normal] = key
        for rel in expand_local_cells(row.get("local copy", "")):
            marker = "/sources/urls/"
            if marker in rel:
                folder = rel.split(marker, 1)[0] + marker + rel.split(marker, 1)[1].split("/", 1)[0]
                if folder in by_dir:
                    problems.append(f"{key}: second row for source folder {folder} (also {by_dir[folder]})")
                else:
                    by_dir[folder] = key
                break

    # 1c. every report carries the contract front matter, and its date matches the filename.
    # The shipped example under template/ obeys the same contract: a clone copies it verbatim.
    reports_checked = 0
    tldr_bullets = 0
    report_paths = []
    for data_root in (DATA, os.path.join(ROOT, "template", "data-example", "data")):
        for base, _dirs, files in os.walk(data_root):
            if not base.endswith(os.sep + "reports"):
                continue
            for name in sorted(files):
                if name.endswith(".md") and not name.endswith(("_index.md", "_scope.md")):
                    report_paths.append(os.path.join(base, name))
    for path in sorted(report_paths):
        name = os.path.basename(path)
        reports_checked += 1
        rel = os.path.relpath(path, ROOT)
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        match = REPORT_FM_RE.match(text)
        if not match:
            problems.append(f"{rel}: no front matter")
            continue
        fm = match.group(1)
        date = re.search(r"^date:\s*(\S+)", fm, re.M)
        required_fields = REPORT_FIELDS
        if date and date.group(1) >= REPORT_VALUE_CONTRACT_FROM:
            required_fields = (*REPORT_FIELDS, "target")
        missing = [f for f in required_fields if not re.search(rf"^{f}:", fm, re.M)]
        if missing:
            problems.append(f"{rel}: missing front matter {missing}")
        if date and not name.startswith(date.group(1)):
            problems.append(f"{rel}: date {date.group(1)} does not match the filename")
        conf = re.search(r"^confidence:\s*(\S+)", fm, re.M)
        if conf and conf.group(1).lower().rstrip("—-") not in ALLOWED_CONFIDENCE:
            problems.append(f"{rel}: confidence {conf.group(1)!r} is not high|medium|low|partial")
        # File pointers resolve from the archive root or the workspace beside it. `target` names a
        # project and may be descriptive text, so only these three fields resolve as files.
        if date and date.group(1) >= CONTRACT_FROM:
            for field in ("anchor", "proposal", "closure"):
                pointer = re.search(rf"^{field}:\s*(.+?)\s*$", fm, re.M)
                if not pointer:
                    continue
                value = pointer.group(1).strip().strip("\"'")
                if value.lower() in ("none", "pending", "—", "-", ""):
                    continue
                bases = (ROOT, os.path.dirname(ROOT))
                if not any(os.path.exists(os.path.join(base, value)) for base in bases):
                    problems.append(f"{rel}: {field} points at a file that does not exist: {value}")
            if date.group(1) >= REPORT_VALUE_CONTRACT_FROM:
                anchor = re.search(r"^anchor:\s*(.+?)\s*$", fm, re.M)
                target = re.search(r"^target:\s*(.+?)\s*$", fm, re.M)
                none_values = ("none", "pending", "—", "-", "")
                anchor_none = not anchor or anchor.group(1).strip().strip("\"'").lower() in none_values
                target_none = not target or target.group(1).strip().strip("\"'").lower() in none_values
                if anchor_none != target_none:
                    problems.append(f"{rel}: anchor and target must both be `none` or both name the artifact")
            body = text[match.end():]
            heads = [re.search(rf"^## {re.escape(s)}\s*$", body, re.M) for s in REPORT_SECTIONS]
            missing = [s for s, h in zip(REPORT_SECTIONS, heads) if h is None]
            if missing:
                problems.append(f"{rel}: missing sections {missing}")
            elif [h.start() for h in heads] != sorted(h.start() for h in heads):
                problems.append(f"{rel}: sections out of contract order")
            words = len(re.findall(r"[A-Za-zÀ-ù]+", body))
            foreign = len(NON_ENGLISH.findall(body))
            if words and foreign >= 20 and foreign / words > 0.03:
                problems.append(f"{rel}: {foreign}/{words} function words are not English "
                                f"(a report is English, always)")
            if ABS_PATH.search(text):
                problems.append(f"{rel}: absolute local path (front matter and body are portable)")
            tldr = re.search(r"^## TL;DR\s*$(.*?)^## ", body, re.M | re.S)
            if tldr:
                bullets, cur = [], ""
                for line in tldr.group(1).splitlines():
                    if line.startswith("- "):
                        if cur:
                            bullets.append(cur)
                        cur = line[2:]
                    elif cur and line.strip():
                        cur += " " + line.strip()
                    elif cur:
                        bullets.append(cur)
                        cur = ""
                if cur:
                    bullets.append(cur)
                tldr_bullets += len(bullets)
                if (date and date.group(1) >= REPORT_VALUE_CONTRACT_FROM
                        and not 8 <= len(bullets) <= 10):
                    problems.append(f"{rel}: TL;DR has {len(bullets)} bullets; expected 8-10")
                bare = [b for b in bullets
                        if not KEY_RE.search(b) and not re.search(r"`[^`]+`", b)]
                if bare:
                    problems.append(f"{rel}: {len(bare)} TL;DR bullet(s) carry no key and no locator")

    # 2. every registered local copy exists.
    # The payload under `sources/urls/` is gitignored and rebuildable from the batches, so absence
    # on a fresh clone is expected; a *dangling* symlink is still a failure.
    checked_paths = 0
    absent_payload = 0
    absent_recipes = 0
    legacy_paper_html: list[str] = []
    # The manifest exists only where bytes were fetched: on a clone without payload, a missing
    # source path is counted; on a populated archive, it is a missing local copy and fails.
    payload_expected = os.path.isfile(os.path.join(ROOT, "data/MANIFEST.tsv"))
    unowned = machine_local_skills()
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
                if machine_local_recipe(target, unowned):
                    absent_recipes += 1
                else:
                    problems.append(f"{key}: acquired via missing file: {target}")
        paths = expand_local_cells(row.get("local copy", ""))
        if not paths and row.get("status") != "cited-only":
            problems.append(f"{key}: no `local copy` path (a row without one is incomplete)")
        for rel in paths:
            checked_paths += 1
            full = os.path.join(ROOT, rel)
            if os.path.exists(full):
                continue
            if os.path.islink(full):
                problems.append(f"{key}: dangling symlink: {rel}")
                continue
            if rel.startswith("data/_transcripts/"):
                problems.append(f"{key}: local copy points at the removed transcript tree: {rel}")
                continue
            if "/sources/urls/" in rel and os.path.basename(rel) != "url.txt":
                if payload_expected:
                    problems.append(f"{key}: local copy missing from a populated archive: {rel}")
                else:
                    absent_payload += 1
                continue
            problems.append(f"{key}: local copy missing: {rel}")

        if payload_expected:
            package_problem, legacy_html = paper_package_problem(ROOT, key, row)
            if package_problem:
                problems.append(f"{key}: {package_problem}")
            if legacy_html:
                legacy_paper_html.append(key)

        # A paper is dated. Without `published:` in the structural copy the freshness window cannot
        # be applied (storage §1.2 and §1.7), so a registered PDF without it is an incomplete row.
        # On a fresh clone the payload is absent and counted, never failed.
        for rel in expand_local_cells(row.get("local copy", "")):
            if not rel.endswith(".pdf") or not os.path.exists(os.path.join(ROOT, rel)):
                continue
            md_rel = rel[:-4] + ".md"
            md_full = os.path.join(ROOT, md_rel)
            if not os.path.exists(md_full):
                problems.append(f"{key}: no structural copy for {rel} (expected {md_rel})")
                continue
            with open(md_full, encoding="utf-8", errors="replace") as fh:
                front = FRONT_MATTER_RE.match(fh.read(4096))
            if not front or "published:" not in front.group(1):
                problems.append(f"{key}: {md_rel} has no published date")

    # 3. every key cited by a report exists in the registry
    reports = 0
    cited = 0
    for base, dirs, files in os.walk(DATA):
        dirs[:] = [d for d in dirs if not d.startswith("_")]
        if os.path.basename(base) != "reports":
            continue
        for name in files:
            if not name.endswith(".md") or name.endswith(("_index.md", "_scope.md")):
                continue
            reports += 1
            path = os.path.join(base, name)
            with open(path, encoding="utf-8", errors="replace") as fh:
                keys = cited_keys(fh.read())
            cited += len(keys)
            rel = os.path.relpath(path, ROOT)
            for key in sorted(keys - rows.keys()):
                problems.append(f"{rel}: cites unknown key {key}")

    print(f"registry_rows={len(rows)} local_paths_checked={checked_paths} "
          f"legacy_paper_html_unverified={len(legacy_paper_html)}")
    for key in legacy_paper_html:
        print(f"LEGACY_UNVERIFIED {key}: HTML-only paper predates the full-text bundle contract")
    print(f"reports_scanned={reports} contract_checked={reports_checked} tldr_bullets={tldr_bullets} "
          f"key_citations={cited} payload_paths_absent={absent_payload} recipe_paths_absent={absent_recipes}")

    if problems:
        print("== problems ==")
        for problem in problems:
            print(f"FAIL: {problem}")
        return 1

    print("PASS: registry, local copies and citations are consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
