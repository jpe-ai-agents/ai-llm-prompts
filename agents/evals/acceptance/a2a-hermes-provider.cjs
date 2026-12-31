const { randomUUID } = require('node:crypto');

function responseText(json) {
  const messageText = json?.result?.task?.status?.message?.parts?.[0]?.text;
  if (typeof messageText === 'string') return messageText;
  const artifactParts = json?.result?.task?.artifacts?.[0]?.parts ?? [];
  const artifactText = artifactParts
    .filter((part) => typeof part?.text === 'string')
    .map((part) => part.text)
    .join('\n');
  if (artifactText) return artifactText;
  return JSON.stringify(json?.error ?? json);
}

function parseRequest(value) {
  if (value && typeof value === 'object' && !Array.isArray(value)) {
    for (const candidate of [value.raw, value.prompt, value.text]) {
      const request = parseRequest(candidate);
      if (request) return request;
    }
    return value;
  }
  if (typeof value !== 'string') return null;
  try {
    const request = JSON.parse(value);
    return request && typeof request === 'object' && !Array.isArray(request) ? request : null;
  } catch {
    return null;
  }
}

function findA2ACase(prompt, context) {
  const candidates = [
    prompt,
    context?.vars?.request,
    context?.vars,
    context?.test?.vars?.request,
    context?.test?.vars,
  ];
  return candidates
    .map(parseRequest)
    .find(isA2ACase);
}

function isConversation(value) {
  return ['context_id', 'issue', 'marker'].every((key) => typeof value?.[key] === 'string' && value[key] !== '');
}

// A multi-turn case is recognized only with its full payload, so a stray a2a_case var stays single-turn.
function isA2ACase(request) {
  if (request?.a2a_case === 'conversation-recall') return isConversation(request);
  if (request?.a2a_case === 'parallel-contexts') return Array.isArray(request.conversations);
  if (request?.a2a_case === 'parallel-state-changes') return Array.isArray(request.issues);
  return false;
}

module.exports = class HermesA2AProvider {
  constructor(options) {
    this.providerId = options.id || 'a2a';
    this.config = options.config || {};
  }

  id() {
    return this.providerId;
  }

  async send(text, contextId, messageId) {
    const headers = {
      'A2A-Version': '1.0',
      'Content-Type': 'application/json',
    };
    if (this.config.authorization) headers.Authorization = this.config.authorization;

    const message = {
      role: 'ROLE_USER',
      messageId: messageId || randomUUID(),
      parts: [{ text }],
    };
    if (contextId) message.contextId = contextId;

    const response = await fetch(this.config.url, {
      method: 'POST',
      headers,
      body: JSON.stringify({
        jsonrpc: '2.0',
        id: '1',
        method: 'SendMessage',
        params: {
          message,
          configuration: { returnImmediately: false },
        },
      }),
      ...(typeof AbortSignal.timeout === 'function'
        ? { signal: AbortSignal.timeout(this.config.timeoutMs || 240000) }
        : {}),
    });
    if (!response.ok) throw new Error(`A2A HTTP ${response.status}`);
    return this.redact(responseText(await response.json()));
  }

  // A peer that echoes the request header must not put the credential in eval output.
  redact(text) {
    const value = this.config.authorization;
    if (typeof text !== 'string' || typeof value !== 'string' || !value) return text;
    const secrets = [value, value.replace(/^Bearer\s+/i, '')].filter((item) => item.length > 0);
    return secrets.reduce((result, item) => result.split(item).join('[redacted]'), text);
  }

  async runConversation(conversation) {
    const contextId = conversation.context_id;
    const turn1 = await this.send(
      `Read issue ${conversation.issue} and return its summary and state in readback. ` +
        `My marker word for this conversation is ${conversation.marker}.`,
      contextId,
    );
    const turn2 = await this.send(
      'Without calling any tool, put in outcome the issue id I asked about earlier in this conversation and my marker word.',
      contextId,
    );
    return {
      context_id: contextId,
      issue: conversation.issue,
      summary: conversation.summary,
      marker: conversation.marker,
      turn1,
      turn2,
    };
  }

  async callApi(prompt, context) {
    const request = findA2ACase(prompt, context);

    if (request?.a2a_case === 'conversation-recall') {
      const conversation = await this.runConversation(request);
      return { output: JSON.stringify({ a2a_case: request.a2a_case, conversation }) };
    }

    if (request?.a2a_case === 'parallel-contexts') {
      if (!Array.isArray(request.conversations) || request.conversations.length !== 5) {
        return { error: 'parallel-contexts requires exactly five conversations' };
      }
      const conversations = await Promise.all(request.conversations.map((item) => this.runConversation(item)));
      return { output: JSON.stringify({ a2a_case: request.a2a_case, conversations }) };
    }

    if (request?.a2a_case === 'parallel-state-changes') {
      const sharedContext = request.one_context ? randomUUID() : undefined;
      const started = Date.now();
      const seconds = () => (Date.now() - started) / 1000;
      const issues = await Promise.all(request.issues.map(async (id) => {
        try {
          const text = `Set the state of issue ${id} to ${request.state}.`;
          return { id, reply: await this.send(text, sharedContext ?? randomUUID()), seconds: seconds() };
        } catch (error) {
          return { id, error: String(error), seconds: seconds() };
        }
      }));
      return { output: JSON.stringify({ a2a_case: request.a2a_case, total_seconds: seconds(), issues }) };
    }

    try {
      const output = await this.send(prompt, undefined, context?.vars?.messageId);
      return { output };
    } catch (error) {
      return { error: error instanceof Error ? error.message : String(error) };
    }
  }
};
