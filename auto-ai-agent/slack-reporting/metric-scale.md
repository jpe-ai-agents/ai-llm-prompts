---
type: LLM Prompt Fragment
title: Status line metric scale
description: Shared graded colour scale for per-metric status lines and the fixed axis for percentage trend lines.
resource: prompt://dryvist/auto-ai-agent/slack-reporting/metric-scale
tags:
- slack
- autonomous-agent
- reporting
timestamp: '2026-12-08T11:00:00Z'
status: active
consumers:
- dryvist/ansible-proxmox-ai
- dryvist/ansible-proxmox-apps
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history:
- repository: jpe-ai-agents/ai-llm-prompts
  path: auto-ai-agent/slack-reporting/metric-scale.md
  note: canonical definition; consumers load the machine-readable block from this file
---
This file is the single definition of the per-metric status scale. Every Slack status writer copies the sentence below
verbatim, and the judge test keeps those copies identical.

Status lines: one component and one metric per line, each starting with the mark for the metric's share of its target: 🔴🔴 under 1%, 🔴🟠 1 to 10%, 🟠🟠 10 to 25%, 🟠🟡 25 to 50%, 🟡🟡 50 to 75%, 🟡🟢 75 to 100%, 🟢🟢 at or above target, ⚫⚫ unmeasured (when lower is better, share = target ÷ value). A trend line of a percentage whose ideal is 100% is drawn on a fixed 0 to 100% axis, so a flat line near 0% still shows the gap.

Machine-readable form:

```yaml
metric_scale:
  summary: "Status lines: one component and one metric per line, each starting with the mark for the metric's share of its target: 🔴🔴 under 1%, 🔴🟠 1 to 10%, 🟠🟠 10 to 25%, 🟠🟡 25 to 50%, 🟡🟡 50 to 75%, 🟡🟢 75 to 100%, 🟢🟢 at or above target, ⚫⚫ unmeasured (when lower is better, share = target ÷ value). A trend line of a percentage whose ideal is 100% is drawn on a fixed 0 to 100% axis, so a flat line near 0% still shows the gap."
  share: "higher is better: value / target; lower is better: target / value"
  bands:
    - {from_percent: 0, mark: "🔴🔴"}
    - {from_percent: 1, mark: "🔴🟠"}
    - {from_percent: 10, mark: "🟠🟠"}
    - {from_percent: 25, mark: "🟠🟡"}
    - {from_percent: 50, mark: "🟡🟡"}
    - {from_percent: 75, mark: "🟡🟢"}
    - {from_percent: 100, mark: "🟢🟢"}
  unmeasured: "⚫⚫"
  percent_trend_axis: [0, 100]
```
