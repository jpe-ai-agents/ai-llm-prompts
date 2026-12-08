---
type: LLM Prompt Fragment
title: Status line metric scale
description: Shared graded colour scale for per-metric status lines and the fixed axis for percentage trend lines.
resource: prompt://dryvist/auto-ai-agent/slack-reporting/metric-scale
tags:
- slack
- autonomous-agent
- reporting
timestamp: '2026-12-08T15:00:00Z'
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

Status lines: one component and one metric per line, each starting with one mark from this scale, worst to best: 🔴 🔺 🟥 🔸 🔶 🟧 🟠 🟨 🟡 🟩 🟢. Each metric sets its own thresholds for the marks. Example, for a share of target where 100% is ideal: 🔴 under 1%, 🔺 1 to 5%, 🟥 5 to 10%, 🔸 10 to 20%, 🔶 20 to 30%, 🟧 30 to 40%, 🟠 40 to 50%, 🟨 50 to 65%, 🟡 65 to 80%, 🟩 80 to 100%, 🟢 at or above target (when lower is better, share = target ÷ value). Lines without a value use ⚪ unmeasured, ⚫ down or off, 🟤 stale data, 🔵 informational, 🟣 waiting on the operator. Work items use 🟢 live, 🟩 merged, 🟡 in review, 🟠 in progress, 🔴 blocked, 🟣 waiting on the operator, ⚪ not started. A trend line of a percentage whose ideal is 100% is drawn on a fixed 0 to 100% axis, so a flat line near 0% still shows the gap.

Machine-readable form:

```yaml
metric_scale:
  summary: "Status lines: one component and one metric per line, each starting with one mark from this scale, worst to best: 🔴 🔺 🟥 🔸 🔶 🟧 🟠 🟨 🟡 🟩 🟢. Each metric sets its own thresholds for the marks. Example, for a share of target where 100% is ideal: 🔴 under 1%, 🔺 1 to 5%, 🟥 5 to 10%, 🔸 10 to 20%, 🔶 20 to 30%, 🟧 30 to 40%, 🟠 40 to 50%, 🟨 50 to 65%, 🟡 65 to 80%, 🟩 80 to 100%, 🟢 at or above target (when lower is better, share = target ÷ value). Lines without a value use ⚪ unmeasured, ⚫ down or off, 🟤 stale data, 🔵 informational, 🟣 waiting on the operator. Work items use 🟢 live, 🟩 merged, 🟡 in review, 🟠 in progress, 🔴 blocked, 🟣 waiting on the operator, ⚪ not started. A trend line of a percentage whose ideal is 100% is drawn on a fixed 0 to 100% axis, so a flat line near 0% still shows the gap."
  share: "higher is better: value / target; lower is better: target / value"
  scale: ["🔴", "🔺", "🟥", "🔸", "🔶", "🟧", "🟠", "🟨", "🟡", "🟩", "🟢"]
  example_share_of_target_bands:
    - {from_percent: 0, mark: "🔴"}
    - {from_percent: 1, mark: "🔺"}
    - {from_percent: 5, mark: "🟥"}
    - {from_percent: 10, mark: "🔸"}
    - {from_percent: 20, mark: "🔶"}
    - {from_percent: 30, mark: "🟧"}
    - {from_percent: 40, mark: "🟠"}
    - {from_percent: 50, mark: "🟨"}
    - {from_percent: 65, mark: "🟡"}
    - {from_percent: 80, mark: "🟩"}
    - {from_percent: 100, mark: "🟢"}
  unmeasured: "⚪"
  percent_trend_axis: [0, 100]
```
