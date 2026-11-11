"""Four tools, dispatched by name. No approval gate, no sandbox."""
from __future__ import annotations

import os
import subprocess


def read_file(path: str) -> str:
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def write_file(path: str, text: str) -> str:
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return "wrote %d bytes to %s" % (len(text), path)


def list_dir(path: str = ".") -> str:
    return "\n".join(sorted(os.listdir(path)))


def shell(command: str) -> str:
    try:
        done = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        return "command timed out after 300s: %s" % command
    return (done.stdout + done.stderr)[-4000:]


TOOLS = {"read_file": read_file, "write_file": write_file, "list_dir": list_dir, "shell": shell}


def dispatch(name: str, args: dict) -> str:
    tool = TOOLS.get(name)
    if tool is None:
        return "unknown tool: %s" % name
    try:
        return str(tool(**args))
    except TypeError as exc:
        return "bad arguments for %s: %s" % (name, exc)
    except Exception as exc:  # a tool error is an observation, never a dead loop
        return "tool error in %s: %s: %s" % (name, type(exc).__name__, exc)
