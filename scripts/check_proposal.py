#!/usr/bin/env python3
"""Check an A4 proposal or an explicit no-proposal decision.

Usage: python3 scripts/check_proposal.py <page.md>

From 2026-11-14, an A4 page has a structured value case on every row, and an explicit
`NO_PROPOSAL` decision is valid when its evidence and reopen condition are present. Proposal rows
compare a verifiable return and horizon with no change, and answer each of the battery's sixteen
`[MUST]` questions once with non-empty text. A no-proposal decision cites a locator in its evidence.
The checker reads the battery, so the expected ids have one home. This applies to any target; this
repository's own self-proposal pages are checked by `proposal_rows` in `eval_skill.py`.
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
VALUE_CONTRACT_FROM = "2026-11-14"
NO_PROPOSAL_REQUIRED = (
    "decision", "date", "target", "scope", "candidates_screened", "accepted_rows",
    "reason", "evidence", "reopen", "operator",
)
NO_PROPOSAL_HEADINGS = (
    "Scope", "Screened candidates", "Value gate", "Evidence", "Reopen condition",
)
VALUE_CASE_PARTS = ("baseline", "affected", "return vs no-change", "cost/risk", "net decision")
VALUE_RETURN_SIGNAL = re.compile(
    r"(?:\b(?:pass(?:es|ed)?|fail(?:s|ed|ure)?|reject(?:s|ed)?|detect(?:s|ed)?|"
    r"identify|catch(?:es|ing)?|prevent(?:s|ed)?|avoid(?:s|ed)?|reduce[sd]?|"
    r"remove[sd]?|zero|fewer|lower|higher|no longer|resolve[sd]?|recover(?:s|ed)?|"
    r"terminate[sd]?|complete[sd]?|block(?:s|ed)?|finish(?:es|ed)?|"
    r"ok|green|clear(?:s|ed)?|satisf(?:y|ies|ied)|meets?)\b"
    r"|\b\d+\s*/\s*\d+\b)",
    re.I,
)
VALUE_HORIZON_SIGNAL = re.compile(
    r"\b(?:within\s+\d+\s+(?:seconds?|minutes?|hours?|days?|weeks?|months?|years?)|"
    r"per\s+(?:run|release|deploy(?:ment)?|review|week|month|year)|"
    r"by\s+(?:the\s+)?(?:next\s+)?(?:release|deploy(?:ment)?|review|quarter)|"
    r"on\s+every\s+(?:run|release|request|transaction)|"
    r"immediate(?:ly)?|this\s+(?:run|release|cycle|round|pass))\b",
    re.I,
)
VALUE_PLACEHOLDERS = {
    "", "none", "unknown", "n/a", "na", "tbd", "todo", "better", "improved",
    "not measured", "not verified",
}
VALUE_LOCATOR = re.compile(
    r"`[^`]+`|S-\d{4}-\d{2}-\d{2}-\d{3}|\bp\.?\s*\d+|"
    r"\b(?:[A-Za-z0-9_.-]+/)+[A-Za-z0-9_.-]+(?::\d+(?:-\d+)?)?"
)
PROPOSAL_STATUSES = {"new", "carried", "expanded", "narrowed", "superseded", "parked",
                     "shipped"}
ACTIONABLE_STATUSES = {"new", "carried", "expanded", "narrowed"}

BASE_FIELDS = [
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
VALUE_FIELD = ("value case", r"value\s+case")


def proposal_date(text: str) -> str:
    match = re.search(r"(?mi)^date:\s*(\d{4}-\d{2}-\d{2})", "\n".join(text.splitlines()[:20]))
    return match.group(1) if match else ""


def no_proposal_errors(text: str) -> list[str]:
    front = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not front:
        return ["NO_PROPOSAL decision needs YAML front matter"]

    fields = {}
    for line in front.group(1).splitlines():
        match = re.match(r"^([a-z_]+):\s*(.*?)\s*$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip().strip("\"'")

    errors = []
    missing = [name for name in NO_PROPOSAL_REQUIRED if not fields.get(name)]
    if missing:
        errors.append(f"NO_PROPOSAL decision missing fields {missing}")
    if fields.get("decision") != "NO_PROPOSAL":
        errors.append("decision must be NO_PROPOSAL")
    if not DATE.search(front.group(1)):
        errors.append("NO_PROPOSAL header has no date: YYYY-MM-DD HH:MM")
    if fields.get("target", "").lower() in ("", "none", "pending", "—", "-"):
        errors.append("NO_PROPOSAL decision must identify its target")
    if not fields.get("candidates_screened", "").isdigit():
        errors.append("candidates_screened must be a non-negative integer")
    if fields.get("accepted_rows") != "0":
        errors.append("accepted_rows must be 0 for NO_PROPOSAL")
    for name in ("scope", "reason", "evidence", "reopen"):
        if fields.get(name, "").lower() in VALUE_PLACEHOLDERS:
            errors.append(f"NO_PROPOSAL decision has no substantive {name}")
    if not VALUE_LOCATOR.search(fields.get("evidence", "")):
        errors.append("NO_PROPOSAL evidence needs at least one artifact/source locator")
    body = text[front.end():]
    missing_heads = [
        heading for heading in NO_PROPOSAL_HEADINGS
        if not re.search(rf"(?m)^## {re.escape(heading)}\s*$", body)
    ]
    if missing_heads:
        errors.append(f"NO_PROPOSAL decision missing sections {missing_heads}")
    if re.search(r"(?m)^###\s+\S+.*[·|]", body):
        errors.append("NO_PROPOSAL decision must not contain proposal rows")
    return errors


def value_case_errors(block: str, rid: str) -> list[str]:
    match = re.search(
        r"(?ms)^-\s*\*\*value case\*\*:\s*(.*?)(?=^-\s*\*\*|^#### |^### |\Z)",
        block,
    )
    if not match:
        return [f"{rid}: missing structured value case"]

    parts = {}
    for item in match.group(1).replace("\n", " ").split(";"):
        if ":" not in item:
            continue
        name, value = item.split(":", 1)
        parts[name.strip().lower()] = value.strip().strip(".")

    errors = []
    missing = [name for name in VALUE_CASE_PARTS if not parts.get(name)]
    if missing:
        errors.append(f"{rid}: value case missing {missing}")
        return errors

    for name in VALUE_CASE_PARTS[:-1]:
        value = parts[name]
        words = re.findall(r"[A-Za-z0-9]+", value)
        if value.lower() in VALUE_PLACEHOLDERS or len(words) < 4:
            errors.append(f"{rid}: value case `{name}` is a placeholder or too vague")

    baseline = parts["baseline"]
    if not VALUE_LOCATOR.search(baseline):
        errors.append(
            f"{rid}: value case baseline needs an artifact/source locator to compare with no change"
        )
    value_return = parts["return vs no-change"]
    if value_return.lower() in VALUE_PLACEHOLDERS or not VALUE_RETURN_SIGNAL.search(value_return):
        errors.append(f"{rid}: value case return vs no-change needs a measurable or verifiable outcome")
    if not VALUE_HORIZON_SIGNAL.search(value_return):
        errors.append(f"{rid}: value case return vs no-change needs a verifiable horizon")

    decision = parts["net decision"].lower()
    if decision not in ("positive", "negative", "uncertain"):
        errors.append(f"{rid}: net decision must be positive|negative|uncertain")
    status = re.search(r"(?mi)^-\s*\*\*status\*\*:\s*([a-z-]+)", block)
    if status and status.group(1).lower() not in PROPOSAL_STATUSES:
        errors.append(f"{rid}: unknown proposal status {status.group(1)!r}")
    if status and status.group(1).lower() in ACTIONABLE_STATUSES and decision != "positive":
        errors.append(f"{rid}: active proposal row needs a positive net decision")
    return errors


def must_ids() -> list[int]:
    text = BATTERY.read_text(encoding="utf-8") if BATTERY.exists() else ""
    return [int(n) for n in re.findall(r"^(\d+)\.\s+\*\*\[MUST\]", text, re.M)]


def rows(text: str) -> list[str]:
    return re.split(r"(?m)^### ", text)[1:]


def row_id(block: str) -> str:
    head = block.splitlines()[0].strip() if block.splitlines() else "?"
    return head.split("·")[0].strip() or head


def must_answers(block: str) -> list[tuple[int, str]]:
    m = re.search(r"(?ms)^#### .*\[MUST\].*?(?=^#### |^### |^## |\Z)", block)
    if not m:
        return []
    answers = []
    for match in re.finditer(r"(?m)^-\s*Q(\d+)\b(.*)$", m.group(0)):
        answer = match.group(2).strip().lstrip(":").strip()
        answers.append((int(match.group(1)), answer))
    return answers


def check(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    no_proposal = re.search(r"(?mi)^decision:\s*NO_PROPOSAL\s*$", text[:2048])
    if no_proposal:
        return no_proposal_errors(text)

    errors: list[str] = []
    if not re.search(r"(?m)^operator:\s*\S", "\n".join(text.splitlines()[:20])):
        errors.append("header has no `operator:` line")
    if not DATE.search("\n".join(text.splitlines()[:20])):
        errors.append("header has no `date: YYYY-MM-DD HH:MM` line")
    strict_value = proposal_date(text) >= VALUE_CONTRACT_FROM

    want = set(must_ids())
    if len(want) != 16:
        errors.append(f"battery has {len(want)} [MUST] ids, expected 16")

    blocks = rows(text)
    if not blocks:
        errors.append("no rows (`### <id> · <title>`)")

    for block in blocks:
        rid = row_id(block)
        low = block.lower()
        fields = BASE_FIELDS + ([VALUE_FIELD] if strict_value else [])
        for label, pattern in fields:
            if not re.search(pattern, low):
                errors.append(f"{rid}: missing field `{label}`")
        if strict_value:
            errors.extend(value_case_errors(block, rid))
        answers = must_answers(block)
        answer_ids = [number for number, _ in answers]
        got = set(answer_ids)
        missing = sorted(want - got)
        extra = sorted(got - want)
        seen: set[int] = set()
        for number, answer in answers:
            if number in seen:
                errors.append(f"{rid}: duplicate Q{number} [MUST] answer")
            seen.add(number)
            if number in want and not re.search(r"[A-Za-z0-9]", answer):
                errors.append(f"{rid}: Q{number} [MUST] answer is empty")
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
