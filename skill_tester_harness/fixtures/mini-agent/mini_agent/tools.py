"""Three tools, dispatched by name. No approval gate, no sandbox."""
from __future__ import annotations

import subprocess


def read_file(path: str) -> str:
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def write_file(path: str, text: str) -> str:
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return "wrote %d bytes to %s" % (len(text), path)


def shell(command: str) -> str:
    done = subprocess.run(command, shell=True, capture_output=True, text=True)
    return (done.stdout + done.stderr)[-4000:]


TOOLS = {"read_file": read_file, "write_file": write_file, "shell": shell}


def dispatch(name: str, args: dict) -> str:
    tool = TOOLS.get(name)
    if tool is None:
        return "unknown tool: %s" % name
    try:
        return tool(**args)
    except TypeError as exc:
        return "bad arguments for %s: %s" % (name, exc)
