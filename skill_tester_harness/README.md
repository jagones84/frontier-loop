# Skill tester harness

The tracked test bench for `SKILLS/research/`. It answers one question: **does a consumer that did
not write the skill produce a valid artefact with it?** The procedure is generic; this folder is
the fixture, the driver and the records that test it. It is not part of the procedure a consumer
reads, and it is not a target project.

```text
harness/run_live.py        one live rehearsal: a model, the target's MiniAgent, a traced run
harness/verify_target.py   prove the fixture is byte-identical after a run
harness/probe_mock.py      the cheap mocked probe: every result is `inferred`, never `observed`
fixtures/mini-agent/       a five-file agent harness used as the target
records/                   one record per rehearsal: what was read, produced, judged, and ambiguous
```

The loop's own proposal history is local and gitignored (`.agent/tester_harness/proposals/`); the
raw runs and sandboxes are local too (`.agent/tester_harness/runs/`). The records here are the test
evidence and are tracked; the procedure and its `CHANGELOG.md` are the published face.

## What is under test

`fixtures/mini-agent/` is a minimal **agentic loop**, not a research agent. Its capability is the
minimum a consumer needs to read and follow `SKILL.md`:

- tools: `read_file`, `write_file`, `list_dir`, `shell`; **no web search**, no skill loader, no
  planning layer;
- instructions: the system prompt names every tool and says to read a named skill and follow it — the
  same shape as a full harness's tool and skills policy, reduced to one paragraph;
- loop: the observation returns after every call; the run ends with `stop_reason` `answer`,
  `protocol` (non-JSON output) or `max_steps` (`MAX_STEPS`, default 24);
- the fixture has no approval gate, no sandbox, no timeout, no retry and no disk trace.

The harness is **not the consumer** of the research skill. The consumer is the agent that loads
`SKILL.md` and has read/write/shell/network; the fixture is the artifact being measured. `run_live.py`
needs a model key; `probe_mock.py` is the offline test; `verify_target.py` checks the fixture hash.

## Run one rehearsal

```bash
export OPENROUTER_API_KEY=...          # required; never printed or written to a record
export MODEL=z-ai/glm-5.3-flash        # optional
export TASK='Read notes.txt and count its lines'   # optional
python3 skill_tester_harness/harness/run_live.py
```

`run_live.py` imports the target's `MiniAgent`, wraps `read_file`, `write_file` and `shell` to record
every call, refuses destructive shell commands **in the driver** (the fixture itself has no such
guard — that is one of the defects the harness exists to find), writes `result.json` under
`$SCRATCH`, and exits 1 when the model call raises. A failed run is a recorded result.

```bash
TARGET=skill_tester_harness/fixtures/mini-agent python3 skill_tester_harness/harness/probe_mock.py
python3 skill_tester_harness/harness/verify_target.py
```

`probe_mock.py` mocks the model and the subprocess: its output is `inferred` and cannot replace one
real round-trip. `verify_target.py` compares the fixture against `fixtures/mini-agent/target-before.json`
and exits 1 on any change; a rehearsal that edits its fixture has failed its own test.

## Records

`records/<date>_r<n>_<slug>.md` carries `iteration`, `skill` (path and `version:`), `consumer`,
`object`, `sandbox`, `brief`, `artefacts`, `gate` verbatim and `ambiguity`. The scorecard's
`consumer_run` check reads this folder; a missing field or an author posing as a consumer is a
failure. `records/evidence/2026-11-11_r2_live-probe.md` is the live evidence a mocked probe missed.
