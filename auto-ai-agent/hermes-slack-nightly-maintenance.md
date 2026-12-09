---
type: LLM Prompt
title: Hermes Slack nightly noise review
description: Review one day of non-human Slack activity and post changed noise and critical-alert findings.
resource: prompt://dryvist/auto-ai-agent/hermes-slack-nightly-maintenance
tags:
- hermes
- autonomous-agent
- slack
- nightly
timestamp: '2026-12-08T20:33:58-05:00'
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Run the nightly Slack noise review for the previous 24 hours. Post only changed findings to the scheduled status-channel target.
