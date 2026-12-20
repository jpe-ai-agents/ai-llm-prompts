---
name: secrets-separation
description: "The secrets method: paths, zones, identities, grants, engines, credential handling. Read before creating, moving, granting or consuming any credential."
type: LLM Prompt
title: "Secrets separation"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/secrets-separation"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-19T19:17:00Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history:
  - repository: dryvist/ai-assistant-instructions
    path: "agentsmd/rules/on-demand/secrets-separation.md"
    note: Migrated from the instruction repository.
---

# Secrets separation

Services, identities and grants are private data in the estate's private documentation.

## One path grammar

Every static secret sits at one of these shapes, and nowhere else:

```text
<zone>/<service>/<instance>/<access>          access = ro | rw | self
admin/<zone>/<service>/<instance>/<scope>     scope  = admin | management | owner | root
config/<service>/<instance>                   non-secret settings
config/<zone>/<service>/<instance>/<access>   one leaf's device settings; no admin/ mirror
```

- **`ro`** reads, **`rw`** writes, **`self`** holds what only the service itself reads.
- **One leaf, one access level.** Read and write keys never share a leaf.
- **`<instance>`** is the consumer, or the deployment for a service-owned credential. Across deployments: `<deployment>-<consumer>`. Two consumers never share an instance.
- **One zone per pair.** A service/instance pair exists in exactly one zone.

## Field names are derived, never chosen

Field names are uppercase and built from the path:

```text
<SERVICE>_<INSTANCE>_<ACCESS>_<KIND>          ACCESS is the access or, under admin/, the scope
<SERVICE>_<INSTANCE>_<SETTING>                config leaves
<SERVICE>_<INSTANCE>_<ACCESS>_<SETTING>       mirrored config
```

- Each segment becomes uppercase; each `-` becomes `_`.
- `KIND` and `SETTING` come from closed lists in the arrangement schema. New ones need a schema change.
- Secret-adjacent identifiers, like usernames or client IDs, stay in the leaf. Topology (URLs, hosts, ports, account IDs) goes in `config/`.
- Names are unique estate-wide; the secrets role fails when two merged leaves set one field differently.

## Code names four words, never a path

A consumer declares each credential as `{service, instance, access, kind}`. One shared resolver finds the zone in the arrangement and builds the leaf path and field name. No committed file holds a zone mount path or a field name.

## Zones: the boundary is the mount

Each zone is its own mount:

- `int`: services reachable only inside the network
- `ext-ai`: external model-provider usage keys
- `ext-saas`: other internet-reachable vendor keys
- `ext-critical`: internet-reachable and destructive: DNS, cloud accounts, backups, signing
- `admin`: zone mirror, for anything that mints, deletes or re-permissions
- `config`: non-secret topology and settings
- `state`: lease and lock objects

An operator may declare further zones in the arrangement document.

**Placement test.** Ask in order, stop at first yes:

1. Mints, deletes or re-permissions other credentials or users? `admin/<zone>/...`.
2. Reachable from the public internet? The matching `ext-` zone; `ext-critical` if destructive.
3. Otherwise `int`.

Unsure which zone? See `operating-core.md`, "Questions".

## Identity classes and grants

Every identity belongs to one class. The class sets token lifetime, login shape, source network and human gate.

- `everyday`: an interactive agent or tool session doing routine work
- `service`: a workload reading what it runs on
- `sandbox`: a harness whose prompt, tools or output the operator does not fully control
- `automation`: the dedicated unattended identity that converges infrastructure
- `sudo`: short-lived, narrowly scoped elevation, operator-approved at each opening
- `restricted`: reaches an operator-declared zone, human-gated per session
- `operator session`: the human-gated full-access session below

A **grant** is one line: identity, zone, service, instance, access. Only the operator session may use `+` in the zone, service or instance segment; every other grant names the exact zone, service and instance, and `+` only for access.

- **A sandbox identity gets exact leaves**: the paths it consumes, never a subtree or a list capability over neighbours.
- **Everyday, service and sandbox identities are denied every `admin` path** and operator-declared zones.
- **One reader, one credential.** Two consumers never share a login.

## The arrangement is data

The estate keeps one private, version-controlled arrangement document. The role renders every mount, identity and policy from it; a public schema validates it. Roles name no service, identity or grant. Never hand-write a policy; change the document. The role attaches each identity's arrangement policy to that identity's login.

## Grant loop

1. Read the exact path and capability from the denial.
2. Open a PR adding that exact-name grant to the acting identity.
3. A second model reviews it. The store's owner merges an additive exact-name grant alone.
4. Apply the merged render from `main` after the release (next section): zero removals, then a readback.
5. Retry. Record first-seen and cleared times.

