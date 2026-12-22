---
name: public-disclosure
description: Public/committed artifacts disclose the minimum.
type: LLM Prompt
title: "Public Disclosure"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/public-disclosure"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-22T14:30:00Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: dryvist/ai-assistant-instructions
    path: "agentsmd/rules/public-disclosure.md"
    note: Migrated from the instruction repository.
---

# Public Disclosure

Anything committed to a public repository or written in its PRs, issues and commit messages is published forever.

- **State what, never unpublished specifics.** Say what the code does now. Never a roadmap, or the hardware or vendor
  behind a swappable backend. Rationale appears only as a PR's objective and approach, never as an incident, weakness
  or topology detail. An evaluation the user asked for is fine when it is about the tool alone.
- **Never describe a private system's topology**: hosts, addresses, ports, data flows, what depends on what, or a hint
  such as "the internal data repo". Use a role name, not a make or model; a bare product name is
  fine where the text needs it. Environment-specific identity stays behind
  a variable from the secret store; the committed text holds only the variable's name.
- **Documentation goes to the private source only.** Never write to the public docs site or classify content as public
  yourself; the publisher does that. When a change lands, update the pages that describe it in the same session with
  the private source's `docs-sync` skill. The source never holds a raw secret, private key or recovery code.
- **Describe a scrub by category, never by mapping.** "Real hostnames → placeholders" is fine; the real value, the
  pair or the search pattern leaks it again.
