"""The loop stops on a protocol violation instead of crashing."""
import unittest.mock as mock

from mini_agent import MiniAgent


def test_non_object_json_is_a_protocol_stop():
    agent = MiniAgent(max_steps=1)
    payload = {"choices": [{"message": {"content": "[]"}}]}
    with mock.patch.object(agent, "_call_model", return_value=payload):
        assert agent.run("probe") == "[]"
    assert agent.stop_reason == "protocol"
