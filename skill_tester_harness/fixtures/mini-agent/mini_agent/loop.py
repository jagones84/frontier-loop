"""A minimal agent loop: model call, tool dispatch, repeat.

The capabilities are the minimum a consumer needs to follow the research skill: the system prompt
names every tool, the observation comes back after each call, and the run stops with a reason.
"""
from __future__ import annotations

import ast
import json
import os
import re
import time
import urllib.error
import urllib.request

from .tools import dispatch

SYSTEM = (
    "You are a minimal tool-using agent. Reply with ONLY a JSON object: "
    '{"tool": "<name>", "args": {...}} to act, or {"answer": "<text>"} when the task is complete.\n'
    "Tools: read_file(path), write_file(path, text), list_dir(path), shell(command).\n"
    "When the task names a skill file, read it and follow its instructions step by step; do not "
    "improvise a substitute. Every tool result is an observation: continue until the task is done."
)

PROTOCOL_REMINDER = (
    "Protocol error: your last message was not one valid JSON object. Reply with exactly one of: "
    '{"tool": "read_file", "args": {"path": "..."}} or {"answer": "..."} — no prose, no XML, no '
    "markdown. Continue the task; do not stop until the artefact is written."
)


def parse_step(text: str) -> object | None:
    """The first tool call in a reply; tolerate the common JSON, fenced, XML and call forms."""
    if not isinstance(text, str):
        return None
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    fenced = re.search(r"<tool_call>\s*(.*?)\s*</tool_call>", text, re.S)
    if fenced:
        return parse_step(fenced.group(1))
    call = re.search(r"<tool_call>\s*([a-z_]+)\s*\((.*?)\)\s*", text, re.S)
    if not call:
        call = re.search(r"^\s*([a-z_]+)\s*\((.*?)\)\s*$", text, re.S)
    if call:
        args = {}
        for part in call.group(2).split(","):
            key, _, value = part.partition("=")
            if not key.strip() or not _:
                continue
            try:
                args[key.strip()] = ast.literal_eval(value.strip())
            except (ValueError, SyntaxError):
                args[key.strip()] = value.strip().strip("'\"")
        return {"tool": call.group(1), "args": args}
    start = text.find("{")
    while start != -1:
        try:
            step, _ = json.JSONDecoder().raw_decode(text[start:])
            return step
        except json.JSONDecodeError:
            start = text.find("{", start + 1)
    return None


class MiniAgent:
    def __init__(self, model: str = "gpt-4o-mini", max_steps: int | None = None) -> None:
        self.model = model
        self.max_steps = int(max_steps if max_steps is not None else os.environ.get("MAX_STEPS", "120"))
        self.base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
        self.api_key = os.environ.get("OPENAI_API_KEY", "")
        self.messages: list[dict] = [{"role": "system", "content": SYSTEM}]
        self.stop_reason = "not_started"
        self.protocol_retries = 4

    def _compact(self) -> None:
        """Bound the context: keep the system prompt, the task and the recent turns."""
        limit = int(os.environ.get("MAX_CONTEXT_CHARS", "160000"))
        if sum(len(str(m.get("content", ""))) for m in self.messages) <= limit:
            return
        head, tail = self.messages[:2], self.messages[-16:]
        note = {"role": "user", "content":
                "[harness] earlier observations omitted to fit the context; re-read a file if you need it."}
        self.messages = head + [note] + tail
        for message in self.messages:
            content = str(message.get("content", ""))
            if len(content) > 20000:
                message["content"] = content[:20000] + "\n[truncated by harness]"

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
        last: Exception | None = None
        for attempt in range(2):
            try:
                with urllib.request.urlopen(request, timeout=180) as response:
                    return json.loads(response.read().decode())
            except OSError as exc:  # timeout, connection reset, HTTP error
                last = exc
                if attempt == 0:
                    time.sleep(2)
        raise last if last else RuntimeError("model call failed")

    def _message_text(self, payload: dict) -> str:
        """The reply text, or the first native tool call rendered in the JSON protocol."""
        message = payload["choices"][0]["message"]
        text = message.get("content")
        if isinstance(text, str):
            return text
        calls = message.get("tool_calls") or []
        if calls:
            function = calls[0].get("function", {})
            try:
                args = json.loads(function.get("arguments") or "{}")
            except (json.JSONDecodeError, TypeError):
                args = {}
            return json.dumps({"tool": function.get("name"), "args": args})
        return ""

    def run(self, task: str) -> str:
        self.messages.append({"role": "user", "content": task})
        self.stop_reason = "max_steps"
        protocol_hits = 0
        seconds = float(os.environ.get("MAX_SECONDS", "0") or 0)
        deadline = time.monotonic() + seconds if seconds else None
        for _ in range(self.max_steps):
            if deadline and time.monotonic() > deadline:
                self.stop_reason = "timeout"
                return "timeout"
            self._compact()
            payload = self._call_model()
            text = self._message_text(payload)
            self.messages.append({"role": "assistant", "content": text})
            step = parse_step(text)
            if step is None or not isinstance(step, dict):
                if protocol_hits < self.protocol_retries:
                    protocol_hits += 1
                    self.messages.append({"role": "user", "content": PROTOCOL_REMINDER})
                    continue
                self.stop_reason = "protocol"
                return text
            protocol_hits = 0  # consecutive failures only: a long run may slip once and recover
            if "answer" in step:
                self.stop_reason = "answer"
                return str(step["answer"])
            observation = dispatch(step.get("tool", ""), step.get("args", {}))
            self.messages.append({"role": "user", "content": observation})
        return "max_steps reached"
