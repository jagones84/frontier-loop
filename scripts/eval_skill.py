#!/usr/bin/env python3
"""Deterministic scorecard for SKILLS/research — the instrument of the self-improvement loop.

It measures properties a reader can check, not prose quality:
  - structure: front matter, reference map, cross-references, procedures, scripts
  - contract completeness: report sections, proposal fields, battery counts, stages
  - sync: README tree, stale paths, version
  - cost: lines in the procedure and in each door's minimum read set
  - duplication: long normative lines present in more than one file

Run: python3 scripts/eval_skill.py [--probes] [--json | --dupes]
Exit 0 when every check passes, 1 otherwise. Metrics are printed either way. `--probes` adds the
drift audit: mutations of a temporary copy, each of which must fail a named check, plus one
meaning-preserving edit that must not change the score.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
while ROOT != ROOT.parent and not (ROOT / "SKILLS/research/SKILL.md").exists():
    ROOT = ROOT.parent
SKILL = ROOT / "SKILLS/research/SKILL.md"
REFS = ROOT / "SKILLS/research/references"
STATE = Path(os.environ.get("RESEARCH_STATE", str(ROOT / ".agent")))
HISTORY = STATE / "tester_harness/proposals"
README = ROOT / "README.md"

checks: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    checks.append((name, bool(ok), detail))


def read(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def reference_map(text: str) -> dict[str, str]:
    """§ number -> reference file, parsed from the §3 table in SKILL.md."""
    mapping: dict[str, str] = {}
    for line in text.splitlines():
        m = re.match(r"\|\s*§([0-9]+[A-Z]?)\s*\|\s*\[`?([^`\]]+?)`?\]", line)
        if m:
            mapping[m.group(1)] = m.group(2)
    return mapping


def _stale_rehearsal(tmp: Path) -> None:
    """Replace every rehearsal record with one from an old iteration: the window must fail."""
    folder = tmp / "skill_tester_harness/records"
    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.glob("*.md"):
        old.unlink()
    (folder / "2026-01-01_r1_probe.md").write_text(
        "---\ntitle: probe\niteration: I1\n---\n\n"
        "consumer: a fresh subagent\nobject: one stored source\n"
        "sandbox: .agent/tester_harness/runs/probe\nbrief: produce one report\n"
        "artefacts: one report\ngate: gate 3 PASS\nambiguity: none\n")


def _rehearsal_without_skill(tmp: Path) -> None:
    """Strip the `skill:` line from every record: the version must be named."""
    for rec in (tmp / "skill_tester_harness/records").glob("*.md"):
        text = rec.read_text(encoding="utf-8")
        rec.write_text("\n".join(l for l in text.splitlines() if not l.startswith("skill:")),
                       encoding="utf-8")


def _prepare(tmp: Path) -> None:
    for name in ("SKILLS", "skill_tester_harness", "scripts", "template"):
        shutil.copytree(ROOT / name, tmp / name, symlinks=True)
    for name in ("README.md", "SCOPE.md", ".gitignore"):
        shutil.copy2(ROOT / name, tmp / name)
    local = HISTORY
    if local.is_dir():
        dest = tmp / ".agent/tester_harness/proposals"
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(local, dest)
    shutil.copy2(Path(__file__).resolve(), tmp / "scripts/eval_skill.py")


def _run(tmp: Path) -> tuple[dict[str, bool], int, int]:
    env = dict(os.environ, RESEARCH_STATE=str(tmp / ".agent"))
    proc = subprocess.run([sys.executable, str(tmp / "scripts/eval_skill.py"), "--json"],
                          capture_output=True, text=True, env=env)
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return {}, 0, 0
    return ({c["name"]: c["pass"] for c in data["checks"]},
            data["score"]["passed"], data["score"]["total"])


def _add_batch(tmp: Path) -> None:
    """Add a batch row that repeats an id an existing batch already lists."""
    folder = tmp / "scripts/batches"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "2026-01-01_probe.txt").write_text("2609.26457 duplicate AI/Harness/Skills_Workflows\n")


def _write_proposal(tmp: Path, name: str, text: str) -> None:
    """Write a local self-proposal page; the history is absent from a fresh copy by design."""
    folder = tmp / ".agent/tester_harness/proposals"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_text(text, encoding="utf-8")


def _drop_local_history(tmp: Path) -> None:
    """A clone has no local history: the proposal checks must pass as `local history absent`."""
    folder = tmp / ".agent/tester_harness/proposals"
    if folder.is_dir():
        shutil.rmtree(folder)


def _loose_state(tmp: Path) -> None:
    """A loose file at the state root must fail `state_layout`."""
    (tmp / ".agent").mkdir(parents=True, exist_ok=True)
    (tmp / ".agent/scorecard-probe.txt").write_text("loose\n", encoding="utf-8")


def _stale_harness_path(tmp: Path) -> None:
    """A stale literal path in the harness README must fail `harness_paths`."""
    page = tmp / "skill_tester_harness/README.md"
    page.write_text(page.read_text(encoding="utf-8").replace(
        "records/evidence/2026-11-11_r2_live-probe.md",
        "records/2026-11-11_r2_live-probe.md"), encoding="utf-8")


def _personal_info(tmp: Path) -> None:
    """An email in a tracked file must fail `no_personal_info`."""
    page = tmp / "README.md"
    page.write_text(page.read_text(encoding="utf-8") + "\nowner: someone@example.com\n", encoding="utf-8")


def _hardcoded_state(tmp: Path) -> None:
    """A published script with no `RESEARCH_STATE` override must fail `state_override`."""
    page = tmp / "scripts/render_proposal.py"
    page.write_text(page.read_text(encoding="utf-8").replace("RESEARCH_STATE", "STATE_ROOT"),
                    encoding="utf-8")


def _replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    if text.count(old) != 1:
        raise ValueError(f"expected one mutation anchor in {path.name}, found {text.count(old)}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def run_probes() -> tuple[bool, str]:
    """Drift audit: mutations of a copy must fail a named check; an edit that preserves meaning must not."""
    skill_p = "SKILLS/research/SKILL.md"
    refs = "SKILLS/research/references"
    mutations = [
        ("delete_reference", "reference_map_resolves",
         lambda t: (t / refs / "verifier.md").unlink()),
        ("broken_section_ref", "section_refs_resolve",
         lambda t: (t / refs / "storage.md").write_text(read(t / refs / "storage.md") + "\nSee §99.\n")),
        ("stale_removed_path", "stale_paths",
         lambda t: (t / "README.md").write_text(read(t / "README.md") + "\ntemplate/tree.txt\n")),
        ("gate_without_check", "store_map_gates",
         lambda t: (t / refs / "store-map.md").write_text(
             read(t / refs / "store-map.md").replace(
                 "python3 scripts/render_sources.py --check", "python3 scripts/render_sources.py"))),
        ("version_drift", "changelog_version",
         lambda t: (t / skill_p).write_text(
             re.sub(r"^version:\s*\d+", "version: 99", read(t / skill_p), count=1, flags=re.M))),
        ("changelog_duplicate_version", "changelog_sequence",
         lambda t: (t / "SKILLS/research/CHANGELOG.md").write_text(
             read(t / "SKILLS/research/CHANGELOG.md").replace(
                 "- **2026-11-11 (v37).", "- **2026-11-11 (v38).", 1))),
        ("unnamed_script", "scripts_named",
         lambda t: (t / "scripts" / "zz_probe.py").write_text(
             "#!/usr/bin/env python3\n\"\"\"A tool the procedure never names.\"\"\"\n")),
        ("rule_without_instrument", "rule_coverage",
         lambda t: (t / refs / "self-improvement.md").write_text(
             read(t / refs / "self-improvement.md").replace(
                 "| `one copy` per source | `gate:3` |",
                 "| `one copy` per source | `check:ghost_check` |", 1))),
        ("tool_in_agent", "tools_official",
         lambda t: (t / refs / "self-improvement.md").write_text(
             read(t / refs / "self-improvement.md") + "\nRun `.agent/dev/tool.py`.\n")),
        ("crlf", "lf_no_bom",
         lambda t: (t / skill_p).write_bytes(read(t / skill_p).replace("\n", "\r\n").encode())),
        ("duplicate_fact", "duplication_budget",
         lambda t: (t / refs / "report.md").write_text(
             read(t / refs / "report.md") + "\n" + "\n".join(read(t / refs / "storage.md").splitlines()[45:105]) + "\n")),
        ("meaning_preserving_edit", None,
         lambda t: (t / skill_p).write_text(read(t / skill_p).replace(
             "## 3. Where the detail lives", "## 3. Reference map"))),
("proposal_without_proof", "proposal_rows",
         lambda t: _write_proposal(t, "2026-01-01_probe.md",
             "---\ntitle: probe\niteration: I0\nstatus: applied\n---\n\n"
             "| id | status | proof | metric + protocol | falsifier | rollback |\n"
             "|---|---|---|---|---|---|\n"
             "| X-1 | accepted | none | not measured | none | — |\n")),
        ("v66_self_proposal_without_value_case", "proposal_rows",
         lambda t: _write_proposal(t, "2026-11-14_i45.md",
             "---\ntitle: probe\niteration: I45\ndate: 2026-11-14\nstatus: applied\n---\n\n"
             "| id | status | proof | metric + protocol | falsifier | rollback |\n"
             "| --- | --- | --- | --- | --- | --- |\n"
             "| I45-1 | accepted | a test | 0 → 1 check | one counterexample | revert |\n")),
        ("value_case_validator_removed", "proposal_value_tests",
         lambda t: _replace_once(
             t / "scripts/check_proposal.py",
             "            errors.extend(value_case_errors(block, rid))",
             "            pass  # value case removed by drift probe")),
        ("empty_must_answer_check_removed", "proposal_value_tests",
         lambda t: _replace_once(
             t / "scripts/check_proposal.py",
             'if number in want and not re.search(r"[A-Za-z0-9]", answer):',
             "if False:")),
        ("duplicate_must_answer_check_removed", "proposal_value_tests",
         lambda t: _replace_once(
             t / "scripts/check_proposal.py",
             "            if number in seen:",
             "            if False:")),
        ("report_target_validator_removed", "report_contract_tests",
         lambda t: _replace_once(
             t / "scripts/check_sources.py",
             '            required_fields = (*REPORT_FIELDS, "target")',
             "            required_fields = REPORT_FIELDS")),
        ("report_tldr_limit_removed", "report_contract_tests",
         lambda t: _replace_once(
             t / "scripts/check_sources.py",
             "and not 8 <= len(bullets) <= 10",
             "and False")),
        ("proposal_value_rule_removed", "proposal_value_rules",
         lambda t: (t / refs / "artifact-cycle.md").write_text(
             read(t / refs / "artifact-cycle.md").replace(
                 "no minimum candidate count",
                 "candidate count is a minimum"), encoding="utf-8")),
        ("b0_adjacent_clause_removed", "b0_adjacent",
         lambda t: (t / refs / "artifact-cycle.md").write_text(
             read(t / refs / "artifact-cycle.md").replace("adjacent class", "another kind"),
             encoding="utf-8")),
        ("repo_package_removed", "repo_source",
         lambda t: (t / refs / "storage.md").write_text(
             read(t / refs / "storage.md").replace("### 1.9 Repository sources", "### 1.9 Artifacts"),
             encoding="utf-8")),
        ("wip_cap_removed", "wip_cap",
         lambda t: (t / refs / "artifact-cycle.md").write_text(
             read(t / refs / "artifact-cycle.md").replace("at most four new sources", "any number of sources"),
             encoding="utf-8")),
        ("impl_baseline_removed", "impl_baseline",
         lambda t: (t / refs / "implementation.md").write_text(
             read(t / refs / "implementation.md").replace("Reproduce first", "Start coding"),
             encoding="utf-8")),
        ("mermaid_map_removed", "mermaid_map",
         lambda t: (t / refs / "proposal.md").write_text(
             read(t / refs / "proposal.md").replace("```mermaid", "```diagram"),
             encoding="utf-8")),
        ("value_tradeoff_removed", "value_tradeoff",
         lambda t: (t / refs / "artifact-cycle.md").write_text(
             read(t / refs / "artifact-cycle.md").replace(
                 "The ledger is two-sided.", "The ledger is one-sided."),
             encoding="utf-8")),
        ("placement_procedure_removed", "placement_procedure",
         lambda t: (t / refs / "implementation.md").write_text(
             read(t / refs / "implementation.md").replace(
                 "### 5A.1 Where the file goes", "### 5A.1 Wherever"),
             encoding="utf-8")),
        ("source_citation_removed", "source_citation",
         lambda t: (t / refs / "implementation.md").write_text(
             read(t / refs / "implementation.md").replace("UNVERIFIED", "unchecked"),
             encoding="utf-8")),
        ("commit_msg_rule_removed", "commit_msg",
         lambda t: (t / "SKILLS/agent-repo-workflow/SKILL.md").write_text(
             read(t / "SKILLS/agent-repo-workflow/SKILL.md").replace(
                 "## Commit message", "## Notes"),
             encoding="utf-8")),
        ("worktree_flow_removed", "worktree_flow",
         lambda t: (t / "SKILLS/agent-repo-workflow/SKILL.md").write_text(
             read(t / "SKILLS/agent-repo-workflow/SKILL.md").replace(
                 "## Parallel agents", "## Notes"),
             encoding="utf-8")),
        ("upstream_checkout_removed", "upstream_checkout",
         lambda t: (t / "SKILLS/agent-repo-workflow/SKILL.md").write_text(
             read(t / "SKILLS/agent-repo-workflow/SKILL.md").replace(
                 "## A repository you do not own", "## Notes"),
             encoding="utf-8")),
        ("intake_route_removed", "intake_route",
         lambda t: (t / "SKILLS/research/SKILL.md").write_text(
             read(t / "SKILLS/research/SKILL.md").replace(
                 "Route the request first", "Begin"),
             encoding="utf-8")),
        ("upgrade_brief_rule_removed", "upgrade_brief",
         lambda t: (t / refs / "upgrade-brief.md").write_text(
             read(t / refs / "upgrade-brief.md").replace(
                 "### 12.3 Decision rights", "### 12.3 Autonomy"),
             encoding="utf-8")),
        ("brief_cap_removed", "upgrade_brief",
         lambda t: (t / refs / "upgrade-brief.md").write_text(
             read(t / refs / "upgrade-brief.md").replace(
                 "cap on consecutive unattended rounds", "no cap on rounds"),
             encoding="utf-8")),
        ("repo_snapshot_rule_removed", "repo_snapshot",
         lambda t: (t / "scripts/fetch_sources.sh").write_text(
             read(t / "scripts/fetch_sources.sh").replace(
                 "SKILL.md|*/SKILL.md|AGENTS.md", "README|README.*"))),
        ("row_graph_rule_removed", "row_graph",
         lambda t: (t / refs / "implementation.md").write_text(
             read(t / refs / "implementation.md").replace(
                 "work the **frontier**", "work the list"), encoding="utf-8")),
        ("guardrails_rule_removed", "change_guardrails",
         lambda t: (t / refs / "implementation.md").write_text(
             read(t / refs / "implementation.md").replace(
                 "### 5F Guardrails", "### 5F Notes"), encoding="utf-8")),
        ("domain_model_rule_removed", "domain_model",
         lambda t: (t / refs / "artifact-cycle.md").write_text(
             read(t / refs / "artifact-cycle.md").replace("GLOSSARY.md", "docs"),
             encoding="utf-8")),
        ("orientation_evidence_rule_removed", "orientation",
         lambda t: (t / refs / "artifact-cycle.md").write_text(
             read(t / refs / "artifact-cycle.md").replace("**O0 is not evidence**", "**O0 is a first look**"),
             encoding="utf-8")),
        ("orphan_rule_removed", "wiring_proof",
         lambda t: (t / refs / "implementation.md").write_text(
             read(t / refs / "implementation.md").replace("**Orphan rule.**", "**Note.**"),
             encoding="utf-8")),
        ("purpose_test_removed", "mandate_sense",
         lambda t: (t / skill_p).write_text(read(t / skill_p).replace(
             "## 0. The purpose test", "## 0. Before the doors"), encoding="utf-8")),
        ("frontier_lane_removed", "mandate_sense",
         lambda t: (t / refs / "proposal.md").write_text(
             read(t / refs / "proposal.md").replace("frontier-parity", "parity"),
             encoding="utf-8")),
        ("mandate_reconciliation_removed", "mandate_sense",
         lambda t: (t / refs / "implementation-closure.md").write_text(
             read(t / refs / "implementation-closure.md").replace(
                 "mandate reconciliation", "outcome summary"), encoding="utf-8")),
        ("office_path_removed", "office_doc",
         lambda t: (t / refs / "storage.md").write_text(
             read(t / refs / "storage.md").replace("scripts/doc_to_md.py", "scripts/pdf_to_md.py"),
             encoding="utf-8")),
        ("composition_root_removed", "composition_root",
         lambda t: (t / refs / "artifact-cycle.md").write_text(
             read(t / refs / "artifact-cycle.md").replace("the composition root", "the entry file"),
             encoding="utf-8")),
        ("probe_without_measurement", "proposal_rows",
         lambda t: _write_proposal(t, "2026-11-14_i45.md",
             "---\ntitle: probe\niteration: I45\ndate: 2026-11-14\nstatus: applied\n---\n\n"
             "| id | status | proof | metric + protocol | falsifier | rollback |\n"
             "| --- | --- | --- | --- | --- | --- |\n"
             "| I45-1 | accepted | a test | 0 → 1 check | one counterexample | revert |\n")),
        ("pre_v66_probe_without_measurement", "proposal_rows",
         lambda t: _write_proposal(t, "2026-01-02_probe.md",
             "---\ntitle: probe\niteration: I0\nstatus: applied\n---\n\n"
             "| id | status | proof | metric + protocol | falsifier | rollback |\n"
             "|---|---|---|---|---|---|\n"
             "| X-1 | probe | none | not measured | none | — |\n")),
        ("prediction_missing", "prediction_ledger",
         lambda t: _write_proposal(t, "2026-01-03_probe.md",
             "---\ntitle: probe\niteration: I99\nstatus: applied\n---\n\n"
             "| id | status | proof | metric + protocol | falsifier | rollback |\n"
             "|---|---|---|---|---|---|\n"
             "| X-1 | accepted | a command | one check | none | — |\n")),
        ("absolute_path", "no_local_paths",
         lambda t: (t / "README.md").write_text(read(t / "README.md") + "\n/home/agent/private\n")),
        ("duplicate_batch", "batch_dedupe", _add_batch),
        ("malformed_batch_line", "batch_lines",
         lambda t: (t / "scripts/batches/2026-01-02_probe.txt").write_text(
             "this line is not one of the three shapes\n")),
        ("short_proposal_row", "proposal_rows",
         lambda t: _write_proposal(t, "2026-01-04_probe.md",
             "---\ntitle: probe\niteration: I0\nstatus: applied\n---\n\n"
             "| id | status | proof | metric + protocol | falsifier | rollback |\n"
             "| --- | --- | --- | --- | --- | --- |\n"
             "| X-1 | accepted | a command |\n")),
        ("iteration_filename_mismatch", "proposal_identity",
         lambda t: _write_proposal(t, "2026-11-11_i99.md",
             "---\ntitle: probe\niteration: I98\ndate: 2026-11-11\nstatus: applied\n---\n\n"
             "| id | status | proof | metric + protocol | falsifier | rollback |\n"
             "| --- | --- | --- | --- | --- | --- |\n"
             "| X-1 | accepted | a command | one check | none | — |\n")),
        ("row_id_from_another_iteration", "proposal_ids",
         lambda t: _write_proposal(t, "2026-11-12_i99.md",
             "---\ntitle: probe\niteration: I99\ndate: 2026-11-12\nstatus: applied\n---\n\n"
             "| id | status | proof | metric + protocol | falsifier | rollback |\n"
             "| --- | --- | --- | --- | --- | --- |\n"
             "| I98-1 | accepted | a command | one check | none | — |\n")),
        ("rehearsal_out_of_window", "consumer_run", _stale_rehearsal),
        ("rehearsal_without_skill", "consumer_run", _rehearsal_without_skill),
        ("local_history_absent", None, _drop_local_history),
        ("project_inside_skill", "skill_not_project",
         lambda t: (t / "SKILLS/research/fixtures").mkdir(parents=True, exist_ok=True)),
        ("loose_state_file", "state_layout", _loose_state),
        ("stale_harness_path", "harness_paths", _stale_harness_path),
        ("personal_info_in_readme", "no_personal_info", _personal_info),
        ("hardcoded_state_root", "state_override", _hardcoded_state),
        ("door3_removed", "synthetic_input",
         lambda t: (t / "SKILLS/research/references/synthetic-input.md").unlink()),
        ("brief_package_removed", "executor_annex",
         lambda t: (t / "SKILLS/research/references/executor-annex.md").write_text(
             read(t / "SKILLS/research/references/executor-annex.md").replace(
                 "**A brief that passes only a summary invalidates the verdict.**",
                 "**A brief may be a summary.**"), encoding="utf-8")),
        ("coverage_cap_reduced", "synthetic_input",
         lambda t: (t / "SKILLS/research/references/synthetic-input.md").write_text(
             read(t / "SKILLS/research/references/synthetic-input.md").replace(
                 "the cap is pace, not scope", "the cap is the scope"), encoding="utf-8")),
        ("method_update_serialised", "executor_annex",
         lambda t: (t / "SKILLS/research/references/executor-annex.md").write_text(
             read(t / "SKILLS/research/references/executor-annex.md").replace(
                 "run **in parallel** with the topics",
                 "run in series after the topics"), encoding="utf-8")),
    ]
    failures = []
    # Baseline: the unmutated copy. A meaning-preserving edit is judged against it, so a check
    # that is already red for an unrelated reason (a rehearsal that is due) cannot fail the probe.
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        _prepare(tmp)
        _, base_passed, base_total = _run(tmp)
    for name, expect_fail, mutate in mutations:
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            _prepare(tmp)
            mutate(tmp)
            res, passed, total = _run(tmp)
            if expect_fail is None:
                # A meaning-preserving edit (or a clone with no local history) must not make the
                # score worse: the same checks, and never fewer passing than the unmutated copy.
                ok = total == base_total and passed >= base_passed and total > 0
                got = f"{passed}/{total} vs base {base_passed}/{base_total}"
            else:
                ok = res.get(expect_fail) is False
                got = f"{expect_fail}={res.get(expect_fail)} ({passed}/{total})"
            print(f"{'PASS' if ok else 'FAIL'} probe {name:22} {got}")
            if not ok:
                failures.append(name)
    return (not failures, f"{len(mutations) - len(failures)}/{len(mutations)} probes behaved")


def main() -> int:
    skill = read(SKILL)
    ref_names = sorted(p.name for p in REFS.glob("*.md"))
    all_proc = skill + "\n" + "\n".join(read(REFS / n) for n in ref_names)

    # 1. front matter, name/description/version
    fm = skill.split("---", 2)[1] if skill.startswith("---") else ""
    check("front_matter", "name:" in fm and "description:" in fm,
          "name/description present" if fm else "no front matter")
    check("front_matter_version", bool(re.search(r"^version:\s*\S+", fm, re.M)),
          "version field" if re.search(r"^version:\s*\S+", fm, re.M) else "no version:")

    # 1b. the changelog and the front matter name the same version
    changelog = read(ROOT / "SKILLS/research/CHANGELOG.md")
    cl_v = re.search(r"\(v(\d+)\)", changelog)
    fm_v = re.search(r"^version:\s*(\d+)", fm, re.M)
    check("changelog_version", bool(cl_v and fm_v and cl_v.group(1) == fm_v.group(1)),
          f"front matter v{fm_v.group(1) if fm_v else '?'} vs changelog "
          f"v{cl_v.group(1) if cl_v else '?'}")

    # 1b-b. the changelog is a sequence: contiguous, descending, starting at the front matter
    versions = [int(v) for v in re.findall(r"^-\s+\*\*\d{4}-\d{2}-\d{2} \(v(\d+)\)", changelog, re.M)]
    seq_ok = (bool(versions) and bool(fm_v) and versions[0] == int(fm_v.group(1))
              and versions == list(range(versions[0], versions[-1] - 1, -1)))
    check("changelog_sequence", seq_ok,
          f"v{versions[0]} … v{versions[-1]}, {len(versions)} entries, contiguous and descending"
          if seq_ok else f"not contiguous: {versions[:6]} … {versions[-3:]}" if versions else "no entries")

    # 1c. a useful tool lives in scripts/, never in gitignored .agent/ scratch
    check("tools_official", ".agent/dev" not in all_proc,
          "no tool path under .agent/dev" if ".agent/dev" not in all_proc else "procedure names a .agent/dev tool")

    # 2/3. reference map complete and resolvable
    mapping = reference_map(skill)
    listed = {Path(v).name for v in mapping.values()}
    missing = sorted(set(ref_names) - listed)
    dangling = sorted(v for v in mapping.values() if not (ROOT / "SKILLS/research" / v).exists())
    check("reference_map_complete", not missing, f"unlisted: {missing}" if missing else "all listed")
    check("reference_map_resolves", not dangling, f"missing: {dangling}" if dangling else "all resolve")

    # 4. every § reference in the procedure resolves through the map (local §1.7 etc. included)
    used, unknown = set(), set()
    proc_files = [SKILL, *[REFS / n for n in ref_names]]
    for p in proc_files:
        for m in re.finditer(r"§([0-9]+[A-Z]?)(?:\.[0-9]+)?", read(p)):
            token = m.group(1)
            used.add(token)
            base = re.match(r"\d+", token).group()
            if token not in mapping and base not in mapping:
                unknown.add(token)
    for p in sorted((ROOT / "scripts").glob("*.py")) + sorted((ROOT / "scripts").glob("*.sh")):
        if p.name == "eval_skill.py":
            continue
        for m in re.finditer(r"§([0-9]+[A-Z]?)(?:\.[0-9]+)?", read(p)):
            token = m.group(1)
            base = re.match(r"\d+", token).group()
            if token not in mapping and base not in mapping:
                unknown.add(f"{p.name}:§{token}")
    check("section_refs_resolve", not unknown, f"unknown: {sorted(unknown)}" if unknown else "all resolve")

    # 5. every procedure named in the router resolves, or the table says it is optional
    proc_ok, proc_bad = True, []
    in_table = False
    table_text = ""
    if "Procedures you may call" in skill:
        table_text = skill.split("Procedures you may call", 1)[1].split("**Untrusted input", 1)[0]
    table_optional = "optional" in table_text.lower()
    for line in skill.splitlines():
        if "Procedures you may call" in line:
            in_table = True
            continue
        if in_table and line.startswith("## "):
            break
        if in_table and line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) < 2 or cells[0].startswith("---") or cells[0] == "stage":
                continue
            row = line.lower()
            optional = table_optional or any(w in row for w in ("optional", "when installed", "if present", "fallback"))
            names = re.findall(r"`([a-z0-9-]+)`", cells[1])
            for name in names:
                if name in ("read", "write", "grep"):
                    continue
                if not (ROOT / "SKILLS" / name).exists() and not optional:
                    proc_bad.append(f"{name} (row: {cells[0]})")
                    proc_ok = False
    check("procedure_names_resolve", proc_ok, "; ".join(proc_bad) if proc_bad else "all resolve or marked optional")

    # 6. every scripts/<name> named by the procedure exists
    names = set(re.findall(r"scripts/([A-Za-z0-9_./-]+\.(?:py|sh))", all_proc))
    absent = sorted(n for n in names if not (ROOT / "scripts" / n).exists())
    check("named_scripts_exist", not absent, f"absent: {absent}" if absent else f"{len(names)} named, all present")

    # 6b. and the reverse: scripts/ holds the tools the procedure names, and nothing more
    on_disk = sorted(p.name for p in (ROOT / "scripts").glob("*") if p.suffix in (".py", ".sh"))
    unnamed = [n for n in on_disk if n not in names]
    check("scripts_named", not unnamed,
          f"unnamed: {unnamed}" if unnamed else f"{len(on_disk)} scripts on disk, all named by the procedure")

    # 6c. the skill folder is a procedure: no target, fixture, harness or payload inside it
    allowed = {"SKILL.md", "CHANGELOG.md", "references"}
    extra = sorted(p.name for p in (ROOT / "SKILLS/research").iterdir() if p.name not in allowed)
    check("skill_not_project", not extra, f"unexpected: {extra}" if extra else "procedure only")

    # 6d. local state is organised by kind: no loose files at the state root
    state = STATE
    if state.is_dir():
        allowed_state = {"HANDOFF.md", "USER_PROMPTS.md", "README.md"} | {
            p.name for p in state.glob("README-*.md")}
        loose = sorted(p.name for p in state.iterdir()
                       if p.is_file() and p.name not in allowed_state)
        check("state_layout", not loose, f"loose: {loose}" if loose else "state organised")
    else:
        check("state_layout", True, "local state absent")

    # 6e. the three .agent roots are named once, in the store map
    roots = ["<R>/.agent", "<T>/.agent", "skill_tester_harness/", "raw runs"]
    roots_miss = [t for t in roots if t not in read(REFS / "store-map.md")]
    check("agent_roots", not roots_miss,
          f"missing: {roots_miss}" if roots_miss else "three roots named")

    # 6f. every literal harness path in its README resolves (inline code, not fenced blocks)
    harness_readme = read(ROOT / "skill_tester_harness/README.md")
    body = re.sub(r"(?ms)^```.*?^```", "", harness_readme)
    literals = [t for t in re.findall(r"`([^`\n]+)`", body)
                if "/" in t and re.search(r"\.(md|py|json|txt)$", t)
                and not t.startswith(("$", "<")) and "<" not in t]
    missing = [t for t in literals if not (ROOT / "skill_tester_harness" / t).exists()]
    check("harness_paths", not missing,
          f"missing: {missing}" if missing else f"{len(literals)} paths resolve")

    # 6g. a published script resolves local state through one documented override
    state_scripts = [ROOT / "scripts/eval_skill.py", ROOT / "scripts/render_proposal.py"]
    no_override = [p.name for p in state_scripts if "RESEARCH_STATE" not in read(p)]
    check("state_override", not no_override,
          f"missing override: {no_override}" if no_override else "both scripts read RESEARCH_STATE")

    # 6h. the tracked surface carries no personal state: no home path, email or key
    personal_sources = [README, ROOT / "SCOPE.md", *sorted((ROOT / "SKILLS").rglob("*.md")),
                        *sorted((ROOT / "template").rglob("*")),
                        *sorted((ROOT / "skill_tester_harness").rglob("*.md"))]
    personal_re = re.compile(
        r"(?:/(?:home|Users)/[A-Za-z0-9._-]+|[A-Za-z]:[\\/]Users[\\/]|"
        r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}|"
        r"(?:api[_-]?key|secret|password)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{12,})", re.I)
    personal_hits = [f"{p.name}: {m.group(0)[:40]}"
                     for p in personal_sources if p.is_file()
                     for m in personal_re.finditer(read(p))]
    check("no_personal_info", not personal_hits,
          f"found: {personal_hits[:3]}" if personal_hits
          else f"{sum(1 for p in personal_sources if p.is_file())} tracked files, none")

    # 7. report contract: eight mandatory sections (whitespace-normalised: they wrap)
    report = read(REFS / "report.md")
    report_flat = re.sub(r"\s+", " ", report)
    sections = ["Scope", "Method", "TL;DR", "Findings", "Evidence table",
                "Negative and contradicting evidence", "Open questions", "Coverage and dedupe record"]
    miss = [s for s in sections if s not in report_flat]
    check("report_sections", not miss, f"missing: {miss}" if miss else "8 sections")

    # 8. proposal row: thirteen fields, including a material value case
    prop = read(REFS / "proposal.md")
    block = prop.split("### 4.3", 1)[1].split("### 4.4", 1)[0] if "### 4.3" in prop else ""
    rows = [l for l in block.splitlines() if re.match(r"\|\s*`[a-z /]+`\s*\|", l)]
    check("proposal_fields", len(rows) == 13, f"{len(rows)} fields, expected 13")

    # 9. battery: 75 questions, 16 [MUST] (only question lines count, not the prose around them)
    battery = read(REFS / "battery.md")
    q = len(re.findall(r"^\d+\.\s", battery, re.M))
    must_ids = [int(n) for n in re.findall(r"^(\d+)\.\s+\*\*\[MUST\]", battery, re.M)]
    check("battery_counts", q == 75 and len(must_ids) == 16, f"{q} questions, {len(must_ids)} [MUST]")

    # 9b. the A4 page checker: a complete page passes, a page missing one [MUST] fails
    field_values = {
        "status": "new",
        "subject": "`tests/test_target.py:10` input validation",
        "impact map": "`target.py` callers and validation tests",
        "what / why": "Reject invalid input before processing",
        "value case": (
            "baseline: invalid input passes `tests/test_target.py:10`; "
            "affected: callers relying on validated input; "
            "return vs no-change: 5/5 regression runs reject it instead of accepting it by next release; "
            "cost/risk: one local check to maintain; net decision: positive."
        ),
        "proof": "`tests/test_target.py::test_rejects_invalid_input`",
        "evidence level": "R1 -> R3",
        "success metric + protocol": "5/5 runs reject invalid input",
        "entropy ledger": "one test -> adds-low",
        "size / risk": "S; invalid input is rejected",
        "depends / blocks": "none",
        "rollback": "revert the validation check",
    }
    fields = ("status", "subject", "impact map", "what / why", "value case", "proof",
              "evidence level", "success metric + protocol", "entropy ledger",
              "size / risk", "depends / blocks", "rollback")
    answer_lines = "".join(
        f"- Q{i} evidence at `tests/test_target.py:10` answers the question.\n"
        for i in must_ids)
    page = (
        "Topic: t\nDate: 2026-11-14 14:05\nAnchor: a\nTarget: t\nPlan: p\noperator: pending\n\n"
        "### X-1 · a row\n"
        + "".join(f"- **{field}**: {field_values[field]}\n" for field in fields)
        + "\n#### X-1 — the sixteen [MUST] questions\n"
        + answer_lines
    )
    with tempfile.TemporaryDirectory() as d:
        good, bad, nodate, empty, duplicate = (
            Path(d) / name for name in ("good.md", "bad.md", "nodate.md", "empty.md", "duplicate.md"))
        good.write_text(page, encoding="utf-8")
        last_answer = f"- Q{must_ids[-1]} evidence at `tests/test_target.py:10` answers the question.\n"
        bad.write_text(page.replace(last_answer, ""), encoding="utf-8")
        nodate.write_text(page.replace("Date: 2026-11-14 14:05\n", ""), encoding="utf-8")
        first_answer = f"- Q{must_ids[0]} evidence at `tests/test_target.py:10` answers the question."
        empty.write_text(page.replace(first_answer, f"- Q{must_ids[0]} "), encoding="utf-8")
        duplicate.write_text(page.replace(
            first_answer, first_answer + "\n" + first_answer), encoding="utf-8")
        def clean(p: Path) -> bool:
            return subprocess.run(
                [sys.executable, str(ROOT / "scripts/check_proposal.py"), str(p)],
                capture_output=True).returncode == 0
        good_ok, bad_ok, nodate_ok, empty_ok, duplicate_ok = (
            clean(p) for p in (good, bad, nodate, empty, duplicate))
    check("proposal_must", good_ok and not bad_ok and not nodate_ok
          and not empty_ok and not duplicate_ok,
          f"{len(must_ids)} ids; complete {'PASS' if good_ok else 'FAIL'}, "
          f"missing/empty/duplicate/date rejected "
          f"{'PASS' if not bad_ok and not empty_ok and not duplicate_ok and not nodate_ok else 'FAIL'}")

    # 9c. regressions introduced by v66: proposal value and report boundary contracts
    value_rules = read(REFS / "artifact-cycle.md") + "\n" + prop
    value_terms = ("no minimum candidate count", "NO_PROPOSAL", "return over doing nothing", "value case")
    value_missing = [term for term in value_terms if term.lower() not in value_rules.lower()]
    check("proposal_value_rules", not value_missing,
          f"missing: {value_missing}" if value_missing else "screen, net return, and no-proposal route")
    proposal_test = subprocess.run(
        [sys.executable, str(ROOT / "scripts/test_check_proposal.py")],
        capture_output=True, text=True, cwd=ROOT)
    check("proposal_value_tests", proposal_test.returncode == 0,
          (proposal_test.stdout + proposal_test.stderr).strip().splitlines()[-1]
          if proposal_test.stdout or proposal_test.stderr else f"exit {proposal_test.returncode}")
    report_test = subprocess.run(
        [sys.executable, str(ROOT / "scripts/test_check_sources.py")],
        capture_output=True, text=True, cwd=ROOT)
    check("report_contract_tests", report_test.returncode == 0,
          (report_test.stdout + report_test.stderr).strip().splitlines()[-1]
          if report_test.stdout or report_test.stderr else f"exit {report_test.returncode}")

    # 10. verifier sections V.1..V.6
    ver = read(REFS / "verifier.md")
    v = sorted(set(re.findall(r"### V\.(\d)", ver)))
    check("verifier_sections", v == ["1", "2", "3", "4", "5", "6"], f"V.{','.join(v)}")

    # 10b. the self-improvement contract exists and carries its four obligations
    si = read(REFS / "self-improvement.md")
    si_terms = ["scorecard", "non-regression", "drift", "verdict", "plateau"]
    si_miss = [t for t in si_terms if t not in si.lower()]
    check("self_improvement_contract", bool(si) and not si_miss and "§11" in skill,
          f"missing: {si_miss}" if si_miss or not si else "scorecard, non-regression, drift, verdict, plateau, mapped")

    # 10c. the loop says how it continues: a queue, a pause, a reopen condition, process iterations
    cont_terms = ["06-next", "plateau", "reopen", "process iteration"]
    cont_miss = [t for t in cont_terms if t not in si.lower()]
    check("continuation_protocol", not cont_miss,
          f"missing: {cont_miss}" if cont_miss else "queue, pause, reopen, process iteration")

    # 10d. the loop records which decisions it owns, on a named ladder and against evidence
    ladder = ["L1", "L2", "L3", "L4", "L5", "execution", "strategy", "experience", "environment", "meta"]
    ladder_miss = [t for t in ladder if t not in si]
    check("autonomy_ladder", not ladder_miss and "evidence" in si.lower(),
          f"missing: {ladder_miss}" if ladder_miss else "L1-L5, evidence rule")

    # 10e. the loop makes a proposal to itself: page, render, application rule
    prop_terms = ["proposals/", "render_proposal.py", "accepted", "rejected", "parked", "falsifier",
                  "generation", "representation", "application"]
    prop_miss = [t for t in prop_terms if t not in si]
    check("self_proposal_contract", not prop_miss,
          f"missing: {prop_miss}" if prop_miss else "page, render, application rule")

    # 10e-b. the cycle carries a consumer run: an agent that did not write the change, judged by a gate
    proposals = [p for p in sorted(HISTORY.glob("*.md"))
                 if p.name != "LEDGER.md"] if HISTORY.is_dir() else []
    rehearse_dir = ROOT / "skill_tester_harness/records"
    rehearse = sorted(rehearse_dir.glob("*.md")) if rehearse_dir.is_dir() else []
    fields = ("iteration:", "skill:", "consumer:", "object:", "sandbox:", "brief:", "artefacts:",
              "gate:", "ambiguity:")
    latest = max((int(m.group(1)) for p in proposals
                  for m in [re.search(r"^iteration:\s*I(\d+)", read(p), re.M)] if m), default=0)
    rehearse_bad: list[str] = []
    ages: list[int] = []
    for rec in rehearse:
        body = read(rec)
        miss = [f for f in fields if not re.search(rf"^{f}", body, re.M)]
        who = re.search(r"^consumer:\s*(.+)$", body, re.M)
        skill_line = re.search(r"^skill:\s*(.+)$", body, re.M)
        it = re.search(r"^iteration:\s*I(\d+)", body, re.M)
        if miss:
            rehearse_bad.append(f"{rec.name}: missing {miss}")
        elif who and re.search(r"\bauthor\b|\bcurator\b", who.group(1), re.I):
            rehearse_bad.append(f"{rec.name}: the author is not a consumer")
        elif skill_line and not re.search(r"\bv\d+", skill_line.group(1)):
            rehearse_bad.append(f"{rec.name}: skill line names no version")
        if it and latest:
            ages.append(latest - int(it.group(1)))
    if not rehearse:
        rehearse_bad.append("no record: skill_tester_harness/records/ is empty")
    elif ages and min(ages) > 5:
        rehearse_bad.append(f"newest rehearsal is {min(ages)} iterations behind I{latest}")
    check("consumer_run", not rehearse_bad,
          "; ".join(rehearse_bad) if rehearse_bad
          else (f"{len(rehearse)} rehearsal(s), newest within {min(ages)} of I{latest}" if ages
                else f"{len(rehearse)} rehearsal(s), fields only (local history absent)"))

    # 10f. an accepted proposal row must name a proof and a measured metric
    prop_bad: list[str] = []
    for page in proposals:
        body = read(page)
        lines = [line for line in body.splitlines() if line.startswith("|")]
        if not body.startswith("---\n") or not lines:
            prop_bad.append(f"{page.name}: no front matter or no rows")
            continue
        header = [c.strip().lower() for c in lines[0].strip().strip("|").split("|")]
        need = ["id", "status", "proof", "metric", "falsifier", "rollback"]
        iteration = re.search(r"^iteration:\s*I(\d+)", body, re.M)
        value_contract = bool(iteration and int(iteration.group(1)) >= 45)
        if value_contract:
            need.append("value case")
        missing = [n for n in need if not any(n in h for h in header)]
        if missing:
            prop_bad.append(f"{page.name}: missing columns {missing}")
            continue
        idx = {n: next(i for i, h in enumerate(header) if n in h) for n in need}
        accepted = probes = 0
        for line in lines[1:]:
            if re.match(r"^\|[\s:|-]+\|$", line):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) != len(header):
                prop_bad.append(f"{page.name}: row {cells[0] if cells else '?'} has "
                                f"{len(cells)} cells, header has {len(header)}")
                continue
            status = cells[idx["status"]]
            proof = cells[idx["proof"]].lower()
            metric = cells[idx["metric"]].lower()
            rollback = cells[idx["rollback"]].strip().lower()
            value_case = cells[idx["value case"]].lower() if value_contract else ""
            if status not in ("accepted", "rejected", "parked", "probe"):
                prop_bad.append(f"{page.name}: unknown status {status!r}")
            if status == "accepted":
                accepted += 1
                if proof in ("", "none", "not verified"):
                    prop_bad.append(f"{page.name}: accepted {cells[idx['id']]} without proof")
                if "not measured" in metric:
                    prop_bad.append(f"{page.name}: accepted {cells[idx['id']]} with no metric")
                if value_contract and not all(term in value_case for term in (
                        "baseline", "affected", "return vs no-change", "cost/risk", "net decision: positive")):
                    prop_bad.append(f"{page.name}: accepted {cells[idx['id']]} without a positive value case")
            if status == "probe":
                probes += 1
                if proof in ("", "none", "not verified"):
                    prop_bad.append(f"{page.name}: probe {cells[idx['id']]} without proof")
                if "not measured" in metric:
                    prop_bad.append(f"{page.name}: probe {cells[idx['id']]} with no metric")
                if rollback in ("", "—", "-", "none"):
                    prop_bad.append(f"{page.name}: probe {cells[idx['id']]} without rollback")
        if probes > 1:
            prop_bad.append(f"{page.name}: {probes} probes in one iteration")
        if accepted + probes == 0:
            prop_bad.append(f"{page.name}: no accepted or probe row")
    check("proposal_rows", not prop_bad,
          "; ".join(prop_bad) if prop_bad else f"{len(proposals)} pages, every landed row has proof")

    # 10f. the filename is the page's identity: its date and iteration must agree with the fields
    ident_bad = []
    for page in proposals:
        name_m = re.match(r"(\d{4}-\d{2}-\d{2})_i(\d+)\.md$", page.name)
        body = read(page)
        meta_it = re.search(r"^iteration:\s*I(\d+)", body, re.M)
        meta_date = re.search(r"^date:\s*(\d{4}-\d{2}-\d{2})", body, re.M)
        if not name_m:
            ident_bad.append(f"{page.name}: not named <date>_i<NN>.md")
        elif not meta_it or int(name_m.group(2)) != int(meta_it.group(1)):
            ident_bad.append(f"{page.name}: name says I{name_m.group(2)}, "
                             f"field says I{meta_it.group(1) if meta_it else '?'}")
        elif not meta_date or name_m.group(1) != meta_date.group(1):
            ident_bad.append(f"{page.name}: name says {name_m.group(1)}, "
                             f"field says {meta_date.group(1) if meta_date else '?'}")
    check("proposal_identity", not ident_bad,
          "; ".join(ident_bad) if ident_bad else f"{len(proposals)} names match their fields")

    # 10f-b. a row id is the page's iteration plus a local number, and no id is used twice
    id_bad: list[str] = []
    seen_ids: dict[str, str] = {}
    for page in proposals:
        body = read(page)
        page_it = re.search(r"^iteration:\s*I(\d+)", body, re.M)
        page_n = int(page_it.group(1)) if page_it else None
        for line in body.splitlines():
            if not line.startswith("| `I") and not re.match(r"^\|\s*I\d+-\d+\s*\|", line):
                continue
            row_id = [c.strip().strip("`") for c in line.strip().strip("|").split("|")][0]
            m = re.fullmatch(r"I(\d+)-(\d+)", row_id)
            if not m:
                id_bad.append(f"{page.name}: id {row_id!r} is not I<NN>-<n>")
                continue
            if page_n is not None and int(m.group(1)) != page_n:
                id_bad.append(f"{page.name}: row {row_id} is not this page's iteration")
            if row_id in seen_ids and seen_ids[row_id] != page.name:
                id_bad.append(f"{row_id} in {seen_ids[row_id]} and {page.name}")
            seen_ids[row_id] = page.name
    check("proposal_ids", not id_bad,
          "; ".join(id_bad) if id_bad else f"{len(seen_ids)} row ids, all tied to their page")

    # 10g. the pages have one reading path, and it lists every page
    index_path = HISTORY / "INDEX.html"
    index = read(index_path)
    unlisted = [p.stem for p in proposals if f"{p.stem}.html" not in index]
    check("proposal_index", (bool(index) and not unlisted) if proposals else True,
          f"missing from index: {unlisted}" if unlisted else
          (f"{len(proposals)} pages listed" if proposals else "local history absent"))

    # 10h. every iteration from I15 on predicts a movement and records the outcome
    ledger_text = read(HISTORY / "LEDGER.md")
    ledger_rows: dict[str, list[str]] = {}
    for line in ledger_text.splitlines():
        if line.startswith("|") and "`" in line:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 5 and cells[0].startswith("`"):
                ledger_rows[cells[0].strip("`")] = cells
    ledger_bad: list[str] = []
    for page in proposals:
        meta = re.search(r"^iteration:\s*I(\d+)", read(page), re.M)
        if not meta or int(meta.group(1)) < 15:
            continue
        row = ledger_rows.get(page.name)
        if not row:
            ledger_bad.append(f"{page.name}: no ledger row")
        elif len(row) < 5 or not row[2] or not row[3] or row[2].lower() == "pending" or row[3].lower() == "pending":
            ledger_bad.append(f"{page.name}: prediction or outcome missing")
        elif row[4].lower() not in ("yes", "partial", "no"):
            ledger_bad.append(f"{page.name}: hit must be yes|partial|no")
    check("prediction_ledger", not ledger_bad,
          "; ".join(ledger_bad) if ledger_bad else
          (f"{len(ledger_rows)} predictions scored" if proposals else "local history absent"))

    # 10j. a published file names no absolute local path: a clone lives somewhere else
    published = [SKILL, README, ROOT / "SCOPE.md", *sorted(REFS.glob("*.md"))]
    template_dir = ROOT / "template"
    if template_dir.is_dir():
        published += [p for p in sorted(template_dir.rglob("*"))
                      if p.is_file() and p.suffix in (".md", ".tsv", ".txt", ".json")]
    local_paths = [
        f"{path.name}: {match.group(0)[:60]}"
        for path in published
        for match in re.finditer(r"(?:/home/|/Users/|[A-Z]:\\\\)\S+", read(path))
    ]
    check("no_local_paths", not local_paths,
          "; ".join(local_paths[:3]) if local_paths else f"{len(published)} files, none")

    # 10j. one source, one fetch: no key repeated across the batch files
    batch_dir = ROOT / "scripts/batches"
    batch_files = sorted(batch_dir.glob("*.txt")) if batch_dir.is_dir() else []
    seen_keys: dict[str, str] = {}
    batch_dups: list[str] = []
    for batch in batch_files:
        for line in read(batch).splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            match = re.search(r"(\d{4}\.\d{4,5})", line.split()[0])
            if match:
                key = "arxiv:" + match.group(1)
            else:
                url = re.search(r"https?://\S+", line)
                if not url:
                    continue
                key = "url:" + re.sub(r"^https?://(www\.)?", "", url.group(0)).rstrip("/").lower()
            if key in seen_keys and seen_keys[key] != batch.name:
                batch_dups.append(f"{key} in {seen_keys[key]} and {batch.name}")
            seen_keys.setdefault(key, batch.name)
    check("batch_dedupe", not batch_dups,
          "; ".join(batch_dups[:3]) if batch_dups
          else f"{len(batch_files)} batches, {len(seen_keys)} keys, no repeats")

    # 10k. every non-comment batch line is one of the three shapes the template documents
    shapes = [re.compile(r"^\d{4}\.\d{4,5}(v\d+)?\s+\S+\s+\S+$"),
              re.compile(r"^web\s+\S+\s+https?://\S+\s+\S+$"),
              re.compile(r"^yt\s+\S+\s+https?://\S+\s+\S+$"),
              re.compile(r"^repo\s+\S+\s+https?://\S+\s+\S+$")]
    bad_lines: list[str] = []
    batch_lines = 0
    for batch in batch_files:
        for i, line in enumerate(read(batch).splitlines(), 1):
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            batch_lines += 1
            if not any(p.match(s) for p in shapes):
                bad_lines.append(f"{batch.name}:{i}")
    check("batch_lines", not bad_lines,
          f"malformed: {bad_lines[:3]}" if bad_lines
          else f"{batch_lines} lines in {len(batch_files)} batches, all documented shapes")

    # 11. artifact cycle stages
    cyc = read(REFS / "artifact-cycle.md")
    stages = [s for s in ("A0", "B0", "A1", "A2", "A3", "A4") if not re.search(rf"### 3\.\d {s}\b", cyc)]
    check("cycle_stages", not stages, f"missing: {stages}" if stages else "A0,B0,A1,A2,A3,A4")

    # 11a-b. the door can orient before it studies, without turning orientation into evidence
    orient = ("### 3.0 O0", "**O0 is not evidence**", "00-orientation.md",
              "1–3 survey or official sources", "skipped")
    orient_missing = [t for t in orient if t not in cyc]
    check("orientation", not orient_missing,
          f"missing: {orient_missing}" if orient_missing
          else "O0: bounded, artefact, not evidence, skip condition")

    # 11b. B0's competitor set is same-class plus at most one adjacent-class row that names its mechanism
    b0 = cyc.split("### 3.2", 1)[1].split("### 3.3", 1)[0] if "### 3.2" in cyc else ""
    adjacent_ok = "adjacent class" in b0 and "mechanism" in b0
    check("b0_adjacent", adjacent_ok,
          "one adjacent-class row, mechanism named" if adjacent_ok
          else "B0 step 1 admits no adjacent-class row with a named mechanism")

    # 11c. a repository is a source with a package and a recipe (storage §1.9)
    storage_text = read(REFS / "storage.md")
    fetch_text = read(ROOT / "scripts/fetch_sources.sh")
    repo_ok = ("### 1.9 Repository sources" in storage_text and "repository/1" in storage_text
               and "fetch_repo" in fetch_text
               and re.search(r"(?m)^\s+repo\)", fetch_text) is not None)
    check("repo_source", bool(repo_ok),
          "repository/1 package + repo recipe" if repo_ok
          else "storage §1.9 or the repo recipe is missing")

    # 11c-b. the snapshot carries the surface a procedure repository keeps its rules in, and a stored
    # snapshot is not mistaken for an installed skill
    check_skills_text = read(ROOT / "scripts/check_skills.sh")
    snap_ok = ("prose surface" in storage_text and "SKILL.md" in storage_text
               and "snapshot_truncated" in storage_text and "*/SKILL.md" in fetch_text
               and "snapshot_truncated" in fetch_text and '"$A"/data/*' in check_skills_text)
    check("repo_snapshot", bool(snap_ok),
          "prose surface (SKILL.md/AGENTS.md), bounded, truncation flag" if snap_ok
          else "storage §1.9 or fetch_sources.sh lost the procedure-surface snapshot")

    # 11d. a cycle takes at most four new sources and closes the queue before it grows
    wip_ok = "at most four new sources" in cyc and "at most three parked rows" in cyc
    check("wip_cap", wip_ok,
          "four-source ceiling, three parked rows" if wip_ok
          else "artifact-cycle.md has no bounded intake")

    # 11e. A5 opens with the sourced practice the change must follow
    impl = read(REFS / "implementation.md")
    practice = ("### 5B The practice the change must follow",
                "Reproduce first", "The new test is not the oracle",
                "Keep the suite green", "Smallest change", "Measure the change")
    impl_ok = all(item in impl for item in practice)
    check("impl_baseline", impl_ok,
          "5B: five sourced rules" if impl_ok
          else "implementation.md §5B is missing a rule")

    # 11f. the workflow map may be authored as Mermaid and rendered to inline SVG
    prop_text = read(REFS / "proposal.md")
    renderer = read(ROOT / "scripts/render_proposal.py")
    mer_ok = ("```mermaid" in prop_text and "mermaid_svg" in renderer
              and "SKIP mermaid" in renderer)
    check("mermaid_map", mer_ok,
          "mermaid block -> inline SVG" if mer_ok
          else "proposal.md or render_proposal.py lost the Mermaid map")

    # 11g. the value gate prices both sides: what a row adds and what it removes
    value_terms = ("The ledger is two-sided.", "carry", "presumed guilty")
    prop_terms = ("The value is a trade, and both sides are written.",)
    value_ok = (all(t in cyc for t in value_terms)
                and all(t in prop_text for t in prop_terms))
    check("value_tradeoff", value_ok,
          "A1/A4 two-sided ledger (adds, removes, carry)" if value_ok
          else "artifact-cycle.md §3.3 or proposal.md §4.8 lost the two-sided value ledger")

    # 11h. the home is decided by a procedure, wired, and instrumented
    home = ("### 5A.1 Where the file goes", "### 5A.2 The wires",
            "three or more", "One script per source is allowed", "fitness function",
            "consumer")
    home_ok = all(t in impl for t in home)
    check("placement_procedure", home_ok,
          "5A.1 home procedure, 5A.2 six wires, scripts, fitness function" if home_ok
          else "implementation.md lost the placement procedure or the wire checklist")

    # 11i. the API call is grounded in the target's pinned source, or marked unverified
    src = ("### 5C The source behind the API", "detect", "fetch", "cite",
           "UNVERIFIED", "surface it")
    src_ok = all(t in impl for t in src)
    check("source_citation", src_ok,
          "5C detect/fetch/implement/cite, unverified flag, conflict surfaced" if src_ok
          else "implementation.md §5C is incomplete")

    # 11i2. a research-sourced change cites its key in the commit and beside the code
    wf = read(ROOT / "SKILLS/agent-repo-workflow/SKILL.md")
    commit_terms = ("## Commit message", "imperative", "Source:", "trailer", "Beside the code")
    commit_missing = [t for t in commit_terms if t not in wf]
    check("commit_msg", not commit_missing,
          f"missing: {commit_missing}" if commit_missing
          else "commit criteria + provenance trailer + code citation")

    # 11i2b. parallel agents isolate in a worktree and merge back into the most-ahead branch
    tree_terms = ("## Parallel agents", "a worktree each", "own worktree", "most-ahead branch",
                  "git worktree remove", "after every")
    tree_missing = [t for t in tree_terms if t not in wf]
    check("worktree_flow", not tree_missing,
          f"missing: {tree_missing}" if tree_missing
          else "worktree per agent, merge back into the most-ahead branch")

    # 11i2c. a third-party checkout is cloned to the shared directory and read, not written
    upstream_terms = ("## A repository you do not own", "REPOS_DIR", "third-parties", "read-only",
                      "ff-only", "second copy", "single-writer checkout")
    upstream_missing = [t for t in upstream_terms if t not in wf]
    check("upstream_checkout", not upstream_missing,
          f"missing: {upstream_missing}" if upstream_missing
          else "clone to $REPOS_DIR/third-parties, read-only, stash scoped")

    # 11i3. the request is routed before the study: deliverable, target artifact, capabilities
    skill_text = read(SKILL)
    intake_terms = ("Route the request first", "artifact(s) to update", "find-skills",
                    "never a source")
    intake_missing = [t for t in intake_terms if t not in skill_text]
    check("intake_route", not intake_missing,
          f"missing: {intake_missing}" if intake_missing
          else "intake: deliverable, target artifact, bounded capability search")

    # 11i4. an office document has its own structural-copy path (anydoc), beside docling's PDF path
    st_text = read(REFS / "storage.md")
    office_terms = ("scripts/doc_to_md.py", "anydoc", "archive-document/1", "`document`")
    office_missing = [t for t in office_terms if t not in st_text]
    office_script = (ROOT / "scripts" / "doc_to_md.py").is_file()
    check("office_doc", not office_missing and office_script,
          f"missing: {office_missing}" if office_missing
          else "storage 1.2: office copy via scripts/doc_to_md.py (anydoc)")

    # 11j. a delegated multi-round mandate is a brief with authority, seam and stop rules
    brief = read(REFS / "upgrade-brief.md")
    brief_terms = ("### 12.3 Decision rights", "| escalate |", "### 12.4 The seam rule",
                   "extension point", "removal path", "### 12.5 The scheduler",
                   "Brakes before accelerators", "cap on consecutive unattended rounds",
                   "decision-ready brief", "### 12.7 The brief, paste-ready")
    brief_missing = [t for t in brief_terms if t not in brief]
    check("upgrade_brief", not brief_missing,
          f"missing: {brief_missing}" if brief_missing
          else "brief: authority, brakes, seam, scheduler, paste-ready block")

    # 11k. a row is executable alone or names its blocker; a wide refactor has its own shape
    graph_terms = ("### 5E The row graph", "frontier", "context pointers",
                   "expand → migrate → contract", "blocked by")
    graph_missing = [t for t in graph_terms if t not in impl]
    check("row_graph", not graph_missing,
          f"missing: {graph_missing}" if graph_missing
          else "5E: frontier, context pointers, expand–contract")

    # 11k2. the guardrails a codebase change must satisfy, each sourced
    guard_terms = ("### 5F Guardrails", "Harmonise", "Do not diverge", "No regression",
                   "Long horizon", "Independent review", "parked, not merged")
    guard_missing = [t for t in guard_terms if t not in impl]
    check("change_guardrails", not guard_missing,
          f"missing: {guard_missing}" if guard_missing
          else "5F: harmonise, scope, no regression, long horizon, review")

    # 11l. the target's glossary and ADRs are read before the surface map
    model_terms = ("GLOSSARY.md", "GLOSSARY-MAP.md", "ADRs", "hard to reverse")
    model_missing = [t for t in model_terms if t not in cyc]
    check("domain_model", not model_missing,
          f"missing: {model_missing}" if model_missing
          else "glossary, glossary map, ADRs, three-condition ADR")

    # 11m. a new object is wired before it is filled, and an orphan is refused
    wire_terms = ("Wire before you fill", "end-to-end path through the public entry point",
                  "reachability", "Orphan rule", "no inbound edge")
    wire_missing = [t for t in wire_terms if t not in impl]
    check("wiring_proof", not wire_missing,
          f"missing: {wire_missing}" if wire_missing
          else "wire-first, e2e path, reachability command, orphan rule")

    # 11n. A0 names the assembly point and a reference path the new object can join
    root_terms = ("the composition root", "existing feature's call path")
    root_missing = [t for t in root_terms if t not in cyc]
    check("composition_root", not root_missing,
          f"missing: {root_missing}" if root_missing
          else "composition root + reference call path in the code surface map")

    # 11o. the purpose survives the gates: the entrypoint states it, B0 decomposes it, the value
    # gate prices it in two lanes, the mandate gates and chains, the closure reconciles against it
    closure_text = read(REFS / "implementation-closure.md")
    sense_terms = [
        ("SKILL.md", skill, "## 0. The purpose test"),
        ("SKILL.md", skill, "brought to the frontier"),
        ("artifact-cycle.md", cyc, "Decompose every family into its techniques"),
        ("artifact-cycle.md", cyc, "each technique its own verdict"),
        ("artifact-cycle.md", cyc, "frontier-parity lane"),
        ("artifact-cycle.md", cyc, "A mandate is already a gate"),
        ("artifact-cycle.md", cyc, "named external blocker"),
        ("artifact-cycle.md", cyc, "Cycles chain until the mandate is saturated"),
        ("proposal.md", prop_text, "frontier-parity"),
        ("proposal.md", prop_text, "named external blocker"),
        ("implementation-closure.md", closure_text, "mandate reconciliation"),
        ("implementation-closure.md", closure_text, "Anti-triviality"),
        ("implementation-closure.md", closure_text, "sense questions"),
        ("self-improvement.md", read(REFS / "self-improvement.md"),
         "closure reconciles mandate and outcome"),
    ]
    sense_missing = [f"{f}: {t}" for f, text, t in sense_terms if t not in text]
    check("mandate_sense", not sense_missing,
          f"missing: {sense_missing}" if sense_missing
          else "purpose test, technique decomposition, two lanes, mandate gate, chaining, reconciliation")

    # 11p. the third door exists: the entrypoint routes it, §13 owns it, the S-G gates are named
    si_text = read(REFS / "synthetic-input.md")
    si_door = ("synthetic input" in skill and "§13" in skill
               and "| **synthetic input** |" in skill)
    si_gates = all(g in si_text for g in ("**S-G1:**", "**S-G2 (coverage):**", "**S-G3:**"))
    si_stages = all(s in si_text for s in ("### 13.0 X0", "### 13.1 X1", "### 13.2 X2", "### 13.3 X3"))
    si_coverage = all(p in si_text for p in (
        "the cap is pace, not scope", "cycles **concatenate inside the same",
        "coverage is total"))
    check("synthetic_input", si_door and si_gates and si_stages and si_coverage,
          "door row + §13 stages + S-G1..S-G3 + total-coverage clause" if si_door and si_gates and si_stages and si_coverage
          else f"door={si_door} gates={si_gates} stages={si_stages} coverage={si_coverage}")

    # 11q. the executor annex exists: §14 present, the brief-package rule stated
    ea_text = read(REFS / "executor-annex.md")
    ea_missing = [t for t in (
        "### 14.1 Roles", "### 14.2 The brief package", "### 14.3 Worktree per topic",
        "### 14.4 The report is a claim", "### 14.5 Merges and closure stay singular",
        "### 14.6 The method update is its own parallel workstream",
        "run **in parallel** with the topics",
        "**A brief that passes only a summary invalidates the verdict.**")
        if t not in ea_text]
    check("executor_annex", not ea_missing and "§14" in skill,
          f"missing: {ea_missing}" if ea_missing else "§14 roles, package rule, worktree, claim, merges, method-update workstream")

    # 12. store-map: seven gate commands in §5, all present
    sm = read(REFS / "store-map.md")
    gate_block = sm.split("# 5. the seven gates", 1)[1] if "# 5. the seven gates" in sm else ""
    gate_block = gate_block.split("# 6.", 1)[0]
    gate_lines = [l for l in gate_block.splitlines() if re.match(r"\s*(bash|python3) scripts/", l)]
    gate_scripts = [re.search(r"scripts/([A-Za-z0-9_./-]+\.(?:py|sh))", l).group(1) for l in gate_lines]
    gate_absent = [g for g in gate_scripts if not (ROOT / "scripts" / g).exists()]
    gate_checks = all("--check" in l or "check_" in l for l in gate_lines)
    check("store_map_gates", len(gate_lines) == 7 and len(set(gate_scripts)) == 7
          and not gate_absent and gate_checks
          and "scripts/test_check_sources.py" in gate_block
          and "scripts/check_sources.py" in gate_block,
          f"{len(gate_lines)} gates, distinct={len(set(gate_scripts))}, checks={gate_checks}, absent={gate_absent}")

    # 13. question track stages
    qt = read(REFS / "question-track.md")
    qt_missing = [t for t in ("T0", "T2", "T4", "T5", "T6", "T7", "T8") if t not in qt]
    check("question_track_stages", not qt_missing, f"missing: {qt_missing}" if qt_missing else "T0,T2,T4-T8")

    # 14. README names every published face
    rd = read(README)
    faces = ["SKILLS/", "scripts/", "template/", "SCOPE.md"]
    rd_missing = [f for f in faces if f not in rd]
    check("readme_faces", not rd_missing, f"missing: {rd_missing}" if rd_missing else "all named")

    # 15. no path that this repository removed survives in the published docs
    removed = ["config/", "template/tree.txt", "template/README.md", "WORKFLOW.md",
               "SKILLS/anchored-research", "SKILLS/ingest-arxiv-pdfs", "data/_transcripts/"]
    stale = []
    for name, text in (("README.md", rd), ("SCOPE.md", read(ROOT / "SCOPE.md")), ("SKILL.md", skill),
                       *[(f"references/{n}", read(REFS / n)) for n in ref_names]):
        hits = [p for p in removed if p in text]
        if hits:
            stale.append(f"{name}:{hits}")
    check("stale_paths", not stale, f"removed path named: {stale}" if stale else "none")

    # 16. LF, no BOM
    bad = []
    for p in [SKILL, *[REFS / n for n in ref_names], README]:
        b = p.read_bytes()
        if b.startswith(b"\xef\xbb\xbf") or b"\r\n" in b:
            bad.append(p.name)
    check("lf_no_bom", not bad, f"CRLF/BOM: {bad}" if bad else "LF, no BOM")

    # 17. Markdown tables use spaced separators, so every renderer shows the same table
    compact = []
    pages = [README, ROOT / "SCOPE.md", SKILL, *[REFS / n for n in ref_names],
             *sorted(HISTORY.glob("*.md"))]
    for p in pages:
        for i, line in enumerate(read(p).splitlines(), 1):
            if re.match(r"^\|[\s:\-|]+\|$", line) and "---" in line and " --- " not in line:
                compact.append(f"{p.name}:{i}")
    check("markdown_tables", not compact,
          f"compact separators: {compact}" if compact else f"all spaced in {len(pages)} files")

    # metrics
    proc_files = [SKILL, *[REFS / n for n in ref_names]]
    total_lines = sum(len(read(p).splitlines()) for p in proc_files)
    question_set = [SKILL, REFS / "question-track.md", REFS / "storage.md", REFS / "report.md",
                    REFS / "templates.md", REFS / "store-map.md"]
    artifact_set = [SKILL, REFS / "artifact-cycle.md", REFS / "storage.md", REFS / "proposal.md",
                    REFS / "report.md", REFS / "templates.md", REFS / "store-map.md",
                    REFS / "verifier.md", REFS / "implementation-closure.md"]
    q_lines = sum(len(read(p).splitlines()) for p in question_set)
    a_lines = sum(len(read(p).splitlines()) for p in artifact_set)
    si_lines = len(read(SKILL).splitlines()) + len(read(REFS / "self-improvement.md").splitlines())

    long_lines: Counter[str] = Counter()
    for p in proc_files:
        seen = set()
        for line in read(p).splitlines():
            norm = re.sub(r"\s+", " ", line.strip())
            if len(norm) > 80 and norm not in seen:
                long_lines[norm] += 1
                seen.add(norm)
    dup = sorted((n, l) for l, n in long_lines.items() if n > 1)

    # duplicated 8-word shingles across reference files: a proxy for one fact in two homes
    shingle_owner: dict[tuple[str, ...], set[str]] = {}
    for p in proc_files:
        words = re.findall(r"[a-z0-9]+", read(p).lower())
        for i in range(len(words) - 7):
            shingle_owner.setdefault(tuple(words[i:i + 8]), set()).add(p.name)
    dup_shingles = sum(1 for owners in shingle_owner.values() if len(owners) > 1)

    # 19. duplication budget: 20 after I3, tightened to 10 in I31 (measured 4)
    check("duplication_budget", dup_shingles <= 10, f"{dup_shingles} shingles (budget 10)")

    # 19b. cost ceilings: a gain fits the budget, or the next iteration compresses first
    # I55 (2026-12-08): raised once for the office-document path, reason in
    # `.agent/gates/2026-12-08_i55-cost-ceiling.md`.
    # v92 (2026-12-15): raised once for the digested change skills, reason in
    # `.agent/gates/2026-12-15_v92-cost-ceiling.md`.
    # I56 (2026-12-22): raised once for the purpose rewrite (purpose test, technique
    # decomposition, two value lanes, mandate reconciliation), reason in
    # `.agent/gates/2026-12-22_i56-cost-ceiling.md`.
    # I57 (2026-12-23): raised once for the third door (synthetic input §13, the
    # executor annex §14, the entrypoint's door row and run sheet), reason in
    # `.agent/gates/2026-12-23_i57-cost-ceiling.md`.
    ceilings = {"procedure": 2600, "question": 960, "artifact": 1580, "self_improvement": 510}
    measured = {"procedure": total_lines, "question": q_lines, "artifact": a_lines,
                "self_improvement": si_lines}
    over = [f"{k} {v}>{ceilings[k]}" for k, v in measured.items() if v > ceilings[k]]
    check("cost_budget", not over,
          "; ".join(over) if over
          else f"{total_lines}/{ceilings['procedure']} lines, {dup_shingles}/10 shingles")

    # 19b. every hard rule names the instrument that fails when it breaks, and the instrument resolves
    si_text = read(REFS / "self-improvement.md")
    rule_table: list[tuple[str, str]] = []
    if "### I.13" in si_text:
        for line in si_text.split("### I.13", 1)[1].splitlines():
            if line.startswith("|"):
                cells = [c.strip().replace("`", "") for c in line.strip().strip("|").split("|")]
                if len(cells) == 2 and cells[0] != "rule" and not cells[0].startswith("---"):
                    rule_table.append((cells[0], cells[1]))
    want = ["one copy per source", "register first", "no copy, no number",
            "generated files never hand-edited", "append-only payload", "no secrets",
            "six report fields", "report target and 8–10 TL;DR bullets",
            "procedure is the text", "gates before done", "A1 has no seed quota",
            "A4 value case or NO_PROPOSAL"]
    have = [rule for rule, _ in rule_table]
    rule_bad = [f"missing rule: {r}" for r in want if r not in have]
    known = {n for n, _, _ in checks}
    for rule, inst in rule_table:
        for part in (p.strip() for p in inst.split(",")):
            if part == "judgement":
                continue
            m = re.fullmatch(r"(check|gate|script):(.+)", part)
            if not m:
                rule_bad.append(f"{rule}: {part!r} is not check:/gate:/script:/judgement")
            elif m.group(1) == "check" and m.group(2) not in known:
                rule_bad.append(f"{rule}: no check named {m.group(2)}")
            elif m.group(1) == "gate":
                lo, _, hi = m.group(2).partition("-")
                nums = [int(x) for x in (lo, hi or lo) if x.isdigit()]
                if len(nums) != 2 or not (1 <= nums[0] <= nums[1] <= 7):
                    rule_bad.append(f"{rule}: gate {m.group(2)} is not inside 1-7")
            elif m.group(1) == "script" and not (ROOT / "scripts" / m.group(2)).exists():
                rule_bad.append(f"{rule}: no script {m.group(2)}")
    judged = sum(1 for _, inst in rule_table if inst == "judgement")
    check("rule_coverage", not rule_bad,
          "; ".join(rule_bad) if rule_bad else f"{len(rule_table)} rules, {judged} judgement")

    # 20. drift audit (only with --probes): mutations must fail, a meaning-preserving edit must not
    if "--probes" in sys.argv:
        probes_ok, probes_detail = run_probes()
        check("drift_probe_suite", probes_ok, probes_detail)

    passed = sum(1 for _, ok, _ in checks if ok)
    total = len(checks)
    out = {
        "source": str(SKILL),
        "checks": [{"name": n, "pass": ok, "detail": d} for n, ok, d in checks],
        "score": {"passed": passed, "total": total, "ratio": round(passed / total, 3)},
        "metrics": {
            "procedure_lines": total_lines,
            "question_door_min_lines": q_lines,
            "artifact_door_min_lines": a_lines,
            "self_improvement_min_lines": si_lines,
            "duplicated_long_lines": len(dup),
            "duplicated_8word_shingles": dup_shingles,
        },
    }

    if "--json" in sys.argv:
        print(json.dumps(out, indent=2))
    elif "--dupes" in sys.argv:
        for phrase, owners in sorted(shingle_owner.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            if len(owners) > 1:
                print(f"{len(owners)} {' '.join(phrase)}  <= {sorted(owners)}")
    else:
        for n, ok, d in checks:
            print(f"{'PASS' if ok else 'FAIL'} {n:26} {d}")
        print(f"\nscore {passed}/{total} = {passed / total:.2f}")
        print(f"procedure_lines={total_lines} question_door_min_lines={q_lines} "
              f"artifact_door_min_lines={a_lines} self_improvement_min_lines={si_lines} "
              f"duplicated_long_lines={len(dup)} duplicated_8word_shingles={dup_shingles}")
    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
