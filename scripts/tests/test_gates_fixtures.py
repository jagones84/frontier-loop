"""Fixture tests for the two gate behaviours added on 2026-11-09.

T4  render_cycles derives `proposed` -> `closed` from the `closure:` front-matter key.
T5  check_sources fails a pointer into the removed `data/_transcripts/` tree, while still tolerating
    an absent payload under `sources/urls/` (the gitignored, rebuildable part).

Each fixture copies the real script into a temporary root, because both derive ROOT from their own
location. Nothing under the archive is written.

    python3 scripts/tests/test_gates_fixtures.py
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
passed = 0
failed = 0


def install(root: Path, *names: str) -> None:
    """Copy a real script and the shared `lib/` into a temporary root."""
    (root / "scripts").mkdir(parents=True, exist_ok=True)
    for name in names:
        shutil.copy(SCRIPTS / name, root / "scripts" / name)
    shutil.copytree(SCRIPTS / "lib", root / "scripts" / "lib", dirs_exist_ok=True)


def ok(name):
    global passed
    passed += 1
    print("PASS", name)


def no(name, detail=""):
    global failed
    failed += 1
    print("FAIL", name, detail)


def run(root, script, *args):
    return subprocess.run([sys.executable, str(Path(root) / "scripts" / script), *args],
                          capture_output=True, text=True)


# --- T4: the cycle ledger can say `closed` ------------------------------------
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    install(root, "render_cycles.py")
    reports = root / "data" / "A" / "B" / "reports"
    reports.mkdir(parents=True)
    report = reports / "2026-11-09_x.md"
    head = ("---\ndate: 2026-11-09\nanchor: T/.agent/docs/research/x-anchor.md\n"
            "target: T\nproposal: T/.agent/docs/proposals/x.md\n")
    report.write_text(head + "---\n\n# x\n", encoding="utf-8")

    first = run(root, "render_cycles.py")
    ledger = (root / "data" / "CYCLES.tsv").read_text(encoding="utf-8")
    row = [line for line in ledger.splitlines() if line.startswith("2026-11-09")][0].split("\t")
    if first.returncode == 0 and len(row) == 7 and row[5] == "proposed" and row[6] == "none":
        ok("T4 open cycle -> proposed / closure none")
    else:
        no("T4 open cycle", f"rc={first.returncode} row={row}")

    report.write_text(head + "closure: T/.agent/docs/research/x-closure.md\n---\n\n# x\n",
                      encoding="utf-8")
    second = run(root, "render_cycles.py")
    check = run(root, "render_cycles.py", "--check")
    ledger = (root / "data" / "CYCLES.tsv").read_text(encoding="utf-8")
    row = [line for line in ledger.splitlines() if line.startswith("2026-11-09")][0].split("\t")
    if second.returncode == 0 and row[5] == "closed" and row[6].endswith("x-closure.md"):
        ok("T4 closure key -> closed + path")
    else:
        no("T4 closure key", f"row={row}")
    if check.returncode == 0 and "is current" in check.stdout:
        ok("T4 --check agrees with the render")
    else:
        no("T4 --check", check.stdout + check.stderr)

# --- T5a: a pointer into the removed transcript tree fails ---------------------
REG_HEAD = ("# SOURCES\n\n| key | type | source | canonical url | local copy | acquired via | "
            "used by | status |\n|---|---|---|---|---|---|---|---|\n")
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    install(root, "check_sources.py")
    (root / "scripts" / "batches").mkdir(parents=True, exist_ok=True)
    (root / "scripts" / "batches" / "b.txt").write_text("x\n", encoding="utf-8")
    (root / "data").mkdir()
    (root / "SOURCES.md").write_text(
        REG_HEAD + "| S-2026-11-09-001 | transcript | t | https://example.com/x | "
        "`data/_transcripts/A/x.txt` | scripts/batches/b.txt | r | verified |\n",
        encoding="utf-8")
    done = run(root, "check_sources.py")
    if done.returncode == 1 and "removed transcript tree" in done.stdout:
        ok("T5a removed-tree pointer fails")
    else:
        no("T5a removed-tree pointer", f"rc={done.returncode} out={done.stdout[-200:]}")

# --- T5b: an absent payload under sources/urls stays tolerated ----------------
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    install(root, "check_sources.py")
    (root / "scripts" / "batches").mkdir(parents=True, exist_ok=True)
    (root / "scripts" / "batches" / "b.txt").write_text("x\n", encoding="utf-8")
    (root / "data").mkdir()
    (root / "SOURCES.md").write_text(
        REG_HEAD + "| S-2026-11-09-002 | paper | p | https://example.com/p | "
        "`data/A/B/sources/urls/x/x.txt` | scripts/batches/b.txt | r | verified |\n",
        encoding="utf-8")
    done = run(root, "check_sources.py")
    if done.returncode == 0 and "payload_paths_absent=1" in done.stdout:
        ok("T5b absent payload counted, not failed")
    else:
        no("T5b absent payload", f"rc={done.returncode} out={done.stdout[-200:]}")

print(f"RESULT pass={passed} fail={failed}")
sys.exit(0 if failed == 0 else 1)
