'use strict';

// Writes to an agent in its Slack channel as a member and returns the agent's replies in the thread.
// Hermes marks a message with white_check_mark when its answer is complete and with x when it failed.
const { readFile } = require('node:fs/promises');
const { setTimeout: sleep } = require('node:timers/promises');

module.exports = class SlackThreadProvider {
  constructor(options = {}) {
    this.config = { pollMs: 5000, timeoutMs: 240000, ...options.config };
  }

  id() {
    return 'slack-thread';
  }

  async slack(method, params) {
    const response = await fetch(`https://slack.com/api/${method}`, {
      method: 'POST',
      headers: { Authorization: `Bearer ${this.config.token}` },
      body: new URLSearchParams(params),
      signal: AbortSignal.timeout(30000),
    });
    const json = await response.json();
    if (!json.ok) throw new Error(`Slack ${method}: ${json.error}`);
    return json;
  }

  async poll(deadline, read) {
    while (Date.now() < deadline) {
      await sleep(this.config.pollMs);
      const result = await read();
      if (result) return result;
    }
    throw new Error(`no finished answer within ${this.config.timeoutMs / 1000} s`);
  }

  async post(text, image, deadline) {
    const { channel } = this.config;
    if (!image) return (await this.slack('chat.postMessage', { channel, text })).ts;

    const data = await readFile(image);
    const { upload_url: url, file_id: id } = await this.slack('files.getUploadURLExternal', {
      filename: 'label.png',
      length: data.length,
    });
    const sent = await fetch(url, { method: 'POST', body: data, signal: AbortSignal.timeout(30000) });
    if (!sent.ok) throw new Error(`Slack upload: HTTP ${sent.status}`);
    await this.slack('files.completeUploadExternal', {
      files: JSON.stringify([{ id }]),
      channel_id: channel,
      initial_comment: text,
    });
    // Slack shares the file after the call returns and does not name the message.
    const message = await this.poll(deadline, async () => {
      const { messages } = await this.slack('conversations.history', { channel, limit: 20 });
      return messages.find((item) => item.files?.some((file) => file.id === id));
    });
    return message.ts;
  }

  async callApi(prompt, context) {
    const { channel } = this.config;
    const deadline = Date.now() + this.config.timeoutMs;
    try {
      const ts = await this.post(prompt, context?.vars?.image, deadline);
      const output = await this.poll(deadline, async () => {
        const { messages } = await this.slack('conversations.replies', { channel, ts, limit: 200 });
        const [question, ...replies] = messages;
        const marks = (question.reactions || []).map((reaction) => reaction.name);
        const text = replies.map((reply) => reply.text).join('\n');
        if (marks.includes('x')) throw new Error(`the agent marked the message as failed: ${text}`);
        return marks.includes('white_check_mark') && text;
      });
      return { output };
    } catch (error) {
      return { error: error.message };
    }
  }
};
