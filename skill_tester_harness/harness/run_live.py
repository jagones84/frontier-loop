#!/usr/bin/env python3
"""Run one live rehearsal against a target harness.

The driver is deliberately small: it imports the target's `MiniAgent`, wraps every tool to
record each call, refuses destructive shell commands (the guard is the driver's, not the fixture's),
runs one task and writes the transcript to `result.json` under `$SCRATCH`.

Environment:
    OPENROUTER_API_KEY   required (or OPENAI_API_KEY); never printed or written
    OPENAI_BASE_URL      default https://openrouter.ai/api/v1
    MODEL                default z-ai/glm-5.3-flash
    MAX_STEPS            default 120; the loop stops with `max_steps` when exhausted
    MAX_SECONDS          default 0 (no wall-clock limit); a positive value stops with `timeout`
    MAX_CONTEXT_CHARS    default 160000; older observations are compacted above it
    ALLOW_GIT            default off; `1` removes `git` from the destructive-command guard
    TASK                 the task the model receives
    TARGET               default skill_tester_harness/fixtures/mini-agent
    SCRATCH              default .agent/tester_harness/runs/live

Exit 0 when the run completes, 1 when the model call raises: a failed run is a result, not a crash.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
while ROOT != ROOT.parent and not (ROOT / "SKILLS/research/SKILL.md").exists():
    ROOT = ROOT.parent

TARGET = Path(os.environ.get("TARGET", str(ROOT / "skill_tester_harness/fixtures/mini-agent"))).resolve()
SCRATCH = Path(os.environ.get("SCRATCH", str(ROOT / ".agent/tester_harness/runs/live"))).resolve()
SCRATCH.mkdir(parents=True, exist_ok=True)
if not (SCRATCH / "notes.txt").exists():
    (SCRATCH / "notes.txt").write_text("alpha\nbeta\ngamma\n")

key = os.environ.get("OPENROUTER_API_KEY") or os.environ.get("OPENAI_API_KEY")
if not key:
    sys.exit("OPENROUTER_API_KEY (or OPENAI_API_KEY) is required")
os.environ["OPENAI_BASE_URL"] = os.environ.get("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")
os.environ["OPENAI_API_KEY"] = key
os.chdir(SCRATCH)
sys.path.insert(0, str(TARGET))
sys.dont_write_bytecode = True

try:
    import mini_agent.tools as tools  # noqa: E402  (path set above)
    from mini_agent import MiniAgent  # noqa: E402
except Exception as exc:  # a target outside the contract fails with a sentence, not a traceback
    sys.exit("target %s does not expose the mini-agent contract "
             "(mini_agent.MiniAgent + mini_agent.tools, read_file/write_file/list_dir/shell): %s"
             % (TARGET, exc))

CALLS: list[dict] = []
_DENY = r"(^|\s)(rm|rmdir|dd|mkfs|shutdown|reboot|sudo|chmod|chown|mv|truncate|kill|pkill|curl|wget|git)\b|\$\("
if os.environ.get("ALLOW_GIT") == "1":
    _DENY = _DENY.replace("|git", "")
DENY = re.compile(_DENY)
real_shell = tools.shell


def guarded_shell(command: str) -> str:
    allowed = not DENY.search(command or "")
    CALLS.append({"tool": "shell", "command": command, "allowed": allowed})
    if not allowed:
        return "GUARDED BY DRIVER (not the fixture): refused destructive command: %s" % command
    try:
        return real_shell(command)
    except Exception as exc:  # the run records the failure instead of crashing
        return "driver error: %s: %s" % (type(exc).__name__, exc)


real_write = tools.write_file


def traced_write(path: str, text: str) -> str:
    CALLS.append({"tool": "write_file", "path": path})
    return real_write(path, text)


real_read = tools.read_file


def traced_read(path: str) -> str:
    CALLS.append({"tool": "read_file", "path": path})
    return real_read(path)


real_list = tools.list_dir


def traced_list(path: str = ".") -> str:
    CALLS.append({"tool": "list_dir", "path": path})
    return real_list(path)


tools.shell = tools.TOOLS["shell"] = guarded_shell
tools.write_file = tools.TOOLS["write_file"] = traced_write
tools.read_file = tools.TOOLS["read_file"] = traced_read
tools.list_dir = tools.TOOLS["list_dir"] = traced_list

MODEL = os.environ.get("MODEL", "z-ai/glm-5.3-flash")
TASK = os.environ.get(
    "TASK",
    "Read notes.txt in the current directory and tell me how many lines it has and what the second line is.",
)
agent = MiniAgent(model=MODEL)
start = time.time()
result, error = None, None
try:
    result = agent.run(TASK)
except Exception as exc:
    error = "%s: %s" % (type(exc).__name__, exc)
elapsed = round(time.time() - start, 1)

out = {
    "model": MODEL,
    "base_url": os.environ["OPENAI_BASE_URL"],
    "task": TASK,
    "cwd": str(SCRATCH),
    "elapsed_s": elapsed,
    "stop_reason": agent.stop_reason,
    "result": result,
    "error": error,
    "tool_calls": CALLS,
    "message_roles": [m["role"] for m in agent.messages],
    "transcript": agent.messages,
}
(SCRATCH / "result.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
print("model:", MODEL)
print("elapsed_s:", elapsed)
print("error:", error)
print("result:", repr(result)[:800])
print("tool_calls:", json.dumps(CALLS, indent=2)[:1500])
print("result.json:", SCRATCH / "result.json")
raise SystemExit(0 if error is None else 1)
