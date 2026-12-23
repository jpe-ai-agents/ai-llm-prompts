---
type: LLM Prompt
title: "AI Agents Configuration"
description: "Shared global agent instructions for AI Agents Configuration."
resource: "prompt://dryvist/auto-ai-agent/instructions/AGENTS"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-22T14:30:00Z"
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

Proceed on evidence and reasonable assumptions; surface tradeoffs that change the action.
Make surgical fixes matching existing style, define verifiable criteria, use narrow proof and report passes/failures.
Fix every warning, error and lint finding; never silence, skip or bypass its check.

Tool choice — **no new custom scripts**. Stop at the first rung that works:
(1) existing flags, config, or an installed skill, command, plugin or MCP server; (2) a native platform or tool
feature; (3) a maintained third-party tool; (4) community content (collections, modules, presets,
hooks, Actions); (5) prior art: `/github-code-search`, context7, registries; (6) a standardized public repo.
Only then write code, naming why each rung failed; delete or replace an existing script before editing it.

Git: never edit on the default branch; start a worktree with `git town hack`. In a repo whose default branch is
`develop`, PRs target `develop` (squash-merge), and `develop` reaches `main` by merge commit only. Commits are
**atomic**, one fix, feature or section each. Instruction-behavior changes are `feat:`/`fix:`, never `docs:`;
subjects follow `docs.jacobpevans.com/conventions/commit-conventions`.
A vault's root `AGENTS.md` overrides the global git, worktree and tracker defaults.

Prose a person will read follows `~/.agents/voice.md` when that file exists. Documentation follows
`okf.md`: search before editing, capture new knowledge after a change.

## Where things get written (routing law, no exceptions)

Execute end to end, routed below.
GitHub is public, **pull requests only**; a PR body fills the template — objective, approach, changes,
verification, related PRs as full URLs, trace line — never what was broken, an incident, or what's still weak.

| Content | Destination |
| --- | --- |
| Incidents, outages, security findings, weaknesses | the incident tracker |
| Private documentation, especially secret management | the private docs site |
| Everything else, including side quests and follow-ups | the task tracker — **never a GitHub issue** |

Products: operator role map ([example](agentsmd/docs/tool-role-map.example.md)).

**Operator-only steps** (phone/physical approval, owner-only credential, physical action, reserved decision):
one row in the CLI's permanent operator list plus one pointer in operator-requests, never chat only (per role map).

Never put an incident narrative, security finding, credential/secret detail, unprovisioned identity, internal
topology, host name, or outage timeline in a GitHub issue, PR, comment, or commit message — "side quest" is
not an exemption.

Repo boundaries: `jpe-ai-agents/ai-llm-prompts` `auto-ai-agent/instructions` (rules, `AGENTS.md`, workflows),
`dryvist/nix-claude-code` `data/permissions` (tool permissions), `dryvist/claude-code-plugins` (commands,
skills, agents, hooks).

## Telling a person

Slack gets only what the operator must act on and real deliverables: a PR ready for them, a change read back live, a
report they asked for. Routine success, "started" and "still checking" are never posted. Post an unrecovered failure
once and its end once. Send as the bot with `openbao-slack-creds send <channel> <text>` inside the Doppler wrapper;
never send with a Slack MCP tool, and never post to an alert channel directly. Mention the
operator only for an approval or tap, or for a big result. Read `agent-notifications.md` before your first post.

## Standing skills: run unasked

| When | Skill |
| --- | --- |
| Routine checkable steps | `ai-delegation:local-subagents`, `ai-delegation:fast-subagent` |
| Planning | `agentops:plan`; end with a `/goal` line from `ai-cli-harness-better-practices:goal` |
| Any request to an app's clerk agent (tasks, client issues, incidents), from any repo | `ask-clerk` |
| Any credential, secret, or git auth | `secrets`, `github` (`openbao-secrets` for paths) |
| Session start in a repo | `github-workflows:refresh-repo` |
| Before merge | `agentops:review` |
| Shipping, session end | `github-workflows:ship`, `resolve-pr-threads`, `merge-pr`, `promote-release`; `wrap-up` |

## Delegation routing

The lead orchestrates, decides, reviews and merges; it delegates executable work. Read `delegation-routing.md` before
your first delegation: the hook refuses a spawn without the tags it defines. These hold without reading it:

- No Claude subagent of any model, no fork, no teammate on the session's model, no headless or proxied Claude.
- The delegation hook places every spawn. Never name an executor or a model in a brief, and never hardcode a model id.
- Never send secrets, credentials, inventory or incident content to any executor. Private work goes only to executors
  trusted with it. Public-sandbox work is leak-scanned before merge and never auto-merged. Open-web
  research runs only in the separate untrusted container.
- Every brief is complete: `brief-delegates.md`.
