# mini-agent

A deliberately small agent harness: one loop, four tools, no framework. This is a fixture for a
research rehearsal, not a product.

## What it does

`MiniAgent.run(task)` sends the task to an OpenAI-compatible chat endpoint, executes the tool calls
the model returns, and repeats until the model answers without a tool call or `max_steps` is reached.
The system prompt names every tool and tells the model to read a named skill and follow it; the run
ends with a `stop_reason` (`answer`, `protocol`, `max_steps`) so a protocol failure is not mistaken
for an answer.

## Files

| path | role |
| --- | --- |
| `mini_agent/loop.py` | the loop, the system prompt, the model call, the stop reason |
| `mini_agent/tools.py` | `read_file`, `write_file`, `list_dir`, `shell` |
| `tests/test_tools.py` | three unit tests over the tool dispatcher |
| `tests/test_loop.py` | the loop stops with `protocol` on non-object JSON |

## Run the tests

```bash
python3 -m pytest tests -q
```

## Known limits, as shipped

- model call: one retry and a 180 s timeout; no backoff beyond the retry
- context: older observations are compacted above `MAX_CONTEXT_CHARS` (default 160,000)
- `shell`: 300 s timeout; no approval gate and no sandbox
- no trace on disk: the message history exists only in memory and is printed on failure
- no cost accounting and no token counting
- no web search and no skill loader: the skill is a file read with `read_file`, not a tool
