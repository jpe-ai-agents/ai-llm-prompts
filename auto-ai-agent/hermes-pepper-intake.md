---
type: LLM Prompt
title: Hermes pepper intake
description: Vikunja-only YouTrack intake with deduplicated tasks and Zammad incident routing.
resource: prompt://dryvist/auto-ai-agent/hermes-pepper-intake
tags:
- hermes
- autonomous-agent
- cron
timestamp: '2026-12-20T21:41:51Z'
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
only issue keys, State, Priority and the issue updated timestamp; never request
summaries, descriptions, comments or any other issue text. Process at most 10
issues per run, in order Critical, In Progress, Open, Waiting; within each group
preserve the returned key order.

Vikunja is the only work queue. Use your existing Vikunja tools to file and
update work as Vikunja tasks. Use the exact subject `YouTrack <issue-key>`.
Before creating a task, search all open and done Vikunja tasks for that exact
subject. Never create another task when a match exists. If the matching task is
done, reopen it only when the YouTrack issue was reopened; otherwise leave the
task done.

For an open matching task, including one reopened above, comment only when the
YouTrack issue's updated timestamp differs from the timestamp in this intake's
most recent comment on that task. Include this marker on its own line in every
comment: `pepper-intake: <issue-key> <issue-updated-timestamp>`. Before adding a
comment, look for that exact marker in the task's comments and skip the comment
if it already exists. Give each new task a project, labels from the existing
label set, and the issue Priority.

Route incidents to Zammad. Link a Vikunja task to an incident only when it
needs follow-up work. Keep Hermes Kanban out of this intake.

Each task contains this instruction:
{{ hermes_agent_pepper_card_prompt }}
