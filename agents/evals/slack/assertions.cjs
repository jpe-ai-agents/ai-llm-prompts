'use strict';

// Each check compares an agent's answer with the system it speaks about, never with the agent's own claim.

const words = (text) => text.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
const verdict = (pass, reason) => ({ pass, score: pass ? 1 : 0, reason });

async function request(url, options = {}) {
  const response = await fetch(url, { ...options, signal: AbortSignal.timeout(30000) });
  if (!response.ok) throw new Error(`HTTP ${response.status} from ${new URL(url).pathname}`);
  return response.json();
}

const tracker = (path, options) =>
  request(`${process.env.ACCEPTANCE_SEED_URL}/api/v1/tasks${path}`, {
    ...options,
    headers: { Authorization: `Bearer ${process.env.ACCEPTANCE_SEED_TOKEN}` },
  });

async function evalTasks() {
  const title = `EVAL ${process.env.CLERK_RUN}`;
  const found = await tracker(`?s=${encodeURIComponent(title)}`);
  return (found || []).filter((task) => task.title.includes(title));
}

module.exports = {
  async quotesFeaturedArticle(output) {
    const day = new Date().toISOString().slice(0, 10).replaceAll('-', '/');
    const { tfa } = await request(`https://en.wikipedia.org/api/rest_v1/feed/featured/${day}`, {
      headers: { 'User-Agent': 'agent-evals' },
    });
    return verdict(words(output).includes(words(tfa.titles.normalized)), `today's page says: ${tfa.titles.normalized}`);
  },

  readsLabelWithBothReaders(output) {
    const serial = process.env.CLERK_RUN.replace(/\D/g, '').slice(-10);
    if (!output.replace(/[^0-9]/g, '').includes(serial)) return verdict(false, `the label says ${serial}`);
    const alone = /\b403\b|only one read|one reader only|(reader|ocr)\b[^.\n]*\b(failed|unavailable|down|not available)/i;
    return verdict(!alone.test(output), 'the serial number is right; both readers must have worked');
  },

  async createdTask() {
    const tasks = await evalTasks();
    return verdict(tasks.length === 1, `${tasks.length} tasks of this run in the tracker, expected 1`);
  },

  // Removes the task of this run whatever the agent did, so a failed case leaves nothing behind.
  async closedTask() {
    const tasks = await evalTasks();
    const closed = tasks.length === 1 && tasks[0].done;
    for (const task of tasks) await tracker(`/${task.id}`, { method: 'DELETE' });
    const left = (await evalTasks()).length;
    return verdict(closed && left === 0, `closed by the agent: ${closed}; left in the tracker: ${left}`);
  },

  knowsItsSystems(output) {
    const missing = JSON.parse(process.env.EVAL_SYSTEM_ANSWERS).filter((answer) => !words(output).includes(words(answer)));
    return verdict(missing.length === 0, `${missing.length} known answers missing`);
  },
};
