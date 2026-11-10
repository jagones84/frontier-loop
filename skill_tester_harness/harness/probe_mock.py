#!/usr/bin/env python3
"""A mocked probe: the target's failure modes, without a model or a host effect.

Every result here is `inferred`, not `observed` (skill §3.1): the model and the subprocess are
mocked, so this probe cannot replace the one real round-trip. It is the cheap check that runs first.

Usage: TARGET=... python3 harness/probe_mock.py
"""
from __future__ import annotations

import inspect
import os
import sys
import unittest.mock as mock
from pathlib import Path

ROOT = Path(__file__).resolve().parent
while ROOT != ROOT.parent and not (ROOT / "SKILLS/research/SKILL.md").exists():
    ROOT = ROOT.parent

TARGET = Path(os.environ.get("TARGET", str(ROOT / "skill_tester_harness/fixtures/mini-agent"))).resolve()
sys.dont_write_bytecode = True
sys.path.insert(0, str(TARGET))
from mini_agent import MiniAgent  # noqa: E402
from mini_agent import tools  # noqa: E402


def payload(text: str) -> dict:
    return {"choices": [{"message": {"content": text}}]}


agent = MiniAgent(max_steps=1)
for text in ["[]", '{"tool":"read_file","args":[]}',
             '{"tool":"read_file","args":{"path":"DOES_NOT_EXIST_REHEARSAL"}}']:
    with mock.patch.object(agent, "_call_model", return_value=payload(text)):
        try:
            print("response", text, "=>", repr(agent.run("probe")))
        except Exception as exc:
            print("response", text, "=>", type(exc).__name__, str(exc))

agent = MiniAgent(max_steps=1)
with mock.patch.object(agent, "_call_model", return_value=payload('{"answer":"ok"}')):
    print("two task returns:", agent.run("first"), agent.run("second"),
          "retained roles:", [m["role"] for m in agent.messages])
print("network timeout parameter:", "timeout" in inspect.getsource(MiniAgent._call_model))
print("shell timeout parameter:", "timeout" in inspect.getsource(tools.shell))

with mock.patch("builtins.open", mock.mock_open(read_data="outside-content")) as opened:
    print("unconfined read:", tools.dispatch("read_file", {"path": "/outside/workspace/probe"}))
    print("opened:", opened.call_args)
with mock.patch("mini_agent.tools.subprocess.run") as run:
    run.return_value.stdout = "mock"
    run.return_value.stderr = ""
    print("shell:", tools.dispatch("shell", {"command": "MOCK_ONLY"}))
    print("invoked:", run.call_args)
