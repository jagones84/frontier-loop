#!/usr/bin/env python3
"""Regression tests for source-completeness checks."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CHECKER = REPO / "scripts" / "check_sources.py"


class PaperHtmlCompletenessTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "data" / "Medical" / "Test" / "sources" / "urls" / "2026-11-13_paper"
        self.source.mkdir(parents=True)
        (self.root / "data" / "MANIFEST.tsv").write_text("source\n", encoding="utf-8")
        batch = self.root / "scripts" / "batches" / "2026-11-13_test.txt"
        batch.parent.mkdir(parents=True)
        batch.write_text(
            "web paper https://publisher.example/article Medical/Test\n",
            encoding="utf-8",
        )
        (self.source / "url.txt").write_text(
            "canonical_url: https://publisher.example/article\n",
            encoding="utf-8",
        )
        self.html = self.source / "2026-11-13_paper.html"
        self.html.write_text("<html><body>Full article</body></html>\n", encoding="utf-8")
        self.text = self.source / "2026-11-13_paper.txt"
        self.text.write_text("Full article\n", encoding="utf-8")
        self.manifest = self.source / "paper-html.json"
        self.registry = self.root / "SOURCES.md"

    def tearDown(self) -> None:
        self.temp.cleanup()

    def write_registry(self, local_copy: str, key: str = "S-2026-11-13-001") -> None:
        stored_date = key[2:12]
        self.registry.write_text(
            "# Registry\n\n"
            "| key | type | source | canonical url | local copy | acquired via | used by | status |\n"
            "| --- | --- | --- | --- | --- | --- | --- | --- |\n"
            f"| {key} | paper | Test article | https://publisher.example/article | "
            f"{local_copy} | scripts/batches/2026-11-13_test.txt | stored {stored_date} | verified |\n",
            encoding="utf-8",
        )

    def write_report(
        self,
        *,
        date: str = "2026-11-14",
        include_target: bool = True,
        tldr_bullets: int = 8,
        anchor: str = "none",
    ) -> Path:
        self.manifest.write_text(
            json.dumps(
                {
                    "format": "paper-html/1",
                    "canonical_url": "https://publisher.example/article",
                    "full_text_html": self.html.name,
                    "text_copy": self.text.name,
                    "coverage": {
                        "full_text": "complete",
                        "figures": "none",
                        "tables": "none",
                    },
                    "assets": [],
                }
            ),
            encoding="utf-8",
        )
        self.write_registry(
            f"`{self.html.relative_to(self.root)}` + `{self.text.relative_to(self.root)}` "
            f"+ `{self.manifest.relative_to(self.root)}`"
        )
        if anchor.lower() not in ("none", "pending", "—", "-", ""):
            anchor_path = self.root / anchor
            anchor_path.parent.mkdir(parents=True, exist_ok=True)
            anchor_path.write_text("# Anchor\n", encoding="utf-8")
        report_dir = self.root / "data" / "Medical" / "Test" / "reports"
        report_dir.mkdir(parents=True, exist_ok=True)
        fields = [
            "---",
            f"date: {date}",
            "topic: Medical/Test",
            "question: What does the registered paper report?",
            "type: deep-dive",
            "sources: [S-2026-11-13-001]",
            "confidence: high",
            "supersedes: none",
            f"anchor: {anchor}",
        ]
        if include_target:
            fields.append("target: none")
        fields.extend(["proposal: none", "closure: none", "---", ""])
        sections = [
            "## Scope\nOne registered paper and no external sources.",
            "## Method\nThe local source was read and deduplicated.",
            "## TL;DR\n" + "\n".join(
                f"- Claim {number} [S-2026-11-13-001, p. 1]."
                for number in range(1, tldr_bullets + 1)
            ),
            "## Findings\nThe source describes its method.",
            "## Evidence table\n| key | contribution | metric |\n| --- | --- | --- |\n"
            "| S-2026-11-13-001 | method | n/a |",
            "## Negative and contradicting evidence\nNo contradiction was found in the local source.",
            "## Open questions\nExternal corroboration remains out of scope.",
            "## Coverage and dedupe record\nReused: S-2026-11-13-001. KB mirror: not requested.",
        ]
        path = report_dir / f"{date}_contract.md"
        path.write_text("\n".join(fields + sections) + "\n", encoding="utf-8")
        return path

    def run_checker(self) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        env["ARCHIVE_ROOT"] = str(self.root)
        return subprocess.run(
            [sys.executable, str(CHECKER)],
            cwd=REPO,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_html_only_paper_fails(self) -> None:
        self.write_registry(f"`{self.html.relative_to(self.root)}`")

        result = self.run_checker()

        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("paper", result.stdout.lower())

    def test_complete_html_paper_bundle_passes(self) -> None:
        figure = self.source / "assets" / "figure-1.png"
        figure.parent.mkdir()
        figure.write_bytes(b"figure")
        table = self.source / "assets" / "table-1.html"
        table.write_text("<table><tr><td>1</td></tr></table>", encoding="utf-8")
        self.manifest.write_text(
            json.dumps(
                {
                    "format": "paper-html/1",
                    "canonical_url": "https://publisher.example/article",
                    "full_text_html": self.html.name,
                    "text_copy": self.text.name,
                    "coverage": {
                        "full_text": "complete",
                        "figures": "complete",
                        "tables": "complete",
                    },
                    "assets": [
                        {
                            "kind": "figure",
                            "locator": "Figure 1",
                            "url": "https://publisher.example/figure-1.png",
                            "path": "assets/figure-1.png",
                        },
                        {
                            "kind": "table",
                            "locator": "Table 1",
                            "url": "https://publisher.example/table-1",
                            "path": "assets/table-1.html",
                        },
                    ],
                }
            ),
            encoding="utf-8",
        )
        self.write_registry(
            f"`{self.html.relative_to(self.root)}` + `{self.text.relative_to(self.root)}` "
            f"+ `{self.manifest.relative_to(self.root)}`"
        )

        result = self.run_checker()

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_html_paper_missing_manifested_asset_fails(self) -> None:
        self.manifest.write_text(
            json.dumps(
                {
                    "format": "paper-html/1",
                    "canonical_url": "https://publisher.example/article",
                    "full_text_html": self.html.name,
                    "text_copy": self.text.name,
                    "coverage": {
                        "full_text": "complete",
                        "figures": "complete",
                        "tables": "none",
                    },
                    "assets": [
                        {
                            "kind": "figure",
                            "locator": "Figure 1",
                            "url": "https://publisher.example/figure-1.png",
                            "path": "assets/missing-figure.png",
                        }
                    ],
                }
            ),
            encoding="utf-8",
        )
        self.write_registry(
            f"`{self.html.relative_to(self.root)}` + `{self.text.relative_to(self.root)}` "
            f"+ `{self.manifest.relative_to(self.root)}`"
        )

        result = self.run_checker()

        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("asset", result.stdout.lower())

    def test_legacy_html_paper_is_reported_as_unverified(self) -> None:
        self.write_registry(
            f"`{self.html.relative_to(self.root)}`",
            key="S-2026-11-12-001",
        )

        result = self.run_checker()

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("LEGACY_UNVERIFIED S-2026-11-12-001", result.stdout)

    def test_fresh_clone_without_payload_skips_package_validation(self) -> None:
        (self.root / "data" / "MANIFEST.tsv").unlink()
        shutil.rmtree(self.source)
        self.write_registry(f"`{self.html.relative_to(self.root)}`")

        result = self.run_checker()

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("paper requires", result.stdout)

    def test_v66_report_requires_target_field(self) -> None:
        self.write_report(include_target=False)

        result = self.run_checker()

        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("target", result.stdout.lower())

    def test_v66_report_rejects_anchor_without_target(self) -> None:
        self.write_report(anchor="data/Medical/Test/reports/2026-11-14_contract_scope.md")

        result = self.run_checker()

        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("anchor and target", result.stdout.lower())

    def test_v66_report_rejects_eleven_tldr_bullets(self) -> None:
        self.write_report(tldr_bullets=11)

        result = self.run_checker()

        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("11", result.stdout)
        self.assertIn("TL;DR", result.stdout)

    def test_v66_question_report_with_target_none_and_eight_bullets_passes(self) -> None:
        self.write_report()

        result = self.run_checker()

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_pre_v66_report_contract_remains_grandfathered(self) -> None:
        self.write_report(date="2026-11-13", include_target=False, tldr_bullets=11)

        result = self.run_checker()

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_pre_v66_target_label_is_not_a_file_pointer(self) -> None:
        report = self.write_report(date="2026-11-11")
        report.write_text(
            report.read_text(encoding="utf-8").replace("target: none\n", "target: this repository\n"),
            encoding="utf-8",
        )

        result = self.run_checker()

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
