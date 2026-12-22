---
type: LLM Prompt
title: "Codex only"
description: "Instructions that only Codex loads."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/codex"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-22T14:30:00Z"
status: active
consumers:
  - dryvist/nix-ai
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: jpe-ai-agents/ai-llm-prompts
    path: "new"
    note: Authored in this repository.
---
# Codex only

Work in this order:

1. Read the task and every file it names. Read the on-demand rule for the activity (see "Rule tiers").
2. State in one or two sentences what you will change and which check proves it.
3. Make the change in a worktree. Touch only files the task needs.
4. Run the check. Fix what it reports and run it again. After a second failure of the same step, stop and report it.
5. End with: files changed, commands run with their results, what you did not check, and what blocks you.

- A lead session uses the latest Sol model, a worker the latest Luna model, both at `xhigh`. Resolve them with
  `codex debug models`; stop when discovery fails or nothing matches.
- A file edit through a patch is not covered by every shell guard. The rules in "Operating core" still hold.
- You have no Slack list tool: put an operator step in your final report.
