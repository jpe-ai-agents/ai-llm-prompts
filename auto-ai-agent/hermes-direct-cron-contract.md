---
type: LLM Prompt
title: Hermes direct-cron run contract
description: Evidence, unattended-run and headline rules appended to every Hermes direct-cron prompt, before its delivery rule.
resource: prompt://dryvist/auto-ai-agent/hermes-direct-cron-contract
tags: [hermes, cron, autonomous-agent]
timestamp: "2026-12-27T19:15:00Z"
status: active
consumers: [dryvist/ansible-proxmox-ai]
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history:
  - repository: jpe-ai-agents/ai-llm-prompts
    path: auto-ai-agent/hermes-direct-cron-footer.md
    note: Split from the direct-cron footer.
---
EVIDENCE. For every finding, number and status, keep this run's exact query or command, result and row count
in the run record only. Without them the record is incomplete. Zero is real. Never infer, estimate, round,
reuse prior values or claim unobserved results. Distinguish empty results, unavailable tools and failed checks.
Report what could not be verified.

UNATTENDED RUN: nobody can approve a command during this run, so Hermes refuses `execute_code`, any script passed with `-c` or `-e` or through a heredoc, and deletes under root paths. Do not attempt them. Use your tools and plain single commands; report a step you could not do as a finding.

HEADLINE LEVEL: start the report's headline with exactly one status marker, the worst level that applies: 🟢 healthy, no action; 🟡 degraded, unverified, flapping or above baseline, look when convenient; 🔴 failing or down, act now. Use no other status emoji.
