---
name: cost-aware-authoring
description: Authoring skills, rules, hooks, agents, or harness settings — the cost/intelligence levers ranked by impact, and the patterns that break the cache.
type: LLM Prompt
title: "Cost-aware authoring"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/cost-aware-authoring"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-25T12:10:00Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: dryvist/ai-assistant-instructions
    path: "agentsmd/rules/on-demand/cost-aware-authoring.md"
    note: Migrated from the instruction repository.
---

# Cost-aware authoring

Read this before adding or editing a skill, rule, hook, agent definition, or
harness setting. The levers, ranked by impact:

1. **Cache hit rate.** The single biggest lever. A cache write costs ~1.25×
   (5-minute TTL); a cache read costs a fraction of that. Anything that
   forces a fresh write — mid-session effort/model/MCP-server/system-prompt
   changes — pays that cost again for the rest of the session.
2. **Turn count.** Fewer round trips beats a shorter prompt. Batch related
   lookups into one call/subagent rather than one call per item.
3. **Model per task**, measured as cost per completed task, not cost per
   token. A cheap model that misreads something and needs a retry can cost
   more than the expensive model would have.
4. **Effort level.** Effort never drops below high. Explicit runtime contracts in
   [AGENTS.md](../../../AGENTS.md) take precedence; the delegation ladder selects executors.
5. **Output tokens.** A one-line or schema'd result from a worker beats a
   prose report; ask for `STATUS | ITEM | REASON` or JSON, not a memo.

## Where a rule goes

Every tool loads one core in every session: `AGENTS.md`, `operating-core.md`, `public-disclosure.md` and
`rule-tiers.md`, and `soul.md` too, except for Claude Code. Each tool adds one short file of its own, and a trusted tool
also gets the operator's role map. The core holds at most 14,000 bytes, and the build checks it.

Pick the file by role before writing. Tone and evidence, for every tool except Claude Code, which does this
unprompted: `soul.md`, nothing else. Behavior rules: `operating-core.md`. Routing and the workflow index: `AGENTS.md`.
Activity-specific rules: `on-demand/`, listed in `rule-tiers.md`. No agent adds a rule, tool name, command, path or
workflow to `soul.md`. What only one tool needs goes in its own file (`claude-code.md`, `codex.md`, `antigravity.md`,
`local-model.md`). Codex and Antigravity share `guided.md`. No line stands in two of these layers. Agents that call a
model API directly derive from `auto-ai-agent/autonomous-base.md`.

By repository: `jpe-ai-agents/ai-llm-prompts` `auto-ai-agent/instructions` holds rules, `AGENTS.md` and workflows,
`dryvist/nix-claude-code` `data/permissions` holds tool permissions, and `dryvist/claude-code-plugins` holds
commands, skills, agents and hooks.

## Sessions

- **Sessions.** Start fresh from a written brief and restart at each milestone; a long context costs more than a
  handoff. Lessons live in git, shared by every CLI, never in one CLI's memory. Never force early compaction and
  never ration usage.
- **Top-tier core sessions** start with the shell permission classifier off. Deterministic guards stay on.

## Orchestrator vs single model

The lead follows [delegation-routing.md](delegation-routing.md). Launch independent, ready packets in parallel;
sequence dependencies and same-file work. If spawning fails, report the blocker and follow the delegation
ladder; do not silently switch the lead to implementation. Keep milestone reports within its output budget.

## Cache-breakers (avoid mid-session)

Changing any of these mid-session invalidates the cached prefix and forces a
full-price rewrite: effort level, model, which MCP servers are connected, and
anything injected into the system prompt (hook output, tool availability).
Decide these at session start, not partway through.

## Autonomous-agent context budgets

An autonomous agent (Hermes and similar) resends its persona, tool schemas,
skills index and MCP listings on every call. Its always-on context has hard
budgets:

- Count with the serving model's own tokenizer, never an estimate.
- A budget is never raised to fit content. Dedupe, defer a tool, move a
  procedure into a skill, or move a duty to another profile.
- Every lever is in scope (persona, tool schemas, skills index, MCP servers),
  ranked by measured tokens.
- Workstation rules never enter an agent persona. The agent needs no budget
  text either: limits live in its config, and model facts come from the
  router at runtime.

## Other practices

- **Topic-scoped loading.** A skill that isn't installed for this repo costs
  zero always-on tokens. Prefer per-project/per-topic skill groups over
  globally-enabled plugins for anything not needed in most sessions.
- **Filter in code before it reaches the model.** Route heavy tool output
  (API list calls, log queries) through a thin wrapper that returns
  `jq`-filtered fields, not the raw payload.
- **Worker output is one line or a schema**, never a prose report — a lead
  synthesizing ten one-liners is cheap; a lead synthesizing ten memos is not.
- **Keep startup context small.** Every always-on rule, skill description,
  and injected hook line is resent every turn of every session; put anything
  situational behind `rule-tiers.md` instead.
