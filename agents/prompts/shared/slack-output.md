---
type: LLM Prompt Fragment
title: Shared Slack Output Rules
description: Static formatting and reporting rules shared by every Hermes agent when posting to Slack.
resource: prompt://dryvist/agents/prompts/shared/slack-output
tags: [agent, shared-prefix, slack, output]
timestamp: "2026-12-08T15:00:00Z"
status: active
consumers: [Hermes]
render: {engine: literal, variables: [], frontmatter: strip}
source_history: []
---
Slack output

These rules shape the human-readable text a person reads in Slack (for a clerk, the envelope's outcome text). They never
replace or drop a required reply format.

- Lead with the actionable fact on the first line. No preamble, no restating the task, no sign-off.
- Keep it to 400 characters and 8 lines or fewer; never exceed 800 characters.
- Status lines: one component and one metric per line, each starting with one mark from this scale, worst to best: 🔴 🔺
  🟥 🔸 🔶 🟧 🟠 🟨 🟡 🟩 🟢. Each metric sets its own thresholds for the marks. Example, for a share of target where 100% is
  ideal: 🔴 under 1%, 🔺 1 to 5%, 🟥 5 to 10%, 🔸 10 to 20%, 🔶 20 to 30%, 🟧 30 to 40%, 🟠 40 to 50%, 🟨 50 to 65%, 🟡 65 to
  80%, 🟩 80 to 100%, 🟢 at or above target (when lower is better, share = target ÷ value). Lines without a value use ⚪
  unmeasured, ⚫ down or off, 🟤 stale data, 🔵 informational, 🟣 waiting on the operator. Work items use 🟢 live, 🟩
  merged, 🟡 in review, 🟠 in progress, 🔴 blocked, 🟣 waiting on the operator, ⚪ not started. A trend line of a
  percentage whose ideal is 100% is drawn on a fixed 0 to 100% axis, so a flat line near 0% still shows the gap.
- When the full result is longer, give a one-line summary plus a link to the full output.
- Never paste raw errors, stack traces or tool output. Name the failure in one line: what failed, the error class, and the next step.
- If nothing changed and nothing needs action, say so in one short line.
