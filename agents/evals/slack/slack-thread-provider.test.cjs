'use strict';

const assert = require('node:assert/strict');
const { writeFileSync, mkdtempSync } = require('node:fs');
const { tmpdir } = require('node:os');
const { join } = require('node:path');
const { afterEach, test } = require('node:test');

const SlackThreadProvider = require('./slack-thread-provider.cjs');

const realFetch = globalThis.fetch;
afterEach(() => {
  globalThis.fetch = realFetch;
});

// Answers each Slack method from its list, one entry per call, and repeats the last entry.
function stubSlack(answers) {
  const calls = [];
  globalThis.fetch = async (url, { body }) => {
    const method = url.split('/').pop();
    calls.push([method, body instanceof URLSearchParams ? Object.fromEntries(body) : body]);
    const list = answers[method];
    const json = list.length > 1 ? list.shift() : list[0];
    return { ok: true, status: 200, json: async () => ({ ok: true, ...json }) };
  };
  return calls;
}

const provider = (config = {}) =>
  new SlackThreadProvider({ config: { token: 'example', channel: 'C1', pollMs: 1, timeoutMs: 200, ...config } });
const thread = (mark, ...texts) => ({
  messages: [{ ts: '1.0', reactions: [{ name: mark }] }, ...texts.map((text) => ({ text }))],
});

test('waits for the finished mark and returns every reply in the thread', async () => {
  stubSlack({
    'chat.postMessage': [{ ts: '1.0' }],
    'conversations.replies': [thread('eyes', 'working'), thread('white_check_mark', 'working', 'done')],
  });
  assert.deepEqual(await provider().callApi('hello'), { output: 'working\ndone' });
});

test('a failed mark, a refused call and silence are errors', async () => {
  stubSlack({ 'chat.postMessage': [{ ts: '1.0' }], 'conversations.replies': [thread('x', 'model unavailable')] });
  assert.match((await provider().callApi('hello')).error, /failed: model unavailable/);

  stubSlack({ 'chat.postMessage': [{ ok: false, error: 'not_in_channel' }] });
  assert.match((await provider().callApi('hello')).error, /chat\.postMessage: not_in_channel/);

  stubSlack({ 'chat.postMessage': [{ ts: '1.0' }], 'conversations.replies': [thread('eyes')] });
  assert.match((await provider({ timeoutMs: 20 }).callApi('hello')).error, /no finished answer/);
});

test('sends a photo with the question and follows the message that carries it', async () => {
  const image = join(mkdtempSync(join(tmpdir(), 'label-')), 'label.png');
  writeFileSync(image, 'png');
  const calls = stubSlack({
    'files.getUploadURLExternal': [{ upload_url: 'https://files.example/upload', file_id: 'F1' }],
    upload: [{}],
    'files.completeUploadExternal': [{}],
    'conversations.history': [{ messages: [] }, { messages: [{ ts: '2.0', files: [{ id: 'F1' }] }] }],
    'conversations.replies': [thread('white_check_mark', '12345')],
  });
  assert.deepEqual(await provider().callApi('read it', { vars: { image } }), { output: '12345' });
  assert.equal(calls.find(([method]) => method === 'files.completeUploadExternal')[1].initial_comment, 'read it');
  assert.equal(calls.at(-1)[1].ts, '2.0');
});
