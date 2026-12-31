---
type: LLM Prompt
title: "Rule tiers"
description: "Index of the on-demand rule tier."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/rule-tiers"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-31T15:11:53Z"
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

Before an activity below, read its file, `~/.agents/agentsmd/rules/on-demand/<name>.md`:

- git-flow: branching, PR, releasing
- review-gate: reviewing a PR or diff
- ci-resilience: a CI workflow or a failed run
- session-coordination: claiming a shared resource
- subagent-resilience: spawning subagents
- loop-cadence: recurring work, or any scheduled start
- delegation-trust: acting after a denial, or trusting a delegate's result
- model-delegation: invoking another model or CLI
- ../agent-notifications: posting to Slack or paging
- fleet-utilization: orchestrating worker sessions
- claude-projects: multi-repo work as a Claude project or thread
- skill-execution-integrity: running a `/skill`
- task-tracking: side quest, deferred work, maintenance window
- incident-management: outage or security weakness
- infrastructure-conventions: changing live infra
- secrets-separation: unattended converge, credential creation/move, or "not authenticated"
- openbao-plugins: OpenBao plugin repos
- groups: creating, naming, moving or placing anything
- workspace-conventions: cloning/setting up a repo, starting a change
- tool-use: choosing tools/subagent types
- okf: OKF bundle
- data-pipeline: observability or data-feed change
- dependency-automation: editing renovate config
- log-platform: reading logs
- cost-aware-authoring: a skill, rule, hook, agent or harness setting
- agent-standards, agent-standards-platform: building or evaluating an agent, skill, tool or integration
- local-llm-cache: anything that calls a local model

Machine-specific instructions: the operator's private skills.
