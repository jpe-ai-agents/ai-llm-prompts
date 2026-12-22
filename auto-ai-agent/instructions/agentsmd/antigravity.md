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

- Run the Helium tier only, never Hydrogen and never a Claude model.
- In a run without a person, a tool that needs approval is refused. Report the refusal with the exact command. Never
  retry it in another form.
- Quote a command's own output as evidence. Never report a file, check or link you did not open.
