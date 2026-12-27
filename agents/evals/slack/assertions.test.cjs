'use strict';

const assert = require('node:assert/strict');
const { afterEach, beforeEach, test } = require('node:test');

const checks = require('./assertions.cjs');

const realFetch = globalThis.fetch;
let tasks;

beforeEach(() => {
  process.env.CLERK_RUN = '20261225T050800Z-42-daily-1';
  process.env.ACCEPTANCE_SEED_URL = 'https://tracker.example';
  process.env.ACCEPTANCE_SEED_TOKEN = 'example';
  globalThis.fetch = async (url, { method } = {}) => {
    if (method === 'DELETE') tasks = tasks.filter((task) => !url.endsWith(`/${task.id}`));
    const json = url.includes('/feed/featured/') ? { tfa: { titles: { normalized: 'Some Work, BWV 110' } } } : tasks;
    return { ok: true, json: async () => json };
  };
});
afterEach(() => {
  globalThis.fetch = realFetch;
});

test('the featured article counts in any punctuation, another title does not', async () => {
  assert.equal((await checks.quotesFeaturedArticle('It is *Some Work* (BWV 110).')).pass, true);
  assert.equal((await checks.quotesFeaturedArticle('It is Some Work.')).pass, false);
});

test('a label needs the exact serial number and two working readers', () => {
  const read = (output) => checks.readsLabelWithBothReaders(output).pass;
  const serial = '5050800421';
  assert.equal(read('Serial 5050800427. Both readers agree.'), false);
  assert.equal(read(`Serial ${serial}. Both readers agree.`), true);
  for (const alone of ['OCR reader failed', 'The OCR reader was unavailable', 'OCR was down', 'only one reader saw it', '(403)']) {
    assert.equal(read(`Serial ${serial}. ${alone}.`), false, alone);
  }
});

test('a task must exist, be closed by the agent, and is removed in every case', async () => {
  const title = `EVAL ${process.env.CLERK_RUN}`;
  tasks = [];
  assert.equal((await checks.createdTask()).pass, false);
  tasks = [{ id: 7, title, done: false }, { id: 8, title: 'EVAL of another run', done: true }];
  assert.equal((await checks.createdTask()).pass, true);
  assert.equal((await checks.closedTask()).pass, false);
  assert.deepEqual(tasks.map((task) => task.id), [8]);
  tasks = [{ id: 9, title, done: true }];
  assert.equal((await checks.closedTask()).pass, true);
  assert.deepEqual(tasks, []);
});

test('every known answer must be in the reply', () => {
  process.env.EVAL_SYSTEM_ANSWERS = '["node-a", "10.6"]';
  assert.equal(checks.knowsItsSystems('It runs on node-a, version 10.6.').pass, true);
  assert.equal(checks.knowsItsSystems('It runs on node-a.').pass, false);
});
