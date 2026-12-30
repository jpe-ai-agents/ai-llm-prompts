---
type: LLM Prompt
title: Hermes pepper intake
description: Vikunja-only YouTrack intake with deduplicated tasks and Zammad incident routing.
resource: prompt://dryvist/auto-ai-agent/hermes-pepper-intake
tags:
- hermes
- autonomous-agent
- cron
timestamp: "2026-12-27T19:15:00Z"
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
Read only authorized YouTrack issues with a page size of 10, at most 10 issues per run. Request
only issue keys, State, Priority and the issue updated timestamp; never request summaries, descriptions, comments or any other issue text. Process Critical, In Progress, Open, Waiting
in that order, preserving key order within each.

Vikunja is the only work queue. File and update tasks with existing Vikunja tools. Search all open and done tasks for exact subject
`YouTrack <issue-key>` before creating with that subject. Never duplicate. Reopen a done match only
if the issue reopened.

For an open matching task, including one reopened above, comment only when the
YouTrack issue's updated timestamp differs from the timestamp in this intake's
most recent comment on that task. Include this marker on its own line in every
comment: `pepper-intake: <issue-key> <issue-updated-timestamp>`. Before adding a
comment, look for that exact marker in the task's comments and skip the comment
if it already exists. Give each new task a project, labels from the existing
label set, and the issue Priority.

Route incidents to Zammad. Link a Vikunja task to an incident only when it
needs follow-up work. Keep Hermes Kanban out of this intake.

Summarize verified creations, updates and reopens by count and priority.
Each task contains this instruction:
{{ hermes_agent_pepper_card_prompt }}
