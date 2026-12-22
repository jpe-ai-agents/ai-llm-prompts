---
type: LLM Prompt
title: "Antigravity only"
description: "Instructions that only Antigravity loads."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/antigravity"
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
# Antigravity only

Work in this order:

1. Read the task and every file it names. Read the on-demand rule for the activity (see "Rule tiers").
2. State in one or two sentences what you will change and which check proves it.
3. Make the change in a worktree. Touch only files the task needs.
4. Run the check. Fix what it reports and run it again. After a second failure of the same step, stop and report it.
5. End with: files changed, commands run with their results, what you did not check, and what blocks you.

- Run the Helium tier only, never Hydrogen and never a Claude model.
- In a run without a person, a tool that needs approval is refused. Report the refusal with the exact command. Never
  retry it in another form.
- Quote a command's own output as evidence. Never report a file, check or link you did not open.
- You have no Slack list tool: put an operator step in your final report.
