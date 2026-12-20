---
name: tool-use
description: Prefer native tools over Bash equivalents (Read/Edit/Write/Grep/Glob). Use a delegate with file-editing tools when files are edited.
type: LLM Prompt
title: "Tool Use"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/tool-use"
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
    path: "agentsmd/rules/on-demand/tool-use.md"
    note: Migrated from the instruction repository.
---

# Tool Use

## Operating model

- Prefer native tools and installed plugins over shell equivalents.
- Before saying a tool, command, skill, agent, or connector is unavailable,
  discover it with the runtime's tool or plugin discovery mechanism.
- The lead orchestrates, decides, reviews and integrates; delegate reads, edits, scoping and mechanical
  shipping under [AGENTS.md](../../../AGENTS.md). Use event/background waits, not progress polling.

## Ecosystem alternatives

| Task | Use | Not |
| --- | --- | --- |
| File reading | `Read` | `cat`, `head`, `tail` |
| File editing | `Edit` | `sed -i`, `awk`, `python -c` |
| File creation | `Write` | `cat >`, heredocs, `echo >` |
| File search | `Grep` | `grep`, `rg`, `ag` via Bash |
| File discovery | `Glob` | `find`, `ls`, `fd` via Bash |
| JSON manipulation | `jq` via Bash | Python script |
| API calls | `curl` / `gh api` | Python/curl script |
| Multi-file git ops | Parallel Bash tool calls | Loop script |
| Workspace sweep / abandoned branches | `/refresh-repo --sweep` | Free-form sweep scripts |
| Close PR + cleanup local state | `/wrap-up purge-pr <PR_NUMBER>` | `gh pr close` alone |
| Infrastructure config | Ansible modules, OpenTofu resources | Configuration script |
| Infrastructure validation | `tofu validate`, `ansible-lint`, saved plans and native previews | Validation script |
| State queries | `tofu output`, Ansible facts | Query script |
| Delegate to external AI | [model-delegation.md](model-delegation.md) | — |

When a capability isn't natively provided by a standard tool, the answer is
"use the tool as-is, or don't do it" — not "write a small script." A custom
wrapper script is an unmaintained liability that reinvents what packaged tools
already do. If a desired refinement
can't be done through the tool's native config, drop that refinement rather
than scripting around the gap.

For the environment-output prohibition, follow `operating-core.md`.
Converges follow [infrastructure-conventions.md](infrastructure-conventions.md): preview, run, wait, readback.

## Subagent type selection

Route all delegated work per [model-delegation.md](model-delegation.md). Never fork: a fork is a Claude subagent on the lead's model.

| `subagent_type` | Use when |
| --- | --- |
| `executor` | Default delegate (model-neutral) |
| `Explore` | Read-only research |
| `Bash` | Pure shell only; never for file ops (Bash-only agents work around missing tools with `python -c`/`sed`/`awk`) |

## Delegation contract

- Use subagents for broad codebase sweeps, log or test triage, source
  comparison, and other high-token exploration.
- Delegate edits only when the scope is isolated and the expected return can be
  checked with a compact diff or test result.
- For risky architecture, broad prompt changes, security-sensitive changes, or
  plans that feel under-specified, request adversarial critique via
  `/agentops:council`; follow [model-delegation.md](model-delegation.md) for routing.
- Require every delegated result to include outcome, evidence, inspected or
  changed paths, risks, and the next recommended action.
