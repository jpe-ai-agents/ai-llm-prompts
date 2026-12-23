---
name: secrets-separation
description: "Secrets: paths, zones, identities, grants, engines and credential handling. Read before creating, moving, granting or consuming credentials."
type: LLM Prompt
title: "Secrets separation"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/secrets-separation"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-20T01:36:07Z"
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

Services, identities and grants are private data kept in private docs.

## One path grammar

Static secrets use only these shapes:

```text
<zone>/<service>/<instance>/<access>          access = ro | rw | self
admin/<zone>/<service>/<instance>/<scope>     scope  = admin | management | owner | root
config/<service>/<instance>                   non-secret settings
config/<zone>/<service>/<instance>/<access>   one leaf's device settings; no admin/ mirror
```

- `ro` reads; `rw` writes; `self` is read only by the service itself.
- One access level per leaf; read/write keys never share one.
- `<instance>` is the consumer, or service deployment for a service-owned credential. Across deployments use `<deployment>-<consumer>`; consumers never share an instance.
- Each service/instance pair exists in one zone only.

## Field names

Derive uppercase field names from the path:

```text
<SERVICE>_<INSTANCE>_<ACCESS>_<KIND>          ACCESS is access or, under admin/, scope
<SERVICE>_<INSTANCE>_<SETTING>                config leaves
<SERVICE>_<INSTANCE>_<ACCESS>_<SETTING>       mirrored config
```

- Uppercase each segment; replace `-` with `_`.
- `KIND` and `SETTING` come from closed lists in the arrangement schema; adding one requires a schema change.
- Secret-adjacent identifiers (usernames, client IDs) stay in the leaf. Topology (URLs, hosts, ports, account IDs) goes in `config/`.
- Names are estate-wide unique; the secrets role fails if merged leaves set one field differently.

## Four-word code names

Consumers declare each credential as `{service, instance, access, kind}`. One shared resolver derives zone, leaf path and field name from the arrangement; committed files hold no zone mount path or field name.

## Zone mounts

Each zone has its own mount:

- `int`: services reachable only inside the network
- `ext-ai`: external model-provider usage keys
- `ext-saas`: other internet-reachable vendor keys
- `ext-critical`: internet-reachable and destructive (DNS, cloud accounts, backups, signing)
- `admin`: zone mirror for anything that mints, deletes or re-permissions
- `config`: non-secret topology and settings
- `state`: lease and lock objects

An operator may add zones in the arrangement document.

**Placement test.** Ask in order; stop at the first yes:

1. Mints, deletes or re-permissions credentials or users? `admin/<zone>/...`.
2. Publicly reachable? Matching `ext-` zone; use `ext-critical` if destructive.
3. Otherwise: `int`.

Unsure which zone? See `operating-core.md`, "Questions".

## Identities and grants

Each identity has one class setting token lifetime, login shape, source network and operator gate:

- `everyday`: interactive agent or tool session for routine work
- `service`: workload reading what it runs on
- `sandbox`: harness whose prompt, tools or output the operator does not fully control
- `automation`: dedicated unattended identity converging infrastructure
- `sudo`: short-lived, narrow elevation, operator-approved at each opening
- `restricted`: reaches an operator-declared zone, operator-gated each session
- `operator session`: operator-gated full-access session below

A grant is one line: identity, zone, service, instance, access. Only the operator session may use `+` in zone/service/instance; others name each exactly and may use `+` only for access.

- Sandbox identities get exact consumed paths only, never a subtree or list capability over neighbours.
- Everyday, service and sandbox identities are denied every `admin` path and operator-declared zone.
- One reader per credential; consumers never share a login.

## Arrangement

One private, version-controlled arrangement document is canonical. The role renders every mount, identity and policy from it; a public schema validates it. Roles name no services, identities or grants. Never hand-write policy; change the document. The role attaches each identity's arrangement policy to its login.

## Grant loop

1. Read the exact path and capability from the denial.
2. Open a PR to add that exact-name grant to the acting identity.
3. A second model reviews; the store owner merges only that additive exact-name grant.
4. After release, apply the merged render from `main` (next section): zero removals, then read back.
5. Retry; record first-seen and cleared times.

