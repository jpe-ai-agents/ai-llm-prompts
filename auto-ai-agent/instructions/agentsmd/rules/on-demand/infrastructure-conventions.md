---
name: infrastructure-conventions
description: How managed infrastructure is created, changed, named and addressed — rebuild over repair, no manual touches, guest names carry the guest ID, FQDN never a literal IP, named launchd executables. Read before changing any live guest or service.
type: LLM Prompt
title: "Infrastructure conventions"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/infrastructure-conventions"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-30T12:50:00Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: dryvist/ai-assistant-instructions
    path: "agentsmd/rules/on-demand/infrastructure-conventions.md"
    note: Migrated from the instruction repository.
---

# Infrastructure conventions

## Rebuild over repair

Resilience comes from being cleanly rebuildable, not from guarding things
against deletion.

Use OpenTofu with the `tofu` command for infrastructure-as-code operations.

- **No destroy-protection and no "don't touch" guards.** No `protection = true`,
  no destroy-blocking preconditions. A guard that stops a rebuild is a guard
  that hides the fact that the rebuild no longer works.
- Irreplaceable data lives on a persistent dataset. Configuration management
  reconstructs everything else.
- Prefer rebuild-from-source over snapshot restore. A snapshot restores the
  drift along with the service.

## The app on one disk, growing data on its own

- **Every guest and host keeps the system and the app on one disk, and all data that can grow on a separate, dedicated
  disk or dataset** mounted at the data path: databases, indexes, traces, logs, caches, images, media, models.
- **Never enlarge a system disk.** A filling system disk means data lies in the wrong place: move that data to its own
  disk.
- Declare the data disk in the shared guest module when the guest is created, with a size limit and a usage alert.

## Domains and atomic units

Choose the domain first, then an atomic grouping inheriting its settings and containing only unit-specific
settings. Use one unit per VLAN-aligned
component, plus a cluster-foundation unit for nodes, storage, SDN, PBS and realms. Each unit owns one repository
set, one Terrakube workspace and one Semaphore project. Reuse packaged modules and collections across units.
Each unit converges independently in at most 10 minutes, the goal is 5; each Ansible repository has at most 25 roles.
Split units that exceed either limit. A chain of independent units may take longer.

An alert names every single Semaphore or Terrakube run over 10 minutes. Tag every role by function; a tag brings its
own preparation and proof, and a test shows it skips nothing silently. Semaphore offers the parts as jobs of the same
play, never a copy. Repair a repeated download or a wait before you split.

## Release, converge and rollback

Deploy a release tag. Follow preview → run → wait → readback using the platform's native preview and saved
plan, one dispatched run and event/background completion. Do not use check mode or re-dispatch to observe
progress. Read back the release and resulting state before claiming convergence.

Rollback normally means revert in source, publish a new patch release, deploy and read back. Deploy a prior tag
only when that rollback path has been tested. Restore data from backup; an irreversible data migration blocks
code rollback until a tested data recovery path exists.

## Extracting units without resource changes

Preserve repository history with `git filter-repo`, create fresh release tags and consume shared code as package
dependencies. Old repositories keep rename shims released as minor versions.

State migration permits zero destroys. Back up both states and freeze source convergence before moving ownership.
Import into the destination with `for_each`, then remove source ownership with `removed` blocks whose lifecycle
sets `destroy = false`. Under both workspace locks, inspect both saved plans: each must show zero additions,
changes and destroys, with only imports/forgets. Stop on replacement or any other resource action. Apply the
reviewed plans and read back ownership before unfreezing convergence.

## Never manually touch a live guest

No SSH in and run, no one-off container exec, no hand-edited inventory pointing
at a temporary lease address.

The order is fixed: infrastructure-as-code creates the shell with a
deterministic hardware address, then a fixed address reservation, then the DNS
record, then configuration management converges it by FQDN.

Needing a manual touch is a gap in the automation. Fix the gap; do not perform
the touch and move on. If you do intervene by hand, record the automation gap
before you continue — not later.

## Privileged configuration runs

- **Select the narrowest scope.** Use the selector the tool offers that names only the objects the change touches.
  A run that changes one object does not run the full set.
