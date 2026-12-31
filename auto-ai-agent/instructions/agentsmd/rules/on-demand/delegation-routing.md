---
type: LLM Prompt
title: "Delegation routing"
description: "Who may take delegated work, how it is placed, and the executor contracts."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/delegation-routing"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-31T15:11:53Z"
status: active
consumers:
  - dryvist/nix-ai
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: jpe-ai-agents/ai-llm-prompts
    path: "auto-ai-agent/instructions/AGENTS.md"
    note: Moved from this file.
---
# Delegation routing

**Binding and canonical.** The lead orchestrates, decides, reviews and integrates/merges. Delegate
bulk reads, test runs and everything bigger than a handful of tool calls; make a small edit yourself when handing it
over costs more than doing it. Dispatch independent packets together and keep long-lived workers busy
([fleet-utilization.md](fleet-utilization.md)). Other rules, skills, agents and briefs
reference this routing, never restate it. Use event/background waits, never progress polling.
Milestone reports: at most 25 lines, including evidence and blockers.

**Herdr placement and names (global override).** Override upstream sibling panes: every new agent/session uses
`herdr tab create --label <name>` and starts on its returned root pane. Give Herdr agents, tabs and CLI sessions
descriptive, unique names wherever supported. Targets/fallback: [model-delegation.md](model-delegation.md).

1. No Claude subagent of any model (Haiku, Sonnet, Opus or Fable), no fork, and no teammate on the session's model.
   Sonnet inside `agy` counts as that executor, not as a Claude subagent.
   If no non-Claude executor takes a spawn, refuse and log it; nothing runs.
2. **The delegation hook places every spawn.** No session, skill, rule, agent pin or brief picks an executor by
   name. Make a plain `Agent` call: the hook reads the kind of work and the repository from the brief and the
   session. Work that must push needs one tag line, `[needs: network] [task: code] [repo: owner/repository]`.
   An executor is eligible for a task when it may see the payload and offers everything the task needs: a local
   workspace, repository egress, or the open web. A public sandbox takes a brief whose full text, boilerplate
   included, has repository-relative paths, holds no credential and is not about one: an API, access, private,
   signing or deploy key, a bearer or access token, a client secret, a password, or work such as rotating or
   minting one. A bare word such as key, token or secret does not count. Other work goes to a local-workspace
   executor.
3. **Dynamic ranking.** The hook ranks the eligible executors at call time from live quota, price and peak data. A
   running promotion comes first, then Codex while its use is at most one day ahead of an even weekly pace, then ZCode
   and Qwen Cloud, then our own models, then every other subscription, with Antigravity last. Local models come first
   for small, checkable work. A subagent diagnoses every failed local call and identifies improvements. Headless
   harness rows rank last for every class.
4. **Executor kinds.**
   - **No headless Claude**, with or without an Anthropic account. Tool-using work uses own-CLI executors or
     authorized lead orchestration. Reach router models through those executors or the router API.
   - **Own-CLI executors.** CLI-tied subscriptions run there; untrusted ZCode/Qwen Cloud/OpenCode Go run in the
     `untrusted-job` sandbox; trusted local coding uses the local LLM; never proxy our Claude subscription.
   - **Codex models.** Only the lead uses latest Sol at `xhigh`. Resolve at runtime only from `codex debug models`:
     require `visibility=list`, suffix `-sol`, no preview/mini, highest numeric semantic version (major-only =
     major.0.0). **Codex workers: latest Luna at `xhigh`, resolved the same way**, using suffix `-luna`.
     Pass model/effort explicitly; no `config.toml`, hardcoded slug or family fallback. Stop on failed discovery
     or no match. The delegation ladder selects executors; these contracts bind Codex roles.
   - **Antigravity runs the Helium tier, with the model ID from the model registry, or, as the second choice, the
     latest Sonnet, which the launcher finds itself. A brief names neither.** `agy` never uses Hydrogen; routing is
     automatic. When its Gemini pool is used up, it runs that Sonnet, never another Claude model and never for a
     review of work by a Claude session.
   - **Trust.** Private or sensitive work goes only to executors trusted with it (local models;
     Codex; Antigravity `agy`). Public-sandbox executors take only definitely non-sensitive coding in public
     repositories; their output is a ready PR that is leak-scanned before merge and never auto-merged.
     Open-internet research runs only in a separate untrusted, internet-open container.
5. **Briefs are complete.** Follow `brief-delegates.md`, and give the full text of any file to create or test,
   plus the command that runs it. A refused or failed executor falls to the next eligible one and leaves a task.

Never send secrets, credentials, inventory, or incident content to any executor. The one exception: a worker
that must push holds one short-lived token scoped to the repository its task names. The operator's launcher
places it in the worker's environment; it is never written in a brief, a command argument or a file.
Antigravity ranks below Codex and other subscriptions; it also provides second opinions.
The `jpe-ai-delegation` hook and `delegation-ladder` skill implement this contract;
[model-delegation.md](model-delegation.md) holds the CLI procedure.
