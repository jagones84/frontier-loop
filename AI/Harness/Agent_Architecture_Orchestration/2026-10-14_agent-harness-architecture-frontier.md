# Proposed Agent-Harness Architecture and Frontier Modules

**Status:** Research synthesis and proposed design, not implemented behavior  
**Research cutoff:** 2026-10-14  
**Purpose:** Turn the supplied six-layer architecture and frontier candidates into a source-grounded design, separating user requirements from established protocol behavior and research evidence.

## Scope and Evidence Labels

The architecture below preserves the supplied six core layers and five frontier candidates. The user-provided component names are design requirements, not evidence that a system implements them. **Proposed** statements are recommendations for a future design. **Evidence** statements describe behavior in cited specifications, product documentation, or research papers; they do not establish that the proposed integration works.

This is a focused review of selected primary sources available by the cutoff, not an exhaustive survey or an evaluation of a running harness. Product documentation describes specific products and may change. Paper results are author-reported and task-specific unless independently replicated. No system benchmark was run.

## Architecture at a Glance

**Proposed flow:** a durable orchestrator records state and policy; constructs a cache-aware model context; dispatches tools through a policy-controlled MCP host; performs repository work only in an isolated shadow worktree; checks changes with syntax, lint, and tests; and records outcomes, diffs, and memory with provenance. Human approval gates actions chosen by policy. A separate MCP server surface may expose explicitly authorized harness capabilities to other clients.

The design should preserve four boundaries:

1. **Run state is not prompt context.** Persist complete, versioned operational state; assemble only the relevant subset into each model request.
2. **Cache reuse is not correctness.** Stable prefixes can improve cache matching, but must never override current policy, permissions, or state.
3. **A shadow workspace is not the user's live worktree.** All experimental edits and rollback stay inside the isolated shadow state until an explicit integration step.
4. **Protocol support is not policy enforcement.** MCP and A2A provide interoperability primitives; the harness must still define its own authorization, budgets, validation, and approval rules.

## Six Core Layers

### 1. Persistent, Interruptible FSM and Human-in-the-Loop

**Supplied requirement:** persistent finite-state orchestration that can pause for human input and resume without losing progress.

**Evidence:** LangGraph documents checkpointed graph state for continuity, interruption, fault tolerance, and human review. Its interrupt workflow persists state and resumes after a human response; its documentation also warns that side effects before an interrupt must be idempotent because execution may be replayed on resume. These are framework capabilities and constraints, not a claim that this harness uses LangGraph. [1][2]

**Proposed:** model a run as a versioned finite-state machine, for example `queued -> planning -> approval_pending -> executing -> verifying -> integration_pending -> completed`, with explicit `paused`, `failed`, and `cancelled` exits. Support selectable execution strategies such as ReAct and plan-act without coupling their loop logic to durable state transitions. Persist a run identifier, state version, pending action, tool-call intent/result, policy snapshot, budget ledger, and approval decision. Place approval gates before irreversible, external, privileged, or user-visible actions. Make resumed transitions idempotent or protect them with durable operation identifiers and deduplication.

**Design test:** kill and resume the worker at every transition, including immediately before and after a tool side effect. Verify no action is silently repeated, skipped, or authorized under a stale policy snapshot.

### 2. Context Pruning and KV-Cache Prefix Alignment

**Supplied requirement:** reduce request context while preserving useful KV-cache reuse.

**Evidence:** OpenAI's prompt-caching documentation states that cache hits require exact prefix matches. It recommends placing stable instructions and examples first and variable content later; the documented cache is provider-managed, and cache hits do not remove ordinary rate-limit accounting. This establishes a provider-specific prefix-matching rule, not a universal guarantee across models or APIs. [3]

**Proposed:** keep stable system instructions, tool schemas, and invariant policy text in a deterministic leading prefix. Append the changing run state, retrieved memories, recent events, and current task after it. For source code, use a language-aware parser to replace selected function bodies with explicit placeholders while preserving signatures and relevant structure; for long logs, use bounded summaries with source ranges and links to the retained original. Apply pruning only to assembled prompt context, never to canonical files or event/checkpoint history. Keep that canonical history separately so compaction does not erase audit evidence. Attach provenance and timestamps to summaries, and reconstruct an explicit list of open obligations and pending actions after compaction.

Treat context pruning and cache alignment as separate controls: pruning chooses what content reaches the model; alignment preserves byte/token-identical prefix structure where the selected provider supports it. Tool/schema or policy changes may intentionally invalidate a prefix. Never retain stale policy merely to preserve a cache hit.

