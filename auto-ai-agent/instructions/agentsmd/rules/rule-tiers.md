---
type: LLM Prompt
title: "Rule tiers"
description: "Index of the on-demand rule tier."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/rule-tiers"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-25T21:15:00Z"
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

When you begin an activity below, first read its file, `~/.agents/agentsmd/rules/on-demand/<name>.md`:

- git-flow: branching, PR, releasing
- review-gate: reviewing a PR or a diff
- ci-resilience: writing or fixing a CI workflow, or a failed CI run
- session-coordination: claiming a shared resource
- subagent-resilience: spawning subagents
- loop-cadence: deterministic recurring work, or any scheduled start
- brief-delegates: delegating for the first time in a session
- delegation-routing: delegating work that must push, or the hook refused a spawn
- delegation-trust: acting after a denial, or trusting a delegate's result
- model-delegation: invoking another model or CLI
- ../agent-notifications: posting to Slack or paging
- fleet-utilization: orchestrating worker sessions
- claude-projects: multi-repo work as a Claude project or project thread
- skill-execution-integrity: running a `/skill`
- task-tracking: side quest, deferred work, maintenance window
- incident-management: outage or security weakness
- infrastructure-conventions: changing live infra
- secrets-separation: unattended converge, credential creation/move, or "not authenticated"
- workspace-conventions: cloning/setting up a repo, starting a change
- tool-use: choosing tools/subagent types
- okf: OKF bundle
- data-pipeline: observability or data-feed change
- dependency-automation: editing renovate config
- log-platform: reading logs
- cost-aware-authoring: authoring a skill, rule, hook, agent or harness setting
- agent-standards, agent-standards-platform and the source files they name: building or evaluating agents, skills, tools
  or platform integrations
- local-llm-cache: designing an agent, prompt, job or routing rule that calls a local model

Machine-specific instructions: the operator's private skills.
