#!/usr/bin/env python3
"""Check an A4 proposal page against the contract it claims to satisfy.

Usage: python3 scripts/check_proposal.py <page.md>

Exit 0 when the page has an `operator:` line, a `date: YYYY-MM-DD HH:MM` header, every row has the
twelve fields, and every row answers exactly the battery's sixteen `[MUST]` questions. The checker
reads the battery, so the expected ids have one home. It applies to an A4 page in any target; this repository's own
self-proposal pages are checked by `proposal_rows` in `eval_skill.py`.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
while ROOT != ROOT.parent and not (ROOT / "SKILLS/research/SKILL.md").exists():
    ROOT = ROOT.parent
BATTERY = ROOT / "SKILLS/research/references/battery.md"

DATE = re.compile(r"(?mi)^date:\s*\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}\b")

FIELDS = [
    ("status", r"status"),
    ("subject", r"subject"),
    ("impact map", r"impact map"),
    ("what / why", r"what\s*/\s*why"),
    ("proof", r"proof"),
    ("evidence level", r"evidence level"),
    ("success metric", r"success metric"),
    ("entropy ledger", r"entropy ledger"),
    ("size / risk", r"size\s*/\s*risk"),
    ("depends / blocks", r"depends\s*/\s*blocks"),
    ("rollback", r"rollback"),
]


def must_ids() -> list[int]:
    text = BATTERY.read_text(encoding="utf-8") if BATTERY.exists() else ""
    return [int(n) for n in re.findall(r"^(\d+)\.\s+\*\*\[MUST\]", text, re.M)]


def rows(text: str) -> list[str]:
    return re.split(r"(?m)^### ", text)[1:]


def row_id(block: str) -> str:
    head = block.splitlines()[0].strip() if block.splitlines() else "?"
    return head.split("·")[0].strip() or head


def answered(block: str) -> set[int]:
    m = re.search(r"(?ms)^#### .*\[MUST\].*?(?=^#### |^### |^## |\Z)", block)
    if not m:
        return set()
    return {int(n) for n in re.findall(r"(?m)^-\s*Q(\d+)", m.group(0))}


def check(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    if not re.search(r"(?m)^operator:\s*\S", "\n".join(text.splitlines()[:20])):
        errors.append("header has no `operator:` line")
    if not DATE.search("\n".join(text.splitlines()[:20])):
        errors.append("header has no `date: YYYY-MM-DD HH:MM` line")

    want = set(must_ids())
    if len(want) != 16:
        errors.append(f"battery has {len(want)} [MUST] ids, expected 16")

    blocks = rows(text)
    if not blocks:
        errors.append("no rows (`### <id> · <title>`)")

    for block in blocks:
        rid = row_id(block)
        low = block.lower()
        for label, pattern in FIELDS:
            if not re.search(pattern, low):
                errors.append(f"{rid}: missing field `{label}`")
        got = answered(block)
        missing = sorted(want - got)
        extra = sorted(got - want)
        if missing:
            errors.append(f"{rid}: missing Q{missing}")
        if extra:
            errors.append(f"{rid}: Q{extra} is not a [MUST] question")
    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__.strip().splitlines()[2])
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"FAIL {path}: not a file")
        return 2
    errors = check(path)
    if errors:
        print(f"FAIL {path}")
        for error in errors:
            print(f"  {error}")
        return 1
    print(f"PASS {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
