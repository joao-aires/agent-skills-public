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
