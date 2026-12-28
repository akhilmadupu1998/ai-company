---
name: ai-features
roles: architect, developer
use-when: building with AI models, agents or MCP servers
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Versions move: check the project's version and its docs (Context7) before using a setting named here. Follow the project's own style first.
## Cost, Routing, and Caching
- Answers for people: use only the given sources, link them, say "I don't know" when they don't cover it, and hand over to a person for money, complaints, safety or a second failed try.
- Before launch, have a person label 100 or more real examples, include rare and tricky ones, and compare the AI's answers with them. Repeat after every prompt or model change.
- Remove personal details the model doesn't need, check how the provider stores and trains on data, and set how long you keep it.
- Route simple tasks to smaller models and reserve larger ones for complex inputs (e.g., >=10,000 characters or >=30 items).
- For repeating structured text, parse with regex first, score confidence, and send only items below 0.95 to a cheap model.
- Track spend with immutable records and enforce a hard budget limit before each call.
- Never mutate cost state or parsed items during cleaning and validation; return new instances instead.
- Retry only transient failures (network, rate limit, server errors) up to 3 times with exponential backoff; fail fast on auth or bad-request errors.
- Place stable instructions, tool schemas, and examples at the prefix, and changing user data at the suffix.
- Remember that prompt caching does not reduce context-window usage, and short prefixes below a model's minimum will not cache.
- Enforce user and workspace access checks before cache lookup; never treat a cache key as a security boundary.
- Measure caching using nonoverlapping token counts (ordinary input, cache write, cache read, output, storage) and verify provider minimums and TTLs.
## MCP Servers
- Use the official MCP SDK (check its docs for the current package name) and keep tool, resource and prompt logic separate from the transport.
- Use stdio for local clients and Streamable HTTP for remote clients; keep legacy HTTP/SSE only for backward compatibility.
- Define strict input schemas for every tool and document rate or cost limits in tool descriptions.
- Make tools idempotent when possible so retries are safe, and return structured errors without raw stack traces.
## Agent Harness and Architecture
- Keep tool names explicit, inputs narrow, and outputs deterministic with `status`, `summary`, `next_actions`, and `artifacts`.
- Include a root-cause hint, safe retry instruction, and explicit stop condition on every error path.
- Keep the system prompt minimal, load large guides on demand, reference files instead of inlining, and compact context at phase boundaries.
- Enforce required tools in code rather than prompt prose, and use typed JSON envelopes instead of prose between internal layers.
- Eliminate silent repair or retry loops, prevent agent monologues from polluting persistent memory, and let user corrections override stored memory.
- When an agent regresses inside a wrapper, isolate whether the failure comes from prompt bloat, stale history, tool skipping, or transport mutation.
## Evals and Benchmarking
- Define capability and regression evals before coding, using deterministic code or rule graders whenever possible and human review for security.
- Aim for `pass@3 >= 0.90` on capability evals and `pass^3 = 1.00` on release-critical regressions.
- Track cost and latency alongside pass rate, and avoid overfitting prompts to known eval examples.
- Compare coding agents in isolated git worktrees pinned to a specific commit across at least 3 runs per task with at least one deterministic judge.
## Check before done
- Confirm hard budget limits, narrow retry rules, and access checks before cache lookup are enforced in code.
- Confirm MCP tools have schemas, structured error responses, and transport-independent handlers.
- Confirm required agent tools are code-gated, hidden repair loops are removed, and evals meet `pass@3` and `pass^3` targets.
