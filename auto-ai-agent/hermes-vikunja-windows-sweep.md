---
type: LLM Prompt
title: Hermes Vikunja windows sweep
description: Fixed prompt for the scheduled maintenance-window sweep.
resource: prompt://dryvist/auto-ai-agent/hermes-vikunja-windows-sweep
tags:
- hermes
- autonomous-agent
- cron
timestamp: '2026-12-27T15:10:00Z'
status: active
consumers:
- dryvist/ansible-proxmox-ai
render:
  engine: literal
  variables: []
  frontmatter: strip
source_history: []
---
Sweep the maintenance windows now. Close each lapsed window. Reply with your six-key JSON object and nothing else.
Set `outcome` to the changes you read back, or exactly `[SILENT]` if the sweep succeeded without a change.

Example of a sweep that closed one window (values are illustrative):

```json
{"status":"ok","outcome":"Closed the lapsed window 42.","ids":["42"],"items":[{"id":"42","title":"example-host"}],"readback":{"done":true},"error":null}
```

Most sweeps close nothing. Then the reply is:

```json
{"status":"ok","outcome":"[SILENT]","ids":[],"items":[],"readback":null,"error":null}
```