CI labels grants escalation-class for system paths, credential minting, identity, auth-method configuration or the requester's own policy; operator-delegate approval is also required. One session writes the secret store. No agent uses root or break-glass credentials.

## Policy writes

Policy writes replace the whole stored policy without compare-and-set; older reads silently erase later writes.

- **Write the declared render, never live text plus stanzas.** Render the arrangement at `main` after release. Before writing, run `git fetch`; stop if fetch fails, `HEAD` differs from `origin/main`, or `git status --porcelain` is nonempty. Operator-delegate approval permits emergencies; still use the lease below and record the reason in the tracker.
- **Stop if the render removes any path**, even for an add-only run. Review each removed path before writing.
- **Hold the flow lock around read, diff and write:** `flow-lock run --flow openbao-policy-<name> --ttl 10m -- <command>`. One lease serializes sessions sharing an identity.
- **Re-read the live policy just before writing**; abort if its hash differs from the text diffed. This backstop narrows the gap; the lease closes it.

## The operator session

One identity has full access in the operator-opened session (hardware-key touch or single-sign-on approval). It lasts 12 hours and reads/writes every mount and engine. It cannot create a token outliving it, change its unlock factor or disable audit. Reads within its grants are pre-authorized.

Never propose stored key, pasted token or identity switch to bypass refusal; name the missing gate.

## Secrets engines

- Prefer a secrets engine where one exists; minted credentials are short-lived.
- An engine keeps its mount. Its management credential lives in engine configuration, not a key-value leaf.
- An unconfigured engine is an obstacle (`operating-core.md`, "Never stuck"); never store a static copy.
- A migration is done only when a live consumer is proven on the new path and the original is deleted.

## Secret zero

The run wrapper supplies only secret zero. A bootstrap gives a process exactly two things: the store address and its identity's login pair. Every other value resolves from the store at run time. A second wrapper value is a second store.

Hosted cloud threads have forge write only through the provider's app and no secret-store access (`claude-projects.md`).

## Object storage

- Each large or distinct data store gets its own bucket, never a shared key prefix; backups never share.
- Exactly two scoped keys per bucket, named after it: read-only and read-write; consumers use the narrowest that works.
- Account-wide admin keys are break-glass only; no service uses them or can read where they are stored.

## Forge credentials

- Mint at call time in the shell that uses it, never at environment load.
- Mint the narrowest scope: read for read-only calls; repo-scoped write only for writes.
- Interactive wrappers are shell functions or aliases, absent from the agent shell; use the underlying command named in operator-local notes.
- Tag the mint with an agent-naming identity so leases and audit entries distinguish its harness and session.
- A minted installation credential has no user identity. Refuse "who am I" calls; use resource-scoped calls.

Keep helper names, variables and endpoints in operator-local files only.

## Handling a credential

- Never print a value. Capture it in a variable; no echo, verbose HTTP client or environment dump.
- Never put a credential in command arguments, files or another agent's brief; pass it in memory or a file descriptor.
- Record the accessor at mint time, in memory with the token.
- Set the same-shell EXIT trap before use; it must revoke on every exit. Expiry is not revocation.
- Never hand-type a credential into a shared store; generate it idempotently at source, at first use in the least-shared place.

## Access

Try in order:

1. Certificate authority: sign an ephemeral keypair, use, discard.
2. Legacy shared key only while retirement is unfinished.
3. Break-glass admin only after both fail; say so in the write-up.

- Never weaken host verification: don't disable strict checking, accept on first use or discard known-hosts. Remove stale entry, re-verify and record why.
- An SSH certificate principal is not the login user. Test as configured login user before concluding the authority is missing.

## Failure signatures

- HTTP 429 from a secret-store standby means healthy.
- A helper exiting successfully without exports is a bug; credential helpers fail loudly.
- Source-address or network-class refusal is not a broken credential. Check caller's network class before rotating or recreating.
- Empty list from a read identity is a permission result, not evidence nothing exists.
