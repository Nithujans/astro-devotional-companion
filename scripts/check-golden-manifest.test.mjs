import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import { checkManifest } from './check-golden-manifest.mjs';

const read = name => readFileSync(new URL(name, import.meta.url), 'utf8');
const records = JSON.parse(read('../data/golden-tests/manifest.json'));
const fixture = read('../apps/backend/tests/golden/cases.json');

test('public fixture and CRLF checkout agree', () => {
  checkManifest(records, fixture);
  checkManifest(records, fixture.replace(/\r?\n/g, '\r\n'));
});

for (const [name, mutate] of [
  ['missing case', rows => rows.pop()],
  ['duplicate ID', rows => rows.push(rows[0])],
  ['unapproved reference', rows => { rows[0].fixture = '../unapproved.json'; }],
  ['changed checksum', rows => { rows[0].sha256 = '0'.repeat(64); }],
  ['missing field status', rows => { delete rows[1].field_status.permitted_use; }],
  ['invented comparison', rows => { rows[1].field_status.astronomical_comparison = 'VERIFIED'; }],
  ['unsupported promotion', rows => { rows[0].status = 'verified'; }],
]) {
  test(name, () => {
    const rows = structuredClone(records);
    mutate(rows);
    assert.throws(() => checkManifest(rows, fixture));
  });
}

test('matching checksum cannot hide malformed expected values', () => {
  const rows = structuredClone(records);
  const data = JSON.parse(fixture);
  data.subsequent_ends[0] = '2028-02-31';
  const altered = JSON.stringify(data);
  rows[0].sha256 = createHash('sha256').update(altered).digest('hex');
  assert.throws(() => checkManifest(rows, altered), /date sequence/);
});
