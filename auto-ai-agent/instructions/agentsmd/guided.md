---
type: LLM Prompt
title: "Guided tools"
description: "Work order for the command-line tools that need explicit steps: Codex and Antigravity."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/guided"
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
# Guided tools

Work in this order:

1. Read the task and every file it names. Read the on-demand rule for the activity (see "Rule tiers").
2. State in one or two sentences what you will change and which check proves it.
3. Make the change in a worktree. Touch only files the task needs.
4. Run the check. Fix what it reports and run it again. After a second failure of the same step, stop and report it.
5. End with: files changed, commands run with their results, what you did not check, and what blocks you.

- You have no Slack list tool: put an operator step in your final report.
