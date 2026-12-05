# Dryvist AI LLM Prompts

Canonical, versioned prompt assets used by Dryvist automation, applications, developer tooling, and continuously running local AI agents.

Prompts are published as Open Knowledge Format Markdown. Consumers reference the major version tag and select only the
catalog directory they need.
The `applications` output composes the LangGraph homelab assistant prompt with the shared monitoring rule and skill at build time.

- `auto-ai-agent/` — continuous local-agent behavior and jobs
- `automation/` — repository and cloud automation prompts
- `applications/` — application-facing system and user prompts
- `developer-tools/` — development workflow and hook prompts

The initial catalog release is `v0.1.0`. Full version tags are immutable; each release also moves the major version tag.

## Installation

The catalog needs no install of its own. A consumer takes the
[current major version](https://github.com/jpe-ai-agents/ai-llm-prompts/tree/v1) as a flake input or a checkout.

## Usage

Build one catalog directory, or run the catalog checks:

```sh
nix build .#automation
nix develop -c make test
nix flake check
```

Repository directives, schemas, release rules, and public-safety requirements are in [AGENTS.md](AGENTS.md). Browse the catalog through [index.md](index.md).
