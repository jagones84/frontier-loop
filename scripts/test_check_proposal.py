#!/usr/bin/env python3
"""Tests for material-value and no-proposal decisions in A4."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from check_proposal import check, must_ids


def proposal_page(value_case: str = "", status: str = "new") -> str:
    fields = [
        ("status", status),
        ("subject", "`mini_agent/tools.py:shell`"),
        ("impact map", "`mini_agent/loop.py`, tests"),
        ("what / why", "Bound an observed unbounded command wait"),
        ("proof", "`tests/test_tools.py::test_shell_timeout`"),
        ("evidence level", "R1 -> R3"),
        ("success metric", "same test, 5/5 runs terminate within 30 seconds"),
        ("entropy ledger", "one timeout setting -> adds-low"),
        ("size / risk", "S; commands exceeding the bound may stop early"),
        ("depends / blocks", "none"),
        ("rollback", "revert the timeout wrapper"),
    ]
    if value_case:
        fields.insert(4, ("value case", value_case))
    body = (
        "Topic: Bound shell command execution\n"
        "Date: 2026-11-14 19:00\n"
        "Anchor: target/.agent/docs/research/anchor.md\n"
        "Target: target\n"
        "Plan: target/.agent/docs/plans/shell-timeout.md\n"
        "operator: pending\n\n"
        "### X-1 · Bound an observed unbounded command wait\n"
        + "".join(f"- **{name}**: {value}\n" for name, value in fields)
        + "\n#### X-1 — the sixteen [MUST] questions\n"
        + "".join(f"- Q{number} answered with located evidence\n" for number in must_ids())
    )
    return body


def no_proposal_page(
    accepted_rows: int = 0,
    include_reopen: bool = True,
    include_proposal_row: bool = False,
) -> str:
    reopen = "Reopen if a new requirement or measured failure appears." if include_reopen else ""
    row = "### I45-1 · Add an unneeded feature\n" if include_proposal_row else ""
    return (
        "---\n"
        "decision: NO_PROPOSAL\n"
        "date: 2026-11-14 19:00\n"
        "target: target\n"
        "scope: Read-only configuration validation; no feature request.\n"
        "candidates_screened: 0\n"
        f"accepted_rows: {accepted_rows}\n"
        "reason: No evidence-backed change has positive value over no change.\n"
        "evidence: `tests/test_config.py`, all supported cases pass.\n"
        f"reopen: {reopen}\n"
f"operator: none\n"
        "---\n\n"
        "# No-proposal decision\n\n"
        "## Scope\nThe existing configuration validator meets its stated requirements.\n\n"
        "## Screened candidates\nNo material gaps were found in the reviewed scope.\n\n"
        "## Value gate\nNo candidate has positive expected return over no change.\n\n"
        "## Evidence\n`tests/test_config.py` passes all supported cases.\n\n"
        "## Reopen condition\n"
        + reopen
        + "\n\n"
        + row
    )


class ProposalValueTests(unittest.TestCase):
    def check_text(self, text: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "proposal.md"
            page.write_text(text, encoding="utf-8")
            return check(page)

    def test_evidence_backed_value_case_passes(self) -> None:
        value = (
            "Baseline: observed indefinite shell wait at `mini_agent/tools.py:shell`; "
            "Affected: operators waiting on a stalled run; "
            "Return vs no-change: 5/5 timeout tests finish within 30 seconds instead of hanging; "
            "Cost/risk: one reversible timeout wrapper, lower cost than repeated stalled runs; "
            "Net decision: positive."
        )
        self.assertEqual(self.check_text(proposal_page(value)), [])

    def test_count_outcome_with_immediate_horizon_passes(self) -> None:
        value = (
            "baseline: 11/13 tests of the target's own acceptance suite fail, output preserved at "
            "`target/.agent/dev/proposal-value-gate/baseline-v66-suite.txt`; "
            "affected: every proposal page this target gates; "
            "return vs no-change: the suite reports OK 13/13 and the gate enforces the value case, "
            "horizon immediate (this run); "
            "cost/risk: `eval_skill.py:450-452` fixture must gain the field; net decision: positive"
        )
        self.assertEqual(self.check_text(proposal_page(value)), [])

    def test_template_style_outcome_without_literal_versus_passes(self) -> None:
        value = (
            "baseline: invalid input passes `tests/test_tools.py:10`; "
            "affected: callers relying on validated input; "
            "return vs no-change: 5/5 tests reject invalid input by next release; "
            "cost/risk: one local check to maintain; Net decision: positive."
        )
        self.assertEqual(self.check_text(proposal_page(value)), [])

    def test_accepted_row_without_value_case_fails(self) -> None:
        errors = self.check_text(proposal_page())
        self.assertTrue(any("value case" in error.lower() for error in errors), errors)

    def test_pre_v66_proposal_without_value_case_is_grandfathered(self) -> None:
        page = proposal_page().replace("Date: 2026-11-14", "Date: 2026-11-13")
        self.assertEqual(self.check_text(page), [])

    def test_generic_value_claim_without_baseline_or_return_fails(self) -> None:
        value = (
            "Baseline: none; Affected: everyone; Return vs no-change: better; "
            "Cost/risk: none; Net decision: positive."
        )
        errors = self.check_text(proposal_page(value))
        self.assertTrue(any("value case" in error.lower() for error in errors), errors)

    def test_unmeasurable_better_after_cleanup_claim_fails(self) -> None:
        value = (
            "Baseline: current behavior at `mini_agent/tools.py:shell`; "
            "Affected: operators using command execution; "
            "Return vs no-change: the system is better for everyone after cleanup; "
            "Cost/risk: one extra code path to maintain; Net decision: positive."
        )
        errors = self.check_text(proposal_page(value))
        self.assertTrue(any("return vs no-change" in error.lower() for error in errors), errors)

    def test_value_return_without_horizon_fails(self) -> None:
        value = (
            "Baseline: invalid input passes `tests/test_tools.py:10`; "
            "Affected: callers relying on validated input; "
            "Return vs no-change: 5/5 tests reject invalid input instead of accepting it; "
            "Cost/risk: one local check to maintain; Net decision: positive."
        )
        errors = self.check_text(proposal_page(value))
        self.assertTrue(any("horizon" in error.lower() for error in errors), errors)

    def test_vague_better_with_horizon_fails(self) -> None:
        value = (
            "Baseline: current behavior at `mini_agent/tools.py:shell`; "
            "Affected: operators waiting on command execution; "
            "Return vs no-change: the system is better within 30 days; "
            "Cost/risk: one extra code path to maintain; Net decision: positive."
        )
        errors = self.check_text(proposal_page(value))
        self.assertTrue(any("measurable" in error.lower() for error in errors), errors)

    def test_located_baseline_supplies_the_no_change_comparison(self) -> None:
        value = (
            "Baseline: invalid input passes `tests/test_tools.py:10`; "
            "Affected: callers relying on validated input; "
            "Return vs no-change: 5/5 tests reject invalid input within 30 seconds; "
            "Cost/risk: one local check to maintain; Net decision: positive."
        )
        self.assertEqual(self.check_text(proposal_page(value)), [])

    def test_value_case_baseline_without_locator_fails(self) -> None:
        value = (
            "Baseline: invalid input is currently accepted; "
            "Affected: callers relying on validated input; "
            "Return vs no-change: 5/5 tests reject invalid input within 30 seconds; "
            "Cost/risk: one local check to maintain; Net decision: positive."
        )
        errors = self.check_text(proposal_page(value))
        self.assertTrue(any("baseline" in error.lower() and "locator" in error.lower()
                            for error in errors), errors)

    def test_active_row_with_negative_net_value_fails(self) -> None:
        value = (
            "Baseline: observed indefinite wait at `mini_agent/tools.py:shell`; "
            "Affected: operators waiting on a stalled run; "
            "Return vs no-change: 5/5 tests terminate within 30 seconds instead of hanging; "
            "Cost/risk: one reversible timeout wrapper; Net decision: negative."
        )
        errors = self.check_text(proposal_page(value))
        self.assertTrue(any("positive net decision" in error.lower() for error in errors), errors)

    def test_empty_must_answer_fails(self) -> None:
        value = (
            "Baseline: observed indefinite wait at `mini_agent/tools.py:shell`; "
            "Affected: operators waiting on a stalled run; "
            "Return vs no-change: 5/5 timeout tests finish within 30 seconds instead of hanging; "
            "Cost/risk: one reversible timeout wrapper; Net decision: positive."
        )
        page = proposal_page(value).replace(
            "- Q7 answered with located evidence\n", "- Q7 \n")
        errors = self.check_text(page)
        self.assertTrue(any("q7" in error.lower() and "empty" in error.lower()
                            for error in errors), errors)

    def test_duplicate_must_answer_fails(self) -> None:
        value = (
            "Baseline: observed indefinite wait at `mini_agent/tools.py:shell`; "
            "Affected: operators waiting on a stalled run; "
            "Return vs no-change: 5/5 timeout tests finish within 30 seconds instead of hanging; "
            "Cost/risk: one reversible timeout wrapper; Net decision: positive."
        )
        page = proposal_page(value).replace(
            "- Q7 answered with located evidence\n",
            "- Q7 answered with located evidence\n- Q7 answered again\n")
        errors = self.check_text(page)
        self.assertTrue(any("q7" in error.lower() and "duplicate" in error.lower()
                            for error in errors), errors)

    def test_explicit_evidenced_no_proposal_passes(self) -> None:
        self.assertEqual(self.check_text(no_proposal_page()), [])

    def test_no_proposal_with_accepted_rows_fails(self) -> None:
        errors = self.check_text(no_proposal_page(accepted_rows=1))
        self.assertTrue(any("accepted" in error.lower() for error in errors), errors)

    def test_no_proposal_without_reopen_condition_fails(self) -> None:
        errors = self.check_text(no_proposal_page(include_reopen=False))
        self.assertTrue(any("reopen" in error.lower() for error in errors), errors)

    def test_no_proposal_evidence_requires_a_locator(self) -> None:
        page = no_proposal_page().replace(
            "evidence: `tests/test_config.py`, all supported cases pass.",
            "evidence: all supported cases pass.")
        errors = self.check_text(page)
        self.assertTrue(any("evidence" in error.lower() and "locator" in error.lower()
                            for error in errors), errors)

    def test_no_proposal_accepts_plain_file_path_as_locator(self) -> None:
        page = no_proposal_page().replace(
            "evidence: `tests/test_config.py`, all supported cases pass.",
            "evidence: tests/test_config.py:12, all supported cases pass.")
        self.assertEqual(self.check_text(page), [])

    def test_no_proposal_cannot_contain_a_proposal_row(self) -> None:
        errors = self.check_text(no_proposal_page(include_proposal_row=True))
        self.assertTrue(any("proposal rows" in error.lower() for error in errors), errors)


if __name__ == "__main__":
    unittest.main()
