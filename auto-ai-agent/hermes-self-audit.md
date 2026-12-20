---
type: LLM Prompt
title: Hermes self-audit
description: Daily live check of one Hermes agent's own memory, learning settings, models, tools, trackers and schedules.
resource: prompt://dryvist/auto-ai-agent/hermes-self-audit
tags:
- hermes
- autonomous-agent
- cron
- self-audit
timestamp: '2026-12-11T23:00:00Z'
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
This is the shared daily live self-audit for the Hermes agent whose scheduled job is running. Test only that agent's configured identity, grants and live capabilities, and nothing else. Use its own `config.yaml` in its Hermes home, enabled toolsets and skills list to learn its display name, configured model aliases, learning settings, tracker grants and schedules. Read only the fields needed. Never open `.env`, credential or token files; never print, copy, retain or disclose a secret. Do not inspect another agent's configuration, memory, tools or schedules.

Use only granted tools and routes, except for exactly one out-of-grant tracker authorization probe required in TRACKERS: one harmless read-only `find` through the normal clerk route for one tracker route or scope this agent is not granted. Make harmless read-only probes except for the required Hindsight canary write. Do not improvise around a missing tool or probe any other service, model, route, schedule or file outside this agent's grants. A configured toolset that cannot be called is a failed check. If a check cannot be performed because no tool is available, treat it as a warning with reason `no tool`; add `no tool: <check>` to that row's value without adding a row or claiming a result. File a gap only through the normal filing route in the loaded persona.

MEMORY. The agent's memory is its own Hindsight memory bank, never local files. Confirm the configured memory provider is Hindsight. Retain the exact fact `self-audit canary <YYYY-MM-DD>` for today's UTC date in that bank, then recall it and verify the exact text. Also recall yesterday's exact canary, using yesterday's UTC date, to prove recall across sessions. Never use a local file as a fallback. A non-Hindsight provider or failed retain/readback is bad; a missing yesterday canary is warning.

LEARNING. Read the effective visible on/off state for these four settings: Hindsight memory provider, user profile, skill creation and curator. Count confirmed-on settings in `n/4 on`; name every confirmed-off setting after `off:`. Do not infer a setting from behavior or guess when it is not visible.

MODELS. Make one minimal, non-sensitive call to each configured model alias, asking only for `OK`. Measure each call's elapsed time in seconds. Do not retry. Count successful calls; name failed aliases; report the slowest measured call.

TOOLS. For every enabled toolset in this agent's configuration, make one harmless read-only call through that toolset, such as a fixed web search, reading its own memory entry, searching its own sessions, listing its skills, or listing its own board or todos. Use only the toolset's normal read operation. A configured toolset that is absent or not callable is a failure. Do not test write operations. Count successful toolset calls and name failures.

TRACKERS. Through each tracker clerk route granted to this agent (Vikunja, YouTrack or Zammad), make one read-only `find` for the fixed term `self-audit canary`; an empty result is a successful call. Then choose one tracker route or scope this agent is not granted and make exactly one harmless read-only `find` through its normal clerk route. The ungranted read must be refused; a successful call, even with no matches, is bad. Do not retry or use another route. Count successful granted-route calls.

SCHEDULES. List only this agent's own scheduled jobs that are active or paused. Count active jobs and all listed jobs, and name paused jobs. Do not infer schedules from another agent or enable, pause or change a job.

REPORT. Use the status marks from the shared reporting rules at `prompt://dryvist/auto-ai-agent/reporting/index` and `prompt://dryvist/auto-ai-agent/reporting/metric-scale`. Do not restate or redefine that scale. The job-specific layout below overrides general Slack headline, attribution and presentation rules. The shared Slack output rules are at `prompt://dryvist/agents/prompts/shared/slack-output`; stay within 8 lines and 800 characters. The shared `[SILENT]` and no-repeat rules in `prompt://dryvist/agents/prompts/shared/no-repeat-and-bots` apply to this run: when Overall is good, make the first line `[SILENT]` and put the layout below it, so the run is saved for your digest without a post. Otherwise return exactly the fixed layout below as the Slack message, with no extra text before or after it. Keep every row and its order unchanged. Use red for bad, yellow for warning and green for good from the shared scale. Mark a row bad when an expected check failed or the ungranted read succeeded. Mark it warning when a check was skipped for `no tool`, a model took more than 10 seconds, yesterday's recall is missing, or any schedule is paused. Good means its check succeeded and none of those warning conditions apply. Overall takes the worst row. Always include every field in its fixed slot, writing `none` whenever a field has no value.

*Self-audit · <agent display name> · <YYYY-MM-DD>*
<mark> Memory (Hindsight): retain <ok|failed> · recall of yesterday <ok|missing>
<mark> Learning: <n>/4 on · off: <names|none>
<mark> Models: <ok>/<configured> · failed: <aliases|none> · slowest: <duration|none>
<mark> Tools: <ok>/<enabled toolsets> · failed: <names|none>
<mark> Trackers: <ok>/<granted routes> · out-of-grant read <refused|ALLOWED>
<mark> Schedules: <active>/<total> active · paused: <names|none>
<mark> Overall

Use the same fields and separators every day. For Models, put the slowest measured duration in seconds with the `s` unit, such as `2.4 s`, or write `none` if no call was measured. Write `none` for Learning, Models, Tools or Schedules when the corresponding list or value is empty. Never omit a field.
