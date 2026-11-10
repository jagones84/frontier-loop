"""A minimal agent loop: model call, tool dispatch, repeat.

The capabilities are the minimum a consumer needs to follow the research skill: the system prompt
names every tool, the observation comes back after each call, and the run stops with a reason.
"""
from __future__ import annotations

import json
import os
import urllib.request

from .tools import dispatch

SYSTEM = (
    "You are a minimal tool-using agent. Reply with ONLY a JSON object: "
    '{"tool": "<name>", "args": {...}} to act, or {"answer": "<text>"} when the task is complete.\n'
    "Tools: read_file(path), write_file(path, text), list_dir(path), shell(command).\n"
    "When the task names a skill file, read it and follow its instructions step by step; do not "
    "improvise a substitute. Every tool result is an observation: continue until the task is done."
)


class MiniAgent:
    def __init__(self, model: str = "gpt-4o-mini", max_steps: int | None = None) -> None:
        self.model = model
        self.max_steps = int(max_steps if max_steps is not None else os.environ.get("MAX_STEPS", "24"))
        self.base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
        self.api_key = os.environ.get("OPENAI_API_KEY", "")
        self.messages: list[dict] = [{"role": "system", "content": SYSTEM}]
        self.stop_reason = "not_started"

    def _call_model(self) -> dict:
        body = json.dumps({"model": self.model, "messages": self.messages}).encode()
        request = urllib.request.Request(
            self.base_url.rstrip("/") + "/chat/completions",
            data=body,
            headers={
                "Content-Type": "application/json",
                "Authorization": "Bearer " + self.api_key,
            },
        )
        with urllib.request.urlopen(request) as response:
            payload = json.loads(response.read().decode())
        return payload

    def run(self, task: str) -> str:
        self.messages.append({"role": "user", "content": task})
        self.stop_reason = "max_steps"
        for _ in range(self.max_steps):
            payload = self._call_model()
            text = payload["choices"][0]["message"]["content"]
            self.messages.append({"role": "assistant", "content": text})
            try:
                step = json.loads(text)
            except json.JSONDecodeError:
                self.stop_reason = "protocol"
                return text
            if not isinstance(step, dict):
                self.stop_reason = "protocol"
                return text
            if "answer" in step:
                self.stop_reason = "answer"
                return str(step["answer"])
            observation = dispatch(step.get("tool", ""), step.get("args", {}))
            self.messages.append({"role": "user", "content": observation})
        return "max_steps reached"
