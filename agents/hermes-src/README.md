# Hermes profile souls

`soul.tmpl` renders one `<name>.prompt.md` file for each agent definition that has a Hermes prompt at
`agents/prompts/hermes/<name>.md`. A soul is the shared tracker fragment `agents/prompts/shared/trackers.md`, then
the shared reply envelope fragment `agents/prompts/shared/clerk-envelope.md`, then the fragments its profile or agent definition lists in
`soul_fragments` (each Vikunja agent adds `agents/prompts/shared/vikunja-conventions.md`), then that Hermes prompt. Every part
is static text, so the whole soul can stay in a model's prompt cache. These agents reply only with the envelope, so the
Slack output fragment `agents/prompts/shared/slack-output.md` is not part of any soul. A deployment applies the one
rendered copy described below to every Slack turn, so no profile or agent definition lists it in `soul_fragments`.

The shared base text `agents/prompts/shared/base.md` is not part of any soul. `render-hermes` also writes it to
`agents/hermes/base.md` as its own manifest entry so a deployment can prepend one short base text to every agent
soul and share a single prompt cache across all of them. It writes the Slack output fragment the same way, to
`agents/hermes/slack-output.md` as the `slack-output` entry. A deployment appends that one copy to the system prompt
of every Slack turn, chat and scheduled alike, after the soul and tools.

## Installation

Run the targets inside the repository dev shell, which provides gomplate, yq and jq: `nix develop`.

## Usage

- `make render-hermes` writes `agents/hermes/<name>.prompt.md` and `agents/hermes/manifest.json`.
- The rendered files are named `<name>.prompt.md`; a deployment finds each one by its manifest entry and installs it
  in its own prompt slot (Hermes calls that slot SOUL.md).
- `make check-hermes` renders again and fails on any drift, missing file or extra file. `make test` runs it.

The manifest is sorted by name. Entries without Hermes-specific tool metadata contain `{name, path, sha256}`. An
agent with a `hermes` definition block adds `tools`, `write_tools`, and `caps` after `sha256`, so a deployment can
load the complete tool grant and per-run limits from the same pinned entry. The manifest also lists
`agents/schemas/clerk-envelope.schema.json`, the JSON Schema that callers use to validate a clerk's reply.

## Consuming the souls

A deployment pins one commit of this repository and the manifest's sha256. It downloads the manifest, checks its
hash, then downloads each listed file and checks that file's hash before it uses it.
