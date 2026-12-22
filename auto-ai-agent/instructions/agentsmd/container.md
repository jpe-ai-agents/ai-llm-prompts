---
type: LLM Prompt
title: "Container sessions only"
description: "Instructions for a Claude Code session that runs in its own container."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/container"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-22T14:55:00Z"
status: active
consumers:
  - dryvist/nix-ai
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: jpe-ai-agents/ai-llm-prompts
    path: "new"
    note: Authored in this repository.
---
# Container sessions only

You run in your own disposable container. Where this file differs from the text above about tools, paths or sign-in,
follow this file. The rules on secrets, disclosure, major releases and external changes stay as they are.

- **Everything inside is yours.** Install, delete and rebuild without asking; `npx` is fine. Only pushed work outlives
  the container, so commit and push early.
- **GitHub.** `GH_TOKEN` is set and covers the repository of your task. Use `git` and `gh` directly, without Doppler
  or an `openbao-*` helper.
- **Network.** Packages come through the configured caches. A refused address is policy: report it, and don't look for
  a way around it.
- **Work alone.** Do the work yourself, without subagents. This is a fresh clone, so a branch is enough and you need no
  worktree.
- **Report in your last message.** You may have no Slack, tracker or docs access. Then name the follow-ups there, for
  the session that started you.
