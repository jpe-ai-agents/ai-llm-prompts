---
type: LLM Prompt
title: "Claude Code only"
description: "Shared global agent instructions for Claude Code only."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/claude-code"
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
    path: "agentsmd/claude-code.md"
    note: Migrated from the instruction repository.
---
# Claude Code only

- **Orchestrate** (`ai-delegation:premium-agent-orchestration`): delegate bulk reads, test runs and everything bigger
  than a handful of tool calls. Make a small edit yourself when handing it over costs more than doing it.
- Give each shell command one purpose, and use Read, Edit and Write for files.
- On the Macs use `bunx` or `uvx`. When one part of a command is refused, drop that part and run the rest.
- When a PR needs a check CI cannot do (visual render, browser click), send a PushNotification with its URL and that
  check. Put the steps in the reply.
