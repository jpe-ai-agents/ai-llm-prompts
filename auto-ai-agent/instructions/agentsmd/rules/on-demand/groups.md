---
name: groups
description: Everything we build belongs to one of 16 fixed groups; how to pick the group, name the thing and place it
type: LLM Prompt
title: "Groups"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/groups"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-25T21:00:00Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: jpe-ansible/homelab-contracts
    path: "schemas/groups-v1.json"
    note: The names and what each group holds come from this file.
---

# Groups

Every repository, state, deployment project, secret, dashboard, alert, task and page belongs to exactly one of 16
groups. The list is fixed: `proxmox`, `networking`, `security`, `database`, `storage`, `cicd`, `observability`,
`productivity`, `llm`, `hermes`, `agents`, `automation`, `media`, `smarthome`, `business`, `workstation`.

What each group holds stands in one file, and everything else is generated from it or checked against it:
<https://github.com/jpe-ansible/homelab-contracts/blob/v5/schemas/groups-v1.json>.

## Pick the group

- Ask what the thing does for its user, not which tool it is built with. A dashboard about storage is `storage` data in
  an `observability` tool: the tool's code is `observability`, the dashboard's folder is `storage`.
- `llm` runs a language model or leads to one. `agents` are coding agents. `hermes` is only Hermes. `automation` builds
  workflows from blocks.
- Two groups fit: split the thing. A group that seems to be missing is a question for the operator, never a new name.

## Name and place it

| What | Form |
| --- | --- |
| Code anyone can use | `ansible-collection-<name>`, `terraform-<provider>-<name>`; nothing of ours inside |
| Our own values, inventory and plays | `ansible-<group>`, `tf-<group>` |
| Repository | GitHub topic `group-<group>`, and the group in the first line of the README and in its `AGENTS.md` |
| Project, folder, label | The group's name, spelled as above |

These keep their own scheme: Slack channels, storage folders, log indexes, secret paths, DNS names, machine numbers and
GitHub organizations.

## Rules

- New code goes to its group's repository from the first commit, never to a shared one "for now".
- A group works alone: its run reads only its own repository and inventory, and the published collections.
- A move counts when the old copy is deleted, after a green real run from the new place.
- Reusable code meets the registry's publishing rules when it arrives, not later.
