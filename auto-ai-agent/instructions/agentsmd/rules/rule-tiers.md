---
type: LLM Prompt
title: "Rule tiers"
description: "Index of the on-demand rule tier."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/rule-tiers"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-22T13:43:45Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: dryvist/ai-assistant-instructions
    path: "agentsmd/rules/rule-tiers.md"
    note: Migrated from the instruction repository.
---

# Rule tiers

Every tool loads one core in every session: `AGENTS.md`, `operating-core.md`, `public-disclosure.md` and this index. A
trusted tool also gets the operator's role map, and each tool one short file of its own. Every tool except Claude Code
gets `soul.md` too. Read an on-demand file when you begin its activity: `~/.agents/agentsmd/rules/on-demand/<name>`.

| When you are… | Read |
| --- | --- |
| Creating, naming, moving or placing a repository, state, project, dashboard or task | `groups.md` |
| Branching, PR, releasing | `git-flow.md` |
| Reviewing a pull request or a diff | `review-gate.md` |
| Writing or fixing a CI workflow, or a CI run failed | `ci-resilience.md` |
| Claiming a shared resource | `session-coordination.md` |
| Spawning subagents | `subagent-resilience.md` |
| Configuring deterministic recurring work | `loop-cadence.md` |
| Delegating for the first time in a session | `delegation-routing.md`, `brief-delegates.md` |
| Acting after a denial, or trusting a delegate's result | `delegation-trust.md` |
| Invoking another model or CLI | `model-delegation.md` |
| Posting to Slack or paging | `../agent-notifications.md` |
| Orchestrating worker sessions | `fleet-utilization.md` |
| Running multi-repo work as a Claude project, or working as a project thread | `claude-projects.md` |
| Running a `/skill` | `skill-execution-integrity.md` |
| Side quest, deferred work, maintenance window | `task-tracking.md` |
| Outage or security weakness | `incident-management.md` |
| Changing live infra | `infrastructure-conventions.md` |
| Unattended converge, credential creation/move, or "not authenticated" | `secrets-separation.md` |
| Cloning/setting up a repo, starting a change | `workspace-conventions.md` |
| Choosing tools/subagent types | `tool-use.md` |
| OKF bundle | `okf.md` |
| Observability or data-feed change | `data-pipeline.md` |
| Editing renovate config | `dependency-automation.md` |
| Reading logs | `log-platform.md` |
| Authoring a skill, rule, hook, agent, or harness setting | `cost-aware-authoring.md` |
| Building or evaluating agents, skills, tools, or platform integrations | `agent-standards.md`, `agent-standards-platform.md` and the source files they name |
| Designing an agent, prompt, job or routing rule that calls a local model | `local-llm-cache.md` |

Machine-specific instructions: the operator's private skills.