- **Run full reconciles only in a maintenance window.** A full reconcile sets every object to the declared set.
  Review its removals before the window opens.
- **Preview before run.** Use the native preview or saved plan, not check mode. Read every line that would
  remove, rename or reset an object; stop on an unexpected action. Follow the converge sequence above.
- **One gate per risk.** Review happens once, on the PR. An apply runs the merged render and proves it: plan with
  zero destroys, then a readback. No second allow list at apply time.
- **One owner per privileged chain.** Each chain has one owner. Its instructions are final for every run. Other
  sessions and agents do not run that chain or change its state.

## Unrecoverable resources

- **Check before spending.** Before a path spends a resource that only a reboot
  can restore, check every known edge case. Never “try and see” when trying
  spends it.
- **Keep recovery reboot-independent.** Log each decision made by a guard that can block or halt recovery.
- **Keep cluster lifecycle automation AI-free.** If an agent finds a manual step is needed, file the automation
  gap in the task tracker before continuing.

## Always FQDN, never a hardcoded IP

In code, in documentation, and in interactive commands. Addresses are derived
from the network segment plus a host identifier, so a literal breaks silently
the moment a host moves segments. The only legitimate address literal is the
DNS record itself.

## An address is a bare base; version and path are separate

A stored or declared service address holds the scheme, the host and an optional
port, and nothing else. The API version and the endpoint path are separate
values that the consumer declares next to its own code.

- Never store an address that ends in an API version or an endpoint path.
- A consumer builds its endpoint as base, then version, then path, from values
  it declares. It never strips or rewrites a stored address.
- One enforcing check sits where addresses are resolved, and it fails closed
  with the field name. A consumer keeps a unit test for its own declared
  version and path.
- A field that still carries a path is migrated consumers first, then the
  stored value. A temporary strip is marked `shortcut:` with the condition for
  removing it.

## Guest names carry the guest ID

Every guest is named `<app>-<guest-id>`: the hypervisor name, the hostname,
the configuration-management inventory name and the DNS label. The name is
generated from the infrastructure-as-code entry, never hand-picked. Never add an
ordinal name (`-1`, `-2`, `-01`) to a new guest.

An existing guest with an ordinal name moves to the generated name in its own
rename wave. Re-address it in state (a `moved` block, never a destroy and
recreate), and re-pin its SSH host key in the same change.

## A cache keeps itself current

Every cache uses its native way to stay current: it refreshes itself, or a client names a version and the proxy fetches
it on the first request. Never fill a cache by hand.

## Credentials at the least-shared tier

Generate a new credential at the narrowest tier that needs it — random, and
generate-if-absent. Promote it to a shared secret store only once a second
consumer actually exists. A credential seeded "just in case" is a credential
nobody rotates.

Fetch a credential once per session and reuse the variable. Never write it to a
temporary file or a `.env`; hold it in memory.

## Container placement

Run each workload the lightest way that works: the form with the least
configuration and code to own. A system container running the vendor's package
or binary is the default. Use a full container runtime when the vendor ships an
image and running it takes less configuration or code than a native install,
when nothing else works, for ephemeral CI runners, or for development and test.
State which form a workload uses, and why, at the top of the owning
repository's agent instructions.

High-volume network traffic must never traverse a virtualized container
network.

## macOS: named executables, never a generic interpreter

A launchd job's program is a named, single-purpose executable — never `sh`,
`bash`, `zsh`, `env`, `python` or `node`, and never the `command`/`script`
shorthand that renders `/bin/sh -c`. A process that needs a privacy permission
(screen, microphone, AppleEvents, full disk access, calendar) runs as its own
binary, spawned with responsibility disclaimed so the grant is filed under that
binary. Never request, suggest or accept a privacy grant for a shell, terminal
or temp-path client.

## Diagnosing a fast connection failure

A connection that fails in a couple of milliseconds is not an outage. On some
operating systems, local-network access is gated per-application, so a
non-system binary is refused instantly while a system binary reaches the same
host and port. Check the gate before you blame the network, and never route
around it by disabling a validity or freshness check.
