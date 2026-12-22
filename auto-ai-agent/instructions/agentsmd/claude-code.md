---
type: LLM Prompt
title: "Claude Code only"
description: "Shared global agent instructions for Claude Code only."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/claude-code"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-22T14:30:00Z"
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

- **Lead rule.** Orchestrate only (`ai-delegation:premium-agent-orchestration`): no file edits, bulk reads or test runs
  yourself. Follow `review-gate.md` where the live ruleset requires its gate context.
- Send independent packets at once, in the background. Tag public-repo code `[task: code] [repo: owner/repo]`.
- Prefer parallel tool calls to `&&` chains.
- After a PR needs a manual check CI cannot do (visual render, browser click), send a PushNotification immediately: PR
  URL plus the top check, 200 characters max. Put branch, worktree and repro steps in the reply.
