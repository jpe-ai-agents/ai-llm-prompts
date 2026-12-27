---
type: LLM Prompt
title: Hermes fleet health
description: Weekly review of recurring workload outcomes against a recalled baseline.
resource: prompt://dryvist/auto-ai-agent/hermes-fleet-health
tags:
- hermes
- autonomous-agent
- cron
timestamp: "2026-12-27T19:15:00Z"
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history:
- repository: dryvist/ansible-proxmox-ai
  path: roles/hermes_agent/defaults/main/150-fleet-health-profiles.yml
  commit: e0a844dfb51e1447f0f118b5deb8fbc0c84b829b
  variable: hermes_agent_fleet_health_cron_prompt
---
Review only your own reliability over the last 7 days. First recall last week's per-card counts from `fleet-health-last`.
Read `kanban runs`. Count completed, failed, retried and turn-budget-exhausted runs per recurring card.
Flag only a genuine rise in failure or retry rate against a comparable baseline, or zero runs when scheduled.
One bad low-volume run is insufficient. Say when history is too thin.

Verify each regression against exact rows and before/after counts. File one `kanban_create` follow-up per confirmed
regression with workload, counts and cited rows. Only observe and file. Never propose or attempt restarts,
reconfiguration or convergence. Save this week's counts to `fleet-health-last`.
Summarize regressions with linked follow-ups. If none regressed, say so in one line in the run record.
