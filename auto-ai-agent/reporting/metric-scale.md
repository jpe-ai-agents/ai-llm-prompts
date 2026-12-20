---
type: LLM Prompt Fragment
title: Status line metric scale
description: Shared graded colour scale for per-metric status lines and the fixed axis for percentage trend lines.
resource: prompt://dryvist/auto-ai-agent/reporting/metric-scale
tags:
- status-lines
- autonomous-agent
- reporting
timestamp: '2026-12-19T03:00:00Z'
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
- repository: jpe-ai-agents/ai-llm-prompts
  path: auto-ai-agent/reporting/metric-scale.md
  note: "moved from auto-ai-agent/slack-reporting/metric-scale.md; the scale is not Slack-specific"
---
This file is the single hand-edited definition of the per-metric status scale. The machine-readable block below holds
every mark. Status writers include the rule with the marker `<!-- status-scale -->`; the Hermes render
(`agents/dify-src/agent.tmpl`) builds the sentence from this block, so no copy is typed by hand. Slack writers use
`slack_scale`, the same bands drawn as numbered circles; other surfaces use `scale`.

Machine-readable form:

```yaml
metric_scale:
  share: "higher is better: value / target; lower is better: target / value"
  # Worst to best. Each metric sets its own thresholds for these marks.
  scale: ["🔴", "🔺", "🟥", "🔸", "🔶", "🟧", "🟠", "🟨", "🟡", "🟩", "🟢"]
  # Slack rendering of the same bands, index for index: workspace custom emoji, 00 worst to 10 best.
  slack_scale: [":scale-00:", ":scale-01:", ":scale-02:", ":scale-03:", ":scale-04:", ":scale-05:", ":scale-06:", ":scale-07:", ":scale-08:", ":scale-09:", ":scale-10:"]
  # Slack emoji fill colours, index for index with slack_scale; perceptual ramp from red through orange and yellow to green.
  slack_scale_colors: ["#DD2E44", "#E6563C", "#ED742E", "#F4900C", "#F8A42F", "#FBB845", "#FDCB58", "#DEC559", "#BEBF5A", "#9CB859", "#78B159"]
  # Example only, for a share of target where 100% is ideal: the band at index i starts at this percent and uses scale[i].
  example_share_of_target_bands: [0, 1, 5, 10, 20, 30, 40, 50, 65, 80, 100]
  no_value:
    - {mark: "⚪", label: "unmeasured"}
    - {mark: "⚫", label: "down or off"}
    - {mark: "🟤", label: "stale data"}
    - {mark: "🔵", label: "informational"}
    - {mark: "🟣", label: "waiting on the operator"}
  work_items:
    - {mark: "🟢", label: "live"}
    - {mark: "🟩", label: "merged"}
    - {mark: "🟡", label: "in review"}
    - {mark: "🟠", label: "in progress"}
    - {mark: "🔴", label: "blocked"}
    - {mark: "🟣", label: "waiting on the operator"}
    - {mark: "⚪", label: "not started"}
  percent_trend_axis: [0, 100]
```