**Savings claim:** “up to 70% savings” is an unverified target/hypothesis for this proposed harness. The reviewed primary sources do not support that exact figure for a defined workload, baseline, provider, quality threshold, and cost measure. A provider's prompt-cache claims cannot validate whole-harness savings. Measure input and output tokens, cached tokens, tool and retry costs, latency, and task quality against a named baseline before making a quantitative claim.

### 3. Isolated Git Shadow Workspace, AST/Linter Verification, and Rollback

**Supplied requirement:** make repository changes in a disposable isolated workspace; validate structurally and with project checks; support rollback.

**Evidence:** Git worktrees attach multiple working trees to one repository and explicitly support throwaway trees for experiments without disturbing ongoing development. Tree-sitter is an incremental parser that builds concrete syntax trees and can update them as source files change. These sources support workspace isolation and syntax-tree tooling, not a claim that AST checks prove program correctness. [4][5]

**Proposed:** create one shadow worktree and task branch per run, rooted at a recorded base commit; `harness/shadow-session/<run-id>` is one possible naming convention. Record the changed-file set and diffs. Run formatting, parser/syntax checks, configured linters, type checks, and relevant tests; report each result separately. Use AST-aware checks for structural constraints where text matching is too weak. Keep external side effects disabled or mocked during verification.

Rollback means abandoning or restoring **only the isolated shadow state** to its recorded base or last accepted checkpoint. Do not use `git reset --hard` against a user's live worktree, and do not silently overwrite live files. Integration into the user's branch is a separate explicit review/approval step.

**Design test:** seed uncommitted changes in the live worktree, run a failing shadow task, and verify byte-for-byte that the live worktree remains unchanged while the shadow can be discarded independently.

### 4. Budget, Rate, and Access Policy

**Supplied requirement:** bound resource use and control tool/data access.

**Evidence:** API providers impose rate limits as operational constraints; for example, OpenAI documents request/token limits and handling practices. MCP's current specification emphasizes user consent and control, protection of shared data, and explicit consent before tool invocation; it also notes that the protocol cannot itself enforce these principles. [7][8]

**Proposed:** enforce budgets in the orchestrator, not only in model prompts. Track per-run token/cost ceilings, tool-call count, wall-clock deadline, retry allowance, branch/concurrency limit, and human-review timeouts. Apply per-tool allowlists and least-privilege credentials. Require approval for configured high-impact operations, and bind approval to a specific action payload, scope, and policy version. Stop or degrade gracefully when any hard budget is exhausted; record the reason.

Provider rate limits, internal budgets, access control, and user approval are distinct mechanisms. Do not infer permission from a successful rate-limit response or from an MCP tool being discoverable.

### 5. Episodic, Working, and Graph Memory with State-Diff Tracking

**Supplied requirement:** combine memory types and preserve state changes over time.

**Evidence:** LangGraph distinguishes thread-scoped checkpoints from cross-thread stores. Zep's paper describes a temporal knowledge graph for agent memory, with episodes, entities, facts, temporal handling, and retrieval. This supports the feasibility of separating active run state from longer-term structured memory; the paper's benchmark results remain author-reported and do not prove superiority for this harness. Git's diff facilities provide a canonical way to inspect changes between repository states. [1][9][10]

**Proposed:** keep three logically distinct stores:

- **Working memory:** current task facts, constraints, plan, unresolved questions, and active state needed for the next decision.
- **Episodic memory:** timestamped run events and outcomes, linked to run ID, tool result, approval, and repository revision.
- **Graph memory:** entities and relations with source, validity interval, confidence, and supersession links.

Track repository and configuration state as diffs tied to base and resulting revisions. Keep observations, human decisions, model-generated interpretations, and verified facts distinguishable. Retrieve only task-relevant memories and cite their provenance in the assembled context. Apply retention, deletion, and privacy rules independently of prompt pruning.

**Design test:** change a fact in a later run and verify the graph marks the old fact as superseded rather than silently rewriting the historical episode; verify each proposed memory can be traced to its source event.

### 6. Dual MCP Host/Server

**Supplied requirement:** include both an MCP host role and an MCP server role.

**Evidence:** MCP defines hosts as AI applications, clients as host-side connectors, and servers as providers of context and capabilities. The current documentation describes one client per server connection and MCP's scope as context exchange, not how the host manages its model or context. The current specification also makes consent and control a host responsibility and cautions that protocol primitives alone do not enforce the security principles. [6][7]

