---
type: LLM Prompt
title: "AI Agents Configuration"
description: "Shared global agent instructions for AI Agents Configuration."
resource: "prompt://dryvist/auto-ai-agent/instructions/AGENTS"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-20T12:00:00Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: dryvist/ai-assistant-instructions
    path: "AGENTS.md"
    note: Migrated from the instruction repository.
---
# AI Agents Configuration

## Coding behavior

Identity: `soul.md`. Proceed on evidence and reasonable assumptions; surface action-relevant tradeoffs.
Make surgical fixes matching existing style, define verifiable criteria, use narrow proof and report passes/failures.
Fix every warning, error and lint finding; never silence, skip or bypass its check.

Tool choice — **no new custom scripts**. Stop at the first rung that works:
(1) existing flags, config, or an installed skill, command, plugin or MCP server; (2) a native platform or tool
feature; (3) a maintained third-party tool; (4) community content (collections, modules, presets,
hooks, Actions); (5) prior art: `/github-code-search` (thousands of hits is idiomatic, three is a
mistake), context7, registries; (6) a standardized public repo. Only then write code, naming why each rung failed;
delete or replace an existing script before editing it.

Git workflow: never edit on the default branch — start a worktree with `git town hack`. `develop` default branch →
[git-flow](agentsmd/rules/on-demand/git-flow.md): PRs target `develop` (squash-merge), `develop` → `main` by
merge commit only. Otherwise trunk flow. Always **atomic commits**, one fix/feature/section per commit. Load
the on-demand rule for the activity — `rule-tiers.md` is the index. Instruction-behavior changes are `feat:`/`fix:`,
never `docs:`.

Documentation/backup vaults: explicit root `AGENTS.md` overrides for direct commits, commit prefixes and task
tracking take precedence over global git-flow, worktree and tracker defaults.

Writing voice: prose a person will read follows `~/.agents/voice.md` when that file exists.

Knowledge base: documentation follows [Open Knowledge Format](agentsmd/rules/on-demand/okf.md) — search before
editing, capture new knowledge after a change.

## Where things get written (routing law, no exceptions)

Execute end to end in one shot, routed per this table.
GitHub is public, **pull requests only**; a PR body fills the template — objective, approach, changes,
verification, related PRs as full URLs, trace line — never what was broken, an incident, or what's still weak.

| Content | Destination |
| --- | --- |
| Incidents, outages, security findings, weaknesses | the incident tracker |
| Private documentation, especially secret management | the private docs site |
| Everything else, including side quests and follow-ups | the task tracker — **never a GitHub issue** |

The operator's role map names each product ([example](agentsmd/docs/tool-role-map.example.md)).

**Operator-only steps** (phone/physical approval, owner-only credential, physical action, reserved decision):
file one row in the CLI's permanent operator list and one pointer in operator-requests, never chat only.
Follow the role map's operator section.

Never put an incident narrative, security finding, credential/secret detail, unprovisioned identity, internal
topology, host name, or outage timeline in a GitHub issue, PR, comment, or commit message — "side quest" is
not an exemption.

Repo boundaries: `jpe-ai-agents/ai-llm-prompts` `auto-ai-agent/instructions` (rules, `AGENTS.md`, workflows),
`dryvist/nix-claude-code` `data/permissions` (tool permissions), `dryvist/claude-code-plugins` (commands,
skills, agents, hooks).

## Standing skills: run unasked

| When | Skill |
| --- | --- |
| Always: you orchestrate only | `ai-delegation:premium-agent-orchestration`, `superpowers:dispatching-parallel-agents`: send every independent packet at once, in the background; tag public-repo code `[task: code] [repo: owner/repo]` |
| Routine checkable steps | `ai-delegation:local-subagents`, `ai-delegation:fast-subagent` |
| Planning | `agentops:plan`; end with a `/goal` line from `ai-cli-harness-better-practices:goal` |
| Any credential | `openbao:openbao-secrets` |
| Session start in a repo | `github-workflows:refresh-repo` |
| Before merge | `agentops:review` |
| Shipping, session end | `github-workflows:ship`, `resolve-pr-threads`, `merge-pr`, `promote-release`; `wrap-up` |

**Delegation routing (binding, canonical).** The lead only orchestrates, decides, reviews and integrates/merges;
delegate all executable work. Dispatch independent packets together and keep long-lived workers busy
([fleet-utilization.md](agentsmd/rules/on-demand/fleet-utilization.md)). Other rules, skills, agents and briefs
reference this routing, never restate it. Use event/background waits, never progress polling.
Milestone reports: at most 25 lines, including evidence and blockers.

**Herdr placement and names (global override).** Override upstream sibling panes: every new agent/session uses
`herdr tab create --label <name>` and starts on its returned root pane. Give Herdr agents, tabs and CLI sessions
descriptive, unique names wherever supported. Targets/fallback: [model-delegation.md](agentsmd/rules/on-demand/model-delegation.md).

1. **No Claude subagents**, forks or teammates on the session's model. If no non-Claude executor takes a spawn,
   refuse and log it; nothing runs.
2. **The delegation hook places every spawn.** No session, skill, rule, agent pin or brief picks an executor by
   name. Tags beat the hook's classifier: `[class: text]` sends self-contained text work, with every input in the
   prompt, to a local model; `[task: code] [repo: owner/repository]` marks repository work, including read-only
   GitHub inspection. Do not mark read-only GitHub work as open-web research.
   An executor is eligible for a task when it may see the payload and offers everything the task needs: a local
   workspace, repository egress, or the open web. `[needs: network]` with `[repo: owner/repository]` marks work
   that must push to that repository; `[needs: network]` alone marks open-web work. A public sandbox takes a
   brief whose full text, boilerplate included, has repository-relative paths and no auth, secret, credential,
   token, password or key; other work goes to a local-workspace executor.
3. **Dynamic ranking.** Pick the eligible executor with most headroom against its pace from live quota, price
   and peak data; no fixed favourite or manual update when subscriptions change. Local models come first for
   small, checkable work. A subagent diagnoses every failed local call and identifies improvements.
   Headless harness rows rank last for every class.
4. **Executor kinds.**
   - **No headless Claude**, with or without an Anthropic account. Tool-using work uses own-CLI executors or
     authorized lead orchestration. Reach router models through those executors or the router API.
   - **Own-CLI executors.** CLI-tied subscriptions run there; untrusted ZCode/Qwen Cloud/OpenCode Go run in the
     `untrusted-job` sandbox; trusted local coding uses the local LLM; never proxy Claude.
   - **Codex lead model.** Resolve the latest Sol at runtime only from `codex debug models`: retain models with
     `visibility=list` and slugs ending exactly `-sol`, exclude preview and mini variants, and select the highest
     semantic version numerically (major-only versions count as major.0.0). Run the lead at `xhigh`, passing the
     resolved model and effort explicitly. Never read `config.toml`, hardcode a model slug, or fall back to a
     different family; if discovery fails or no model qualifies, stop. Worker models and efforts are selected
     by the delegation ladder; the lead's model rule does not pin workers.
   - **Antigravity (`agy`) uses only Hydrogen/medium.** Every hook, wrapper, profile, script and brief passes
     `--model gemini-4-hydrogen-medium --effort medium`; never run Claude through `agy`.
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
[model-delegation.md](agentsmd/rules/on-demand/model-delegation.md) holds the CLI procedure.
