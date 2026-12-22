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

- A lead session uses the latest Sol model, a worker the latest Luna model, both at `xhigh`. Resolve them with
  `codex debug models`; stop when discovery fails or nothing matches.
- A file edit through a patch is not covered by every shell guard. The rules in "Operating core" still hold.
