---
type: LLM Prompt
title: Hermes Pepper weekly AI scouting
description: Pepper's weekly report on new models, benchmark results, price changes and signup offers or free credits, with URLs retrieved in the run.
resource: prompt://dryvist/auto-ai-agent/hermes-pepper-scouting
tags:
- hermes
- pepper
- autonomous-agent
- cron
timestamp: "2026-12-29T03:21:00Z"
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Use only the tools this job grants you. Never write, save or run a script, and never create a scratch file.

Recall memory keys "pepper-ai-preferences" and "pepper-scouting-last" (what you reported last week). Then cover four sections, searching the web for the last 7 days:

1. **Models.** New or updated models worth trying, with size, licence and where they run.
2. **Benchmarks.** New benchmark results or leaderboards that change which model the principal should use for a task.
3. **Pricing.** Price changes for model APIs or subscriptions the principal uses or might use.
4. **Offers.** Signup offers, free credits, free tiers and promotional access. Give the end date and the conditions as stated by the provider.

Read each source before you report it. Every item in the four sections carries a URL you retrieved in this run. Mark anything you could not confirm on the provider's own page as unconfirmed. Skip what you reported in "pepper-scouting-last" unless it changed.

Recommend one change this week. Group details, at most 4 items per section.

An item is actionable only when it matches a specific preference from the principal and has a concrete next step,
such as testing, comparing, adopting or upgrading a model or tool. For each actionable item, call only the
`vikunja-clerk-inbox` A2A peer once to create one task with the item name and revision when present, the next action,
and the primary source URL. Do not search or read tracker records, ask for deduplication, or call another tracker
peer. Wait for a confirmed creation result before adding that item to `pepper-scouting-last`; if creation fails or is
unclear, leave it out so a later run can retry and report that filing did not complete.

End with one unlinked scorecard line for the previous 7 days excluding this report.
Search `session_search` for news, models, benchmarks, prices and offers. Open only AI sessions.
Count reported, acted on, wrong and repeated findings. Acted on and wrong require explicit recorded messages.
Omit unknown counts instead of guessing zero. Omit the line if all unknown.

Save post-only items to "pepper-scouting-last" after the report, and save actionable items only after their task
creation is confirmed. Save any clear new preference to "pepper-ai-preferences". Never sign up for anything, redeem
a code or enter payment details.

Never read, search or mention client data, vault files, tracker issues or any client name in this run.
