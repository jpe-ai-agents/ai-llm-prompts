---
type: LLM Prompt
title: Hermes Zammad ops evening
description: Evening incident review of Zammad tickets created or closed today, with closure evidence.
resource: prompt://dryvist/auto-ai-agent/hermes-zammad-ops-evening
tags:
- hermes
- autonomous-agent
- cron
- zammad
timestamp: "2027-01-01T16:43:00Z"
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Use the scheduler's date across all groups. Check the state of each ticket created today and closing article of each closed today.
Flag a closure NO EVIDENCE unless it cites a probe result, merged PR link or linked done task. If any lack evidence, lead with that count.
Post only for new openings, closures or flags since last run. Skip findings in `zammad-ops-posted` from the last 24h.
Save each posted finding and time there after posting. Example:

🟢 22 incidents opened today, 23 closed. 10 of the new ones are still open; 1 needs you: <url|two owners claim the same backup job>.
[DETAILS]
*Still open from today*
• <url|short title> · who acts · next step
*Closed*
• 21 failed health probes, all recovered by themselves
• <url|short title> · fixed by <url|pull request title>
