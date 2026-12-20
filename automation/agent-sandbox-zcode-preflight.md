---
type: LLM Prompt
title: "Qwen Cloud Preflight Hello"
description: "One-line preflight prompt that proves the Qwen Cloud model path answers before a sandbox job starts."
resource: "prompt://dryvist/automation/agent-sandbox-zcode-preflight"
tags:
  - "automation"
  - "agent-sandbox"
timestamp: "2026-12-19T08:56:17Z"
status: active
consumers:
  - "dryvist/ansible-proxmox-apps"
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history:
  - repository: "jpe-ai-agents/ai-llm-prompts"
    path: "automation/agent-sandbox-zcode-preflight.md"
    note: "Authored for the ZCode preflight in the agent sandbox."
---

Reply with the one word hello.
This prompt is its only input. Use no tools, read no files and take no action; the reply is the whole task.
