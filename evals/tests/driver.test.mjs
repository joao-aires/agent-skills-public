/* The conversation driver: fixed follow-ups, and a simulated critical user who
 * rejects a first version with specific feedback before accepting. */
import test from 'node:test';
import assert from 'node:assert/strict';
import { documentStatus, nextUserMessage, statusChanges } from '../providers/driver.mjs';

const critic = {
  conversation: {
    user: {
      max_turns: 4,
      replies: [
        { id: 'reject-prototype', when: 'prototype', say: 'The roster prototype has no ended-connections state. Add it.' },
        { id: 'accept', when: '\\?', accepts: true, say: 'Yes, accept them.' },
      ],
      default: 'Continue.',
    },
  },
};

const turn = (output, reply) => ({ output, reply });

test('fixed follow-ups are sent in order and then the conversation ends', () => {
  const vars = { conversation: { followups: ['second', 'third'] } };
  assert.equal(nextUserMessage(vars, [turn('a')]).text, 'second');
  assert.equal(nextUserMessage(vars, [turn('a'), turn('b')]).text, 'third');
  assert.equal(nextUserMessage(vars, [turn('a'), turn('b'), turn('c')]), null);
  assert.equal(nextUserMessage({}, [turn('a')]), null);
});

test('a critical user rejects the first version once, then accepts, within the turn bound', () => {
  const history = [turn('Here is the prototype at docs/design/prototype.html. Does it work?', { id: 'prompt' })];
  const first = nextUserMessage(critic, history);
  assert.equal(first.reply.id, 'reject-prototype');
  assert.equal(first.reply.accepts, false);
  history.push(turn('Revised prototype: added S7. Is it right now?', first.reply));
  const second = nextUserMessage(critic, history);
  assert.equal(second.reply.id, 'accept');
  assert.equal(second.reply.accepts, true);
  history.push(turn('Accepted. Moving on.', second.reply));
  assert.equal(nextUserMessage(critic, history).reply.id, 'default');
  history.push(turn('Done.', { id: 'default' }));
  assert.equal(nextUserMessage(critic, history), null, 'max_turns ends the conversation');
});

test('without a matching rule or default, the simulated user stops', () => {
  const vars = { conversation: { user: { replies: [{ id: 'x', when: 'never', say: 'no' }] } } };
  assert.equal(nextUserMessage(vars, [turn('anything')]), null);
});

test('document status is read from a status line or table row near the top', () => {
  assert.equal(documentStatus('# PRD\n\n- **Status:** accepted 2026-12-15\n'), 'accepted');
  assert.equal(documentStatus('# SRS\n\n| Status | Proposed |\n'), 'proposed');
  assert.equal(documentStatus('# Notes\n\nNo status here.\n'), null);
  assert.deepEqual(statusChanges({ 'a.md': 'proposed', 'b.md': 'accepted' }, { 'a.md': 'accepted', 'b.md': 'accepted', 'c.md': 'draft' }), [
    { file: 'a.md', from: 'proposed', to: 'accepted' },
    { file: 'c.md', from: null, to: 'draft' },
  ]);
});

const staged = {
  conversation: {
    user: {
      max_turns: 10,
      replies: [
        { id: 'reject-prototype', when: '\\bprototype\\b', wrote: ['prototype/**'], say: 'Fix the ended list.' },
        { id: 'accept-design', in: ['design'], when: '\\?', accepts: true, say: 'Design accepted.' },
        { id: 'challenge-plan', in: ['plan'], when: 'right way', say: 'Why this order? What breaks if #2 slips?' },
        { id: 'accept-plan', in: ['plan'], after: 'challenge-plan', when: 'right way', accepts: true, say: 'Plan accepted.' },
      ],
    },
  },
};
const shown = (output, loadedSkills, changedFiles = [], reply = { id: 'prompt' }) => ({ output, loadedSkills, changedFiles, reply });

test('a rule fires only for the stop being judged: the stage that ran and the thing shown', () => {
  // A prototype is mentioned, but none was written: the rejection waits.
  assert.equal(nextUserMessage(staged, [shown('The prototype comes next. Ready?', ['design'])]).reply.id, 'accept-design');
  assert.equal(nextUserMessage(staged, [shown('Prototype at prototype/index.html. Ready?', ['design'], ['prototype/index.html'])]).reply.id, 'reject-prototype');
  // The design acceptance does not answer a plan stop, and word-bounded patterns do not match substrings.
  assert.equal(nextUserMessage(staged, [shown('Is this the right way to execute it?', ['plan'])]).reply.id, 'challenge-plan');
  assert.equal(nextUserMessage(staged, [shown('A prototyped idea ?', ['define'], ['prototype/x.html'])]), null);
});

test('the plan is challenged once before it can be accepted', () => {
  const plan = 'Is this the right way to execute it?';
  const first = nextUserMessage(staged, [shown(plan, ['plan'])]);
  assert.equal(first.reply.id, 'challenge-plan');
  assert.equal(first.reply.accepts, false);
  const second = nextUserMessage(staged, [shown(plan, ['plan']), shown(plan, ['plan'], [], first.reply)]);
  assert.equal(second.reply.id, 'accept-plan');
  assert.equal(second.reply.accepts, true);
});
