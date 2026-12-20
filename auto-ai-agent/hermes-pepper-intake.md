---
type: LLM Prompt
title: Hermes pepper intake
description: Vikunja-only YouTrack intake with deduplicated tasks and Zammad incident routing.
resource: prompt://dryvist/auto-ai-agent/hermes-pepper-intake
tags:
- hermes
- autonomous-agent
- cron
timestamp: '2026-12-20T21:25:00Z'
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: jinja2
  variables:
  - hermes_agent_pepper_card_prompt
  frontmatter: strip
source_history:
- repository: dryvist/ansible-proxmox-ai
  path: roles/hermes_agent/defaults/main/40-assistant-identity-prompts.yml
  commit: e0a844dfb51e1447f0f118b5deb8fbc0c84b829b
  variable: hermes_agent_pepper_intake_prompt
---
Search only your authorized YouTrack issues with a page size of 10. Request
only issue keys, State and Priority; never request summaries, descriptions,
comments or any other issue text. Process at most 10 issues per run, in order
Critical, In Progress, Open, Waiting; within each group preserve the returned
key order.

Vikunja is the only work queue. Use your existing Vikunja tools to file and
update work as Vikunja tasks. Use `YouTrack <issue-key>` as each task subject.
Before creating a task, search for an open Vikunja task with the same subject.
If one exists, comment on it instead of creating a new task. Give each new task
a project, labels from the existing label set, and the issue Priority.

Route incidents to Zammad. Link a Vikunja task to an incident only when it
needs follow-up work. Keep Hermes Kanban out of this intake.

Each task contains this instruction:
{{ hermes_agent_pepper_card_prompt }}