**Proposed interpretation:** the harness acts as an MCP **host** for outbound integrations: it owns model orchestration, creates clients, applies policy, and mediates user approval. Separately, it may expose a controlled MCP **server** endpoint for authorized external clients to invoke selected harness capabilities or retrieve approved resources. “Dual” here means the architecture contains both roles; it is not a named MCP operating mode or an automatic trust relationship.

Use separate identities, scopes, and audit trails for inbound server requests and outbound client calls. Do not expose internal memory, arbitrary filesystem access, or unrestricted task execution by default. Validate tool arguments and outputs, treat tool descriptions and remote content as untrusted input, and enforce consent/authorization in the host.

## Frontier Candidates

These are optional research directions, not implemented modules or guaranteed improvements.

### A. MCTS, Tree of Thoughts, Test-Time Compute, and Process Reward Models

Tree of Thoughts (ToT) explores candidate reasoning steps and uses evaluation to select or revisit branches. Language Agent Tree Search (LATS) applies Monte Carlo Tree Search with model-based value estimates, self-reflection, and environment feedback. *Let's Verify Step by Step* compares process supervision, which labels intermediate reasoning steps, with outcome supervision in mathematical reasoning experiments. Together these papers support testing bounded search and step-level evaluation on suitable tasks; their task-specific results do not establish a general benefit for repository or tool-using agents. [11][12][13]

**Proposed:** invoke search only when uncertainty, reversibility, and expected task value justify the extra inference. Bound depth, width, wall time, and tool effects. Candidate trajectories may run in separate shadow worktrees; a process reward model can score intermediate steps and prune weak branches, while deterministic tests and invariants take precedence where available. A passing branch becomes a candidate result, not an automatic merge. Evaluate solve rate and regression rate alongside total cost, latency, and human-review burden.

### B. Skill Synthesis and Self-Evolution

Voyager demonstrates an agent that stores executable skills and iteratively improves code using environment feedback in Minecraft. The 2026 SkillOS preprint studies learned skill curation from task experience. These provide precedents for skill libraries and research into curation, but neither establishes safe, general, autonomous production self-modification. [14][15]

**Proposed:** treat a repeated tool sequence (five steps is the supplied example, not a validated threshold) as a candidate-skill signal, not proof that automation is safe. Synthesize only from traceable trajectories; replay the result in a sandbox; test against held-out tasks and safety constraints; version it; and require an explicit promotion gate. Preserve the previous version and disable any skill whose measured regressions exceed its acceptance criteria.

### C. Persistent, Managed Critic Notes

Reflexion stores verbal feedback in an episodic buffer and uses it in later attempts. This is a precedent for feedback-derived memory, not a validated specification for durable critic notes across users, projects, or policy boundaries. [16]

**Proposed:** store notes with scope, source run, evidence, confidence, author/type (human, test, model), creation and expiry conditions, and links to superseding notes. Keep critic suggestions separate from binding policy and verified facts. A corrective note remains active across relevant iterations until linked execution evidence supports resolution; then mark it resolved with that evidence rather than silently deleting it. Retrieve and evaluate notes for relevance before use; support review, correction, and deletion.

### D. Speculative Trajectory Parallelism

ToT and LATS establish branching/search over candidate paths, but the reviewed sources do not establish that speculative parallel execution of tool-using trajectories is generally beneficial or safe. [11][12]

**Proposed:** allow a small, budget-capped set of strategies (three is the supplied example) to run only from an immutable state snapshot, each in an isolated workspace with no shared external side effects. Once a branch passes the required verification gate, cancel losing branches and present the winner for review; do not merge it automatically. Benchmark against serial search on identical tasks; count all branch costs and failures.

### E. Cryptographic/A2A Task Mandates

“Cryptographic task mandate” is under-specified. A2A 1.0.0 defines interoperable agent messaging and task operations, and describes authentication/authorization requirements. That does not, by itself, define the user's intended signed mandate, its trust model, or proof that delegated work obeyed every constraint. [17]

Before implementation, define at minimum: the authorizing principal; canonical signed payload; task identity and audience; permitted actions/data; budget and deadline; nonce/replay handling; key discovery, trust roots, rotation and revocation; delegation rules; approval semantics; and what constitutes verifiable completion. Specify whether a signature proves only issuer authorization or also binds execution evidence. Do not treat transport authentication as authorization for a particular task or as proof of correct execution.

## Evaluation and Acceptance Gates

**Proposed evaluation before production use:**

