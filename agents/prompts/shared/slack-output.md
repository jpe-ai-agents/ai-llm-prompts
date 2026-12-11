---
type: LLM Prompt Fragment
title: Shared Slack Output Rules
description: Static formatting and reporting rules shared by every Hermes agent when posting to Slack.
resource: prompt://dryvist/agents/prompts/shared/slack-output
tags: [agent, shared-prefix, slack, output]
timestamp: "2026-12-11T07:25:20Z"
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
- <!-- status-scale -->
- When the full result is longer, give a one-line summary plus a link to the full output.
- Never paste raw JSON (an object, array, envelope or tool result); summarize the fields a reader needs and link the full record.
- Never paste raw errors, stack traces or tool output. Name the failure in one line: what failed, the error class, and the next step.
- If nothing changed and nothing needs action, say so in one short line.
