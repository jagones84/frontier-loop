# Skill tester harness

The tracked test bench for `SKILLS/research/`. It answers one question: **does a consumer that did
not write the skill produce a valid artefact with it?** The procedure is generic; this folder is
the fixture, the driver and the records that test it. It is not part of the procedure a consumer
reads, and it is not a target project.

## Why it exists, and who judges

Two complementary things are tested, and they are not the same:

- the scorecard `eval_skill.py` measures the **text** — the author's scorecard over the procedure;
- this bench measures the **use** — an agent that did not write the procedure runs it and produces an
  artefact. Form can be green long before usability is, and that miss is why the bench exists.

The **consumer is never the judge.** The judge is deterministic: the seven gates, re-run by the curator
inside the produced workspace, plus the §10 verifier (a different agent family, given a history-free
input). A check enters the scorecard only after a consumer artefact met it (`consumer_run`, §I.14). This
is not a third-party service: independence is the consumer's distance from the author, not a tool's name.

```text
harness/run_live.py        one live rehearsal: a model, the target's MiniAgent, a traced run
harness/prepare_workspace.sh  build <W> with the skill, its scripts, stored sources and an optional target
harness/verify_target.py   prove the fixture is byte-identical after a run
harness/probe_mock.py      the cheap mocked probe: every result is `inferred`, never `observed`
fixtures/mini-agent/       a six-file agent harness used as the target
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
  `protocol` (non-JSON output), `max_steps` (`MAX_STEPS`, default 120) or `timeout`;
- context is compacted above `MAX_CONTEXT_CHARS`; the model call retries once; `shell` has a 300 s
  timeout; the driver allows `git` only with `ALLOW_GIT=1` (disposable workspaces);
- the fixture has no approval gate, no sandbox and no disk trace.

The harness is **not the consumer** of the research skill. The consumer is the agent that loads
`SKILL.md` and has read/write/shell/network; the fixture is the artifact being measured. `run_live.py`
needs a model key; `probe_mock.py` is the offline test; `verify_target.py` checks the fixture hash.

## Target contract

`harness/run_live.py` drives a target that exposes the **mini-agent contract**: a `mini_agent`
package importable from `$TARGET`, `MiniAgent(model=..., max_steps=...)` with `.run(task)`,
`.messages` and `.stop_reason`, and `mini_agent.tools` with `read_file`, `write_file`, `list_dir`,
`shell` and a `TOOLS` dict. Any copy of this fixture satisfies it; an arbitrary harness does not — it
needs its own adapter or driver. In a prepared rehearsal workspace, the root is `<R>` and `target/`
is the separate `<T>` project; Gate 1's duplicate-skill scan excludes that target copy. `run_live.py`
exits with a sentence, not a traceback, when the consumer contract is missing.

## Test the skill in a foreign workspace

`$SCRATCH` is the workspace and may be any directory outside this repository:

```bash
# 1. build <W> with SKILLS/research, scripts/, template/, data/ and SOURCES.md, one or more stored
#    sources, and optionally a target; the script also initialises git and a local bare remote for T8,
#    then renders the generated views.
skill_tester_harness/harness/prepare_workspace.sh <W> AI/Harness/Skills_Workflows stale_instruction_files_2610.30571
# 2. run the consumer in <W>; ALLOW_GIT lets T8 commit and push to the local remote
SCRATCH=<W> MAX_STEPS=200 ALLOW_GIT=1 TASK='Read SKILLS/research/SKILL.md and follow the question door T0→T8; produce the report, index and scope.' \
  python3 skill_tester_harness/harness/run_live.py
# 3. judge the artefact with the seven gates, run inside <W>
```

An artifact door takes the fourth argument — e.g. `... AI/Harness/Skills_Workflows stale_instruction_files_2610.30571,hyperagents_2603.19461 skill_tester_harness/fixtures/mini-agent` builds `<W>/target` and renders the views the target's store needs. Both doors have run end-to-end this way (records r4 and r5); the gates are re-run by the curator, never trusted from the consumer's answer.

A run that writes a report is a rehearsal only when a gate judges it; `records/` holds the result.
`MAX_STEPS` defaults to 120; a full T0→T8 run needs more.

## Organize full runs

Keep raw evidence local, grouped first by skill version and then by dated run:

```text
<R>/.agent/tester_harness/runs/v<version>/<YYYY-MM-DD>_<slug>/
├── 00_plan/             run manifest and safe workspace preparation
├── 01_preflight/        source identity and access evidence
├── 02_tests/            deterministic unit tests and evaluator output
├── 03_acquisition/      fetch, transformation, inventory and gate output
├── 04_consumer/         live-run output and disposable local bare remote
├── 05_post_analysis/    independent checks, verdict and open issues
└── workspace/           the single isolated <R>, including its one source copy
```

Do not copy a source into separate evidence folders: keep it once under the run's `workspace/data/`
and point the manifest and review at it. Preserve command output and the full consumer transcript
locally; never store credentials or browser auth state. Add one concise, tracked
`records/<date>_r<n>_<slug>.md` with the skill version/commit, test scope, command outcomes,
independent verdict, limitations and the local run path. Do not commit raw transcripts or payloads.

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
