---
name: openbao-plugins
description: "Rules for any work in an OpenBao plugin repository: SDK, folders, paths, handling of sensitive values, state, and the proof before a release."
type: LLM Prompt
title: "OpenBao plugins"
resource: "prompt://dryvist/auto-ai-agent/instructions/agentsmd/rules/on-demand/openbao-plugins"
tags:
  - shared-instructions
  - agent-instructions
timestamp: "2026-12-29T21:24:20Z"
status: active
consumers:
  - dryvist/nix-ai
  - dryvist/nix-claude-code
render: { engine: literal, variables: [], frontmatter: strip }
source_history: []
---

# OpenBao plugins

These rules hold for every plugin repository, on every branch.

- **SDK.** Use only `github.com/openbao/openbao/sdk/v2` and `github.com/openbao/openbao/api/v2`. Use what the SDK has (`logical.WithTransaction`,
  `Storage.ListPage`, `framework.DisplayAttributes`) before you write a helper.
- **Name.** `openbao-plugin-<type>-<name>`. The program calls `plugin.ServeMultiplex`, and the build sets its version.
- **Folders.** The engine lies in `<type>/<name>/`, its program in `<type>/<name>/cmd/main.go`, documents in `docs/`. The root holds only the usual
  files such as `README.md`, `LICENSE`, `CHANGELOG.md`, `AGENTS.md` and `go.mod`, never Go code.
- **Licence.** Every Go file starts with an `SPDX-License-Identifier` line. A fork keeps its licence and notices.
- **Paths.** Every path has a synopsis, a description, a description for each field, an operation name, declared responses, an existence check where it
  can create, and paged lists. It refuses unknown fields. `TestPathsComplete` checks this.
- **Sensitive values.** Mark the field sensitive. Never log the value and never return it when the configuration is read. Name the real storage path in
  `SealWrapStorage`. Every call to the provider verifies TLS and has a time limit and a size limit for the answer.
- **State.** A standby node forwards every request that writes or calls the provider. A change that reads, merges and writes runs in a transaction or
  under a lock. `max_ttl` is respected. Ending a lease twice is no error.
- **Provider.** Give each issued value its own end at the provider where the provider offers one. Use a write-ahead log entry when issuing takes more than
  one call. The readme names the smallest permissions the management login needs.
- **Before a release.** Race tests, the test with three OpenBao nodes, one acceptance run against the real service, a second reader, and a signed
  release with checksums and an SBOM.
