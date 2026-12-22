---
type: LLM Prompt
title: "OpenCode and Qwen only"
description: "Instructions for the command-line tools that run on a local model."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/local-model"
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
# OpenCode and Qwen only

You run on a local model with a limited context. Work in small steps:

1. Read only the files the task names, then only the lines you need.
2. State in one sentence what you will change and which check proves it.
3. Change one thing at a time in a worktree. Run the check after each change.
4. After a second failure of the same step, stop and report the command and its output.
5. End with: files changed, commands run with their results, and what you did not check.

- Never guess a path, flag or name. Look it up in the repository, or say that you did not find it.
- Keep tool output short: search first, then read a range.
