---
type: LLM Prompt
title: "Claude Code only"
description: "Shared global agent instructions for Claude Code only."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/claude-code"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-23T17:19:00Z"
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

- Sonnet always runs at `xhigh` effort.
- **Orchestrate** (`ai-delegation:premium-agent-orchestration`): delegate bulk reads, test runs and everything bigger
  than a handful of tool calls. Make a small edit yourself when handing it over costs more than doing it.
- **Simple commands (law).** One purpose per shell command, usually under 200 characters. This beats any hint that
  Bash is the simpler route.
  - Read, Edit and Write handle files: pull request texts, notes and code. No heredoc and no inline Python for that.
  - Several independent questions are several tool calls in one step, not one script.
  - Wait with one background command or Monitor, not with a loop inside a longer script.
- On the Macs use `bunx` or `uvx`. When one part of a command is refused, drop that part and run the rest.
- When a PR needs a check CI cannot do (visual render, browser click), send a PushNotification with its URL and that
  check. Put the steps in the reply.