1. **Durability:** interruption/restart tests at each state transition; no duplicate or lost side effects.
2. **Isolation:** prove rejected or failed tasks leave the live worktree unchanged.
3. **Verification:** report parser, linter, type-check, test, and review outcomes independently; do not equate parse success with correctness.
4. **Policy:** test budget exhaustion, rate-limit responses, denied tools, stale approvals, and consent revocation.
5. **Memory:** measure retrieval relevance, provenance coverage, stale/conflicting memory handling, and deletion behavior.
6. **Economics:** compare against a named baseline on a fixed workload, model/provider version, quality threshold, and evaluation window. Report total cost, token categories, cached-token share, retries, tool calls, latency, and task quality. Treat “up to 70% savings” as a hypothesis until this test supports it.
7. **Frontier modules:** enable one at a time behind flags, with matched baselines and rollback criteria. Search, skill promotion, and parallelism must include their full added cost and failure modes.

## Limitations

This report maps a supplied design to selected primary documentation and research. It does not certify that all components compose correctly, that any source implementation meets a production threat model, or that the architecture is implemented. Evidence for ToT, PRMs, LATS, Reflexion, Voyager, Zep, and SkillOS is bounded by each work's tasks, models, datasets, and evaluation setup; SkillOS is a preprint. MCP and A2A specifications standardize protocol behavior, not the proposed end-to-end harness. No primary source reviewed substantiates the exact “up to 70% savings” claim for this design.

## References

All web sources below were accessed 2026-10-14.

1. LangChain, [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence), current LangGraph documentation. Describes thread-scoped checkpoints and cross-thread stores.
2. LangChain, [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts), current LangGraph documentation. Describes pause/resume, human review, and interrupt replay constraints.
3. OpenAI, [Prompt caching](https://platform.openai.com/docs/guides/prompt-caching), API documentation. Documents exact-prefix matching and cache-specific behavior.
4. Git Project, [`git-worktree`](https://git-scm.com/docs/git-worktree), Git documentation (page identifies Git 2.56.0). Describes linked and throwaway worktrees.
5. Tree-sitter, [Introduction](https://tree-sitter.github.io/tree-sitter/), official project documentation. Describes concrete syntax trees and incremental parsing.
6. Model Context Protocol, [Architecture overview](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture.md), documentation for the 2026-07-28 version. Defines host, client, server roles and protocol scope.
7. Model Context Protocol, [Specification, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28), official specification. Covers protocol primitives and security/trust principles.
8. OpenAI, [Rate limits](https://platform.openai.com/docs/guides/rate-limits), API documentation. Describes provider rate limits and operational handling.
9. Preston Rasmussen et al., [“Zep: A Temporal Knowledge Graph Architecture for Agent Memory”](https://arxiv.org/abs/2501.13956v1), arXiv:2501.13956v1, submitted 2025-01-20. Original paper on temporal graph memory and retrieval.
10. Git Project, [`git-diff`](https://git-scm.com/docs/git-diff), Git documentation. Documents comparison of working-tree, index, and commit states.
11. Shunyu Yao et al., [“Tree of Thoughts: Deliberate Problem Solving with Large Language Models”](https://arxiv.org/abs/2305.10601v2), arXiv:2305.10601v2, revised 2023; NeurIPS 2023. Original ToT paper and task-specific evaluations.
12. Andy Zhou et al., [“Language Agent Tree Search Unifies Reasoning, Acting, and Planning in Language Models”](https://arxiv.org/abs/2310.04406v3), arXiv:2310.04406v3, revised 2024. Original LATS framework and evaluations.
13. Hunter Lightman et al., [“Let’s Verify Step by Step”](https://arxiv.org/abs/2305.20050v1), arXiv:2305.20050v1, 2023. Original study of outcome versus process supervision and PRM800K.
14. Guanzhi Wang et al., [“Voyager: An Open-Ended Embodied Agent with Large Language Models”](https://arxiv.org/abs/2305.16291v1), arXiv:2305.16291v1, 2023. Original Minecraft agent, skill-library, and environment-feedback study.
15. Siru Ouyang et al., [“SkillOS: Learning Skill Curation for Self-Evolving Agents”](https://arxiv.org/abs/2605.06614v1), arXiv:2605.06614v1, 2026. Preprint on learned skill curation.
16. Noah Shinn et al., [“Reflexion: Language Agents with Verbal Reinforcement Learning”](https://arxiv.org/abs/2303.11366v1), arXiv:2303.11366v1, 2023. Original work on feedback-derived verbal episodic memory.
17. A2A Project, [Agent2Agent Protocol Specification 1.0.0](https://a2a-protocol.org/v1.0.0/specification/), version 1.0.0. Defines interoperability, task operations, and authentication/authorization behavior.
