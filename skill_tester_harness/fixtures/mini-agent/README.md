# mini-agent

A deliberately small agent harness: one loop, three tools, no framework. This is a fixture for a
research rehearsal, not a product.

## What it does

`MiniAgent.run(task)` sends the task to an OpenAI-compatible chat endpoint, executes the tool calls
the model returns, and repeats until the model answers without a tool call or `max_steps` is reached.

## Files

| path | role |
| --- | --- |
| `mini_agent/loop.py` | the loop, the model call, the message history |
| `mini_agent/tools.py` | `read_file`, `write_file`, `shell` |
| `tests/test_tools.py` | two unit tests over the tool dispatcher |

## Run the tests

```bash
python3 -m pytest tests -q
```

## Known limits, as shipped

- no retry, no timeout and no backoff on the model call
- no trace: the message history exists only in memory and is printed on failure
- no cost accounting and no token counting
- tools run with the full permissions of the process; there is no approval gate and no sandbox
- no context compaction: the history grows until the request fails
