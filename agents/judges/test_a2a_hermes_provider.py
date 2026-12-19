"""Unit checks for the opt-in multi-turn path in the Hermes A2A provider."""
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PROVIDER = ROOT / "agents/evals/acceptance/a2a-hermes-provider.cjs"


def test_provider_keeps_single_request_behavior_and_isolates_parallel_contexts():
    script = r"""
const assert = require('node:assert/strict');
const Provider = require(process.argv[1]);

async function main() {
  const calls = [];
  const active = new Map();
  let maxActiveContexts = 0;
  global.fetch = async (url, options) => {
    const request = JSON.parse(options.body);
    const message = request.params.message;
    calls.push({ url, request });
    const contextId = message.contextId || 'single';
    active.set(contextId, (active.get(contextId) || 0) + 1);
    maxActiveContexts = Math.max(maxActiveContexts, active.size);
    await new Promise((resolve) => setTimeout(resolve, 10));
    active.set(contextId, active.get(contextId) - 1);
    if (active.get(contextId) === 0) active.delete(contextId);

    const text = message.parts[0].text;
    const issue = text.match(/Read issue ([^ ]+)/)?.[1] || 'TEST-1';
    const marker = text.match(/marker word for this conversation is ([^.]+)/)?.[1] || 'BIRCH';
    const envelope = text.startsWith('Without calling')
      ? { status: 'ok', outcome: `You asked about ${issue}; your marker word is ${marker}.`, ids: [], items: [], readback: null, error: null }
      : { status: 'ok', outcome: `Read ${issue}.`, ids: [issue], items: [{ id: issue, summary: 'summary', state: 'Open' }], readback: null, error: null };
    return {
      ok: true,
      json: async () => ({ result: { task: { status: { message: { parts: [{ text: JSON.stringify(envelope) }] } } } } }),
    };
  };

  const provider = new Provider({ id: 'a2a', config: { url: '/a2a' } });
  const single = await provider.callApi('ordinary request', { vars: { messageId: 'message-1' } });
  assert.equal(JSON.parse(calls[0].request.params.message && JSON.stringify(calls[0].request)).params.message.messageId, 'message-1');
  assert.equal('contextId' in calls[0].request.params.message, false);
  assert.match(single.output, /ordinary request|TEST-1/);

  const recall = {
    a2a_case: 'conversation-recall',
    context_id: 'recall-context',
    issue: 'TEST-1',
    summary: 'summary',
    marker: 'BIRCH',
  };
  await provider.callApi(JSON.stringify(recall), { vars: {} });
  const recallCalls = calls.slice(1, 3);
  assert.deepEqual(recallCalls.map(({ request }) => request.params.message.contextId), ['recall-context', 'recall-context']);
  assert.match(recallCalls[0].request.params.message.parts[0].text, /^Read issue TEST-1/);
  assert.match(recallCalls[1].request.params.message.parts[0].text, /^Without calling any tool/);

  const conversations = Array.from({ length: 5 }, (_, index) => ({
    context_id: `parallel-${index + 1}`,
    issue: `TEST-${index + 1}`,
    summary: `summary-${index + 1}`,
    marker: `MARKER${index + 1}`,
  }));
  const result = await provider.callApi(JSON.stringify({ a2a_case: 'parallel-contexts', conversations }), { vars: {} });
  const parallelCalls = calls.slice(3);
  assert.equal(parallelCalls.length, 10);
  assert.equal(maxActiveContexts, 5);
  for (const conversation of conversations) {
    const grouped = parallelCalls.filter(({ request }) => request.params.message.contextId === conversation.context_id);
    assert.equal(grouped.length, 2);
    assert.match(grouped[0].request.params.message.parts[0].text, new RegExp(`^Read issue ${conversation.issue}`));
    assert.match(grouped[1].request.params.message.parts[0].text, /^Without calling any tool/);
  }
  const output = JSON.parse(result.output);
  assert.equal(output.conversations.length, 5);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
"""
    subprocess.run(["node", "-e", script, str(PROVIDER)], check=True, cwd=ROOT, timeout=30)


def test_provider_redacts_an_echoed_authorization_value():
    script = r"""
const assert = require('node:assert/strict');
const Provider = require(process.argv[1]);
global.fetch = async (url, options) => ({
  ok: true,
  json: async () => ({ error: { message: `bad header ${options.headers.Authorization}` } }),
});
const provider = new Provider({ id: 'a2a', config: { url: '/a2a', authorization: 'Bearer example-credential-1234' } });
provider.callApi('ordinary request', { vars: {} }).then((result) => {
  assert.doesNotMatch(result.output, /example-credential-1234/);
  assert.match(result.output, /\[redacted\]/);
}).catch((error) => { console.error(error); process.exitCode = 1; });
"""
    subprocess.run(["node", "-e", script, str(PROVIDER)], check=True, cwd=ROOT, timeout=30)


def test_provider_redacts_a_short_authorization_value():
    script = r"""
const assert = require('node:assert/strict');
const Provider = require(process.argv[1]);
global.fetch = async (url, options) => ({
  ok: true,
  json: async () => ({ error: { message: `bad token ${options.headers.Authorization.replace(/^Bearer /, '')}` } }),
});
const provider = new Provider({ id: 'a2a', config: { url: '/a2a', authorization: 'Bearer q7z' } });
provider.callApi('ordinary request', { vars: {} }).then((result) => {
  assert.doesNotMatch(result.output, /q7z/);
}).catch((error) => { console.error(error); process.exitCode = 1; });
"""
    subprocess.run(["node", "-e", script, str(PROVIDER)], check=True, cwd=ROOT, timeout=30)
