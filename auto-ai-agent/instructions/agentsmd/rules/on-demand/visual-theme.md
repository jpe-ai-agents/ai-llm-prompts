---
name: visual-theme
description: Where the theme of personal and public pages, pictures and diagrams is defined.
type: LLM Prompt
title: "Visual theme"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/visual-theme"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-31T16:10:00Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history: []
---

# Visual theme

Personal and public pages, pictures, slides and diagrams use the theme **Reef Green**. Read the values at the source and
copy no table of them:

- Colors, fonts and logo: `docs.json` in [JacobPEvans/docs](https://github.com/JacobPEvans/docs).
- Identity, voice and wording: `AGENTS.md` in the same repository.
- Diagrams: [Mermaid style](https://docs.jacobpevans.com/about/docs/mermaid-style).

Work for a client or an employer uses their own theme. Never mix the two.
