'use strict';

const assert = require('node:assert/strict');
const { test } = require('node:test');

const HermesA2AProvider = require('./a2a-hermes-provider.cjs');

function createRequest(a2aCase) {
  if (a2aCase === 'conversation-recall') {
    return {
      a2a_case: a2aCase,
      context_id: 'run-conversation-recall',
      issue: 'ISSUE-1',
      summary: 'sample issue one',
      marker: 'BIRCH',
    };
  }

  return {
    a2a_case: a2aCase,
    conversations: Array.from({ length: 5 }, (_, index) => ({
      context_id: `run-parallel-${index + 1}`,
      issue: `ISSUE-${index + 1}`,
      summary: `sample issue ${index + 1}`,
      marker: `MARKER-${index + 1}`,
    })),
  };
}

function promptShapes(request) {
  const serialized = JSON.stringify(request);
  return [
    {
      name: 'rendered JSON prompt string',
      prompt: serialized,
      context: {},
    },
    {
      name: 'Promptfoo prompt object',
      prompt: { raw: serialized, label: '{{request}}', config: {} },
      context: {},
    },
    {
      name: 'context.vars',
      prompt: 'rendered prompt without the request wrapper',
      context: { vars: { request: serialized } },
    },
    {
      name: 'context.test.vars',
      prompt: 'rendered prompt without the request wrapper',
      context: { test: { vars: { request: serialized } } },
    },
  ];
}

async function withFetchStub(run) {
  const originalFetch = globalThis.fetch;
  const calls = [];

  globalThis.fetch = async (_url, options) => {
    calls.push(JSON.parse(options.body));
    const responseNumber = calls.length;
    return {
      ok: true,
      json: async () => ({
        result: {
          task: {
            status: {
              message: { parts: [{ text: `stub response ${responseNumber}` }] },
            },
          },
        },
      }),
    };
  };

  try {
    return await run(calls);
  } finally {
    globalThis.fetch = originalFetch;
  }
}

async function assertMultiTurnDispatch(a2aCase, shape) {
  const expectedConversations = a2aCase === 'conversation-recall'
    ? [shape.request]
    : shape.request.conversations;
  const provider = new HermesA2AProvider({
    id: 'a2a',
    config: { url: 'http://example.invalid/a2a' },
  });

  await withFetchStub(async (calls) => {
    const result = await provider.callApi(shape.prompt, shape.context);
    assert.equal(result.error, undefined);
    assert.equal(calls.length, expectedConversations.length * 2);

    const turnsByContext = new Map();
    for (const [index, call] of calls.entries()) {
      assert.equal(call.method, 'SendMessage');
      const message = call.params.message;
      const turns = turnsByContext.get(message.contextId) ?? [];
      turns.push({ text: message.parts[0].text, response: `stub response ${index + 1}` });
      turnsByContext.set(message.contextId, turns);
    }

    assert.equal(turnsByContext.size, expectedConversations.length);
    for (const conversation of expectedConversations) {
      const turns = turnsByContext.get(conversation.context_id);
      assert.ok(turns, `missing context ${conversation.context_id}`);
      assert.equal(turns.length, 2);
      assert.match(turns[0].text, new RegExp(`Read issue ${conversation.issue} `));
      assert.match(turns[0].text, new RegExp(`marker word for this conversation is ${conversation.marker}`));
      assert.match(turns[1].text, /Without calling any tool/);

      const parsed = JSON.parse(result.output);
      const returned = a2aCase === 'conversation-recall'
        ? parsed.conversation
        : parsed.conversations.find((item) => item.context_id === conversation.context_id);
      assert.equal(returned.turn1, turns[0].response);
      assert.equal(returned.turn2, turns[1].response);
    }
  });
}

test('multi-turn dispatch finds both A2A cases in every promptfoo source', async (t) => {
  for (const a2aCase of ['conversation-recall', 'parallel-contexts']) {
    const request = createRequest(a2aCase);
    for (const shape of promptShapes(request)) {
      await t.test(`${a2aCase} from ${shape.name}`, async () => {
        await assertMultiTurnDispatch(a2aCase, { ...shape, request });
      });
    }
  }
});

test('a plain prompt still sends one turn', async () => {
  const prompt = 'Read issue ISSUE-PLAIN and return its summary.';
  const provider = new HermesA2AProvider({
    id: 'a2a',
    config: { url: 'http://example.invalid/a2a' },
  });

  await withFetchStub(async (calls) => {
    const result = await provider.callApi(prompt, { vars: { messageId: 'plain-message-id' } });
    assert.equal(calls.length, 1);
    assert.equal(calls[0].params.message.parts[0].text, prompt);
    assert.equal(calls[0].params.message.messageId, 'plain-message-id');
    assert.equal(calls[0].params.message.contextId, undefined);
    assert.equal(result.output, 'stub response 1');
  });
});

test('a single-turn case with only an a2a_case var still sends one turn', async () => {
  const prompt = 'Read issue ISSUE-PLAIN and return its summary.';
  const provider = new HermesA2AProvider({
    id: 'a2a',
    config: { url: 'http://example.invalid/a2a' },
  });

  await withFetchStub(async (calls) => {
    const result = await provider.callApi(prompt, {
      vars: { a2a_case: 'conversation-recall', messageId: 'collision-message-id' },
      test: { vars: { a2a_case: 'parallel-contexts' } },
    });
    assert.equal(calls.length, 1);
    assert.equal(calls[0].params.message.parts[0].text, prompt);
    assert.equal(result.output, 'stub response 1');
  });
});

for (const oneContext of [false, true]) {
  test(`parallel-state-changes sends every request before the first answer, one context: ${oneContext}`, async () => {
    const originalFetch = globalThis.fetch;
    const contexts = [];
    let release;
    const allSent = new Promise((resolve) => { release = resolve; });
    globalThis.fetch = async (_url, options) => {
      contexts.push(JSON.parse(options.body).params.message.contextId);
      if (contexts.length === 3) release();
      await allSent;
      return { ok: true, json: async () => ({ result: { task: { status: { message: { parts: [{ text: 'done' }] } } } } }) };
    };
    try {
      const provider = new HermesA2AProvider({ id: 'a2a', config: { url: 'http://example.invalid/a2a' } });
      const request = { a2a_case: 'parallel-state-changes', issues: ['T-1', 'T-2', 'T-3'], state: 'Open', one_context: oneContext };
      const result = JSON.parse((await provider.callApi(JSON.stringify(request), { vars: {} })).output);
      assert.deepEqual(result.issues.map(({ id, reply }) => [id, reply]), [['T-1', 'done'], ['T-2', 'done'], ['T-3', 'done']]);
      assert.equal(new Set(contexts).size, oneContext ? 1 : 3);
    } finally {
      globalThis.fetch = originalFetch;
    }
  });
}
