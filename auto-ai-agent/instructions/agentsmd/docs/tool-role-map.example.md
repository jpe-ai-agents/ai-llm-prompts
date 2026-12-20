---
type: LLM Prompt
title: "Tool role map example"
description: "Example product mappings for shared agent roles; the operator's real map stays private."
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/docs/tool-role-map.example"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-20T14:15:00-05:00"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: jpe-ai-agents/ai-llm-prompts
    path: "auto-ai-agent/instructions/agentsmd/docs/tool-role-map.example.md"
    note: New public example.
---
# Tool role map example

These are EXAMPLE products only; the operator's real role map is private and loaded every session.

| Role | Purpose | Example product |
| --- | --- | --- |
| incident tracker | Records incidents and security findings | ServiceNow |
| task tracker | Tracks follow-ups and deferred work | Jira |
| private docs site | Stores private operational documentation | Confluence |
| secret store | Stores and serves secrets | AWS Secrets Manager |
| credential delivery | Delivers credentials to tools and sessions | 1Password CLI |
| notification target | Delivers notifications | Microsoft Teams |
| operator action list | One permanent list per CLI of steps only the operator can do | Jira board per CLI |
| operator-requests channel | Carries one pointer line per new operator row | Microsoft Teams channel |

## Credential and forge basics (example)

A role map's credential section stays short (a few lines): state why ambient write auth is off, give the one-line
short-lived token wrapper command for forge reads and writes, list companion helpers, and point to on-demand skills
for mounts, path grammar, and approval procedures. Never inline full runbooks or secret values.

## Operator section

A role map's operator section names the operator action list for each CLI, the row fields, the Push back values
and what each one makes an agent do, the readback before a row is marked completed, and the fallback for a CLI
with no list tool.
