"""A minimal agent loop: model call, tool dispatch, repeat."""
from __future__ import annotations

import json
import os
import urllib.request

from .tools import dispatch

SYSTEM = (
    "You are a coding agent. Answer with a JSON object: "
    '{"tool": "<name>", "args": {...}} or {"answer": "<text>"}.'
)


class MiniAgent:
    def __init__(self, model: str = "gpt-4o-mini", max_steps: int = 8) -> None:
        self.model = model
        self.max_steps = max_steps
        self.base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
        self.api_key = os.environ.get("OPENAI_API_KEY", "")
        self.messages: list[dict] = [{"role": "system", "content": SYSTEM}]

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
        for _ in range(self.max_steps):
            payload = self._call_model()
            text = payload["choices"][0]["message"]["content"]
            self.messages.append({"role": "assistant", "content": text})
            try:
                step = json.loads(text)
            except json.JSONDecodeError:
                return text
            if "answer" in step:
                return step["answer"]
            observation = dispatch(step.get("tool", ""), step.get("args", {}))
            self.messages.append({"role": "user", "content": observation})
        return "max_steps reached"