A CI check labels a grant escalation-class when it touches system paths, credential minting, identity, auth-method configuration or the requester's own policy. That grant also needs the operator delegate. One session writes the secret store. No agent uses a root or break-glass credential.

## Policy writes

A policy write replaces the whole stored policy and has no compare-and-set. A write built from an older read silently erases anything written since.

- **Write the declared render, never live text plus stanzas.** Render from the arrangement at `main` after the release. Before the write, `git fetch` and confirm the checkout's HEAD equals `origin/main` and `git status --porcelain` prints nothing; stop if either fails. The one exception is an emergency the operator delegate approves: that write still runs under the lease below, and the reason goes in the tracker.
- **Stop when the render removes a path**, even on a run meant to add only. Review each removed path before any write.
- **Hold the flow lock around read, diff and write**: `flow-lock run --flow openbao-policy-<name> --ttl 10m -- <command>`. One lease serializes sessions that share an identity.
- **Re-read the live policy just before the write** and abort when its hash differs from the text you diffed. This backstop narrows the gap; the lease closes it.

## The operator session

One identity has full access: a session the operator opens with a hardware-key touch or single-sign-on approval. It ends after 12 hours and reads and writes every mount and engine. It cannot create a token outliving the session, change its own unlock factor or disable audit. Reads within an identity's grants are pre-authorized.

Never propose a stored key, a pasted token or an identity switch to get past a refusal. Name the missing gate.

## Engines before static secrets

- **Prefer a secrets engine where one exists**: minted credentials are short-lived.
- An engine keeps its own mount. Its management credential lives in the engine's configuration, not a key-value leaf.
- An unconfigured engine is an obstacle (`operating-core.md`, "Never stuck"); never store a static copy.
- **A migration is done only when a live consumer is proven against the new path and the original is deleted.**

## Secret zero

**The run wrapper supplies secret zero and nothing else.** A bootstrap gives a process exactly two things: the store's address and the login pair of the identity it runs as. Every other value resolves from the store at run time. A second wrapper value is a second store.

A hosted cloud thread has forge write through the hosting provider's app only and no secret-store access (`claude-projects.md`).

## Object storage: one bucket per workload, two keys per bucket

- **Every large or distinct data store gets its own bucket**, never a shared key prefix; backups never share.
- **Exactly two scoped keys per bucket**, named after it: a read-only key and a read-write key. Consumers take the narrowest that works.
- Account-wide admin keys are break-glass only. Never used by a service, never stored where a service reads.

## Forge credentials: minted per call, never ambient

- **Mint at call time, in the shell that will use it**, never at environment load.
- **Mint the narrowest scope the call needs.** Read for anything that only reads; a repo-scoped write credential only to write.
- **Interactive wrappers are shell functions or aliases**, absent from the agent shell; use the underlying command the operator's local notes name.
- **Tag the mint with an agent-naming identity**, so leases and audit entries tell one harness and session apart.
- **A minted installation credential has no user identity.** A call asking "who am I" is refused; use resource-scoped calls instead.

Helper names, variables and endpoints live in operator-local files, never a committed artifact.

## Handling a credential

- **Never print a value.** Capture it into a variable; no echo, verbose HTTP client or environment dump.
- **Never put a credential in a command's arguments**, a file, or a brief to another agent. Pass it in memory or a file descriptor.
- **Record the accessor at mint time**, held in memory with the token.
- **Revoke in an EXIT trap in the same shell**, set before use, so every exit path revokes it. Expiry is not revocation.
- **Never hand-type a credential into a shared store.** Generate it idempotently at the source, the least-shared place it is first used.

## Access: certificate first, break-glass never casually

Try the rungs in order:

1. **The certificate authority.** Sign an ephemeral keypair, use it, discard it.
2. **A legacy shared key**, only while its retirement is unfinished.
3. **Break-glass admin credential**: only after both fail. Say so in the write-up.

- **Never weaken host verification**: no disabling strict checking, no accept-on-first-use, no discarding known-hosts. Remove the stale entry, re-verify the host, and record why.
- **An SSH certificate principal is not the login user.** Test as the configured login user before concluding the authority is missing.

## The failure signature to expect

- An HTTP 429 from a secret-store standby means it is healthy.
- A helper that exits successfully having exported nothing is the bug; a credential helper fails loudly.
- **A source-address or network-class refusal is not a broken credential.** Check the caller's network class before rotating or recreating anything.
- An empty list from a read identity is a permission result, not evidence that nothing is there.
