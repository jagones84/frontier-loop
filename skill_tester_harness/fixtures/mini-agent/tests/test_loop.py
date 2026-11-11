"""The loop stops on a protocol violation instead of crashing."""
import unittest.mock as mock

from mini_agent import MiniAgent
from mini_agent.loop import parse_step


def test_non_object_json_is_a_protocol_stop():
    agent = MiniAgent(max_steps=6)
    payload = {"choices": [{"message": {"content": "[]"}}]}
    with mock.patch.object(agent, "_call_model", return_value=payload):
        assert agent.run("probe") == "[]"
    assert agent.stop_reason == "protocol"


def test_protocol_retries_reset_after_a_successful_step():
    agent = MiniAgent(max_steps=10)
    agent.protocol_retries = 1  # one slack reply per failure, so a cumulative count would stop here
    replies = [
        {"choices": [{"message": {"content": "not json"}}]},
        {"choices": [{"message": {"content": '{"tool": "list_dir", "args": {"path": "."}}'}}]},
        {"choices": [{"message": {"content": "not json again"}}]},
        {"choices": [{"message": {"content": '{"answer": "done"}'}}]},
    ]
    with mock.patch.object(agent, "_call_model", side_effect=replies):
        assert agent.run("probe") == "done"
    assert agent.stop_reason == "answer"


def test_trailing_prose_after_a_tool_call_is_parsed():
    text = '{"tool": "list_dir", "args": {}}then I will read the file'
    assert parse_step(text) == {"tool": "list_dir", "args": {}}


def test_xml_call_form_is_parsed():
    text = "<tool_call>list_dir(path=template/data-example)"
    assert parse_step(text) == {"tool": "list_dir", "args": {"path": "template/data-example"}}


def test_native_tool_call_is_converted():
    agent = MiniAgent(max_steps=1)
    payload = {"choices": [{"message": {"content": None, "tool_calls": [
        {"function": {"name": "list_dir", "arguments": '{"path": "."}'}}]}}]}
    assert parse_step(agent._message_text(payload)) == {"tool": "list_dir", "args": {"path": "."}}
    assert parse_step(None) is None
