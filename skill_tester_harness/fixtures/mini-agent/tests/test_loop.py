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


def test_trailing_prose_after_a_tool_call_is_parsed():
    text = '{"tool": "list_dir", "args": {}}then I will read the file'
    assert parse_step(text) == {"tool": "list_dir", "args": {}}


def test_xml_call_form_is_parsed():
    text = "<tool_call>list_dir(path=template/data-example)"
    assert parse_step(text) == {"tool": "list_dir", "args": {"path": "template/data-example"}}
