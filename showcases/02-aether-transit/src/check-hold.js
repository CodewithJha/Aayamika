import assert from 'node:assert/strict';
import { chapterAim } from './hold.js';

const spans = [
  { start: 0, end: 100 },
  { start: 100, end: 200 },
  { start: 200, end: 300 },
];

assert.equal(chapterAim(spans, 0), 0);
assert.equal(chapterAim(spans, 50), 0);
assert.equal(chapterAim(spans, 72), 0);
assert.ok(Math.abs(chapterAim(spans, 86) - 0.5) < 1e-9);
assert.equal(chapterAim(spans, 100), 1);
assert.equal(chapterAim(spans, 400), 2);
assert.equal(chapterAim([], 10), 0);

console.log('hold ok');
