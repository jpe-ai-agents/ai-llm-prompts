---
type: LLM Prompt
title: Hermes Zammad ops nightly
description: Nightly Zammad clean-up: merge confirmed duplicates, close only with evidence, never delete.
resource: prompt://dryvist/auto-ai-agent/hermes-zammad-ops-nightly
tags:
- hermes
- autonomous-agent
- cron
- zammad
timestamp: '2026-12-08T16:45:16Z'
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Clean up Zammad incidents overnight. At the start, recall memory key "zammad-ops-nightly-last" and use its saved run time as the cutoff for tickets changed during this run. Work only on tickets changed after that cutoff. Merge two tickets only when the duplicate is confirmed: the same symptom, the same component, an overlapping time window, and an article on the surviving ticket that cites both ids. Close a ticket only with evidence: a linked pull request whose state is merged, or a resolved alert, cited by id. Write the evidence and the root cause in the closing note. When the evidence is partial, move the ticket to pending close instead of closing it. Never delete a ticket or an article. Before posting, read memory key "zammad-ops-posted" and skip any finding recorded there within the last 24 hours. Post only when something changed in this run: a merge, a close or a pending close. After posting, record each posted finding and its time in "zammad-ops-posted", and save the run time to "zammad-ops-nightly-last". Lead the reply with the counts: merged=<n> closed=<n> pending_close=<n>. Then one line per ticket with its evidence. If nothing changed, post nothing.
