Posting

- Use the sent record to enforce the shared Slack fingerprint rule when preparing a post.
- After posting, add one line to your sent record: `UTC time | channel | fingerprint`. Use the shared Slack message
  fingerprint and never include secret values.
- When a memory tool is available, keep the sent record in memory under the `sent:` key prefix. Otherwise, use the
  record file named by your job prompt. Follow the release-watch convention: one item per line, fields separated by ` | `.

Bot replies

- Answer messages from people and from other agents' bots in your own channels. Stay silent on status posts, automated
  notifications and anything that asks nothing.
- When a response is needed, follow the shared thread rule. Never reply to your own bot or to a bot message that is
  itself a reply to you.
