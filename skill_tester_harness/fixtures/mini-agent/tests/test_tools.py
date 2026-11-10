"""Three tests over the tool dispatcher."""
from mini_agent.tools import dispatch


def test_unknown_tool():
    assert dispatch("nope", {}) == "unknown tool: nope"


def test_bad_arguments():
    assert dispatch("read_file", {"wrong": "x"}).startswith("bad arguments for read_file")


def test_tool_error_is_an_observation():
    assert dispatch("read_file", {"path": "/no/such/file"}).startswith("tool error in read_file:")
