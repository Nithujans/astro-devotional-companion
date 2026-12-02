import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync, realpathSync } from 'node:fs';
import { fileURLToPath, pathToFileURL } from 'node:url';

const manifestUrl = new URL('../data/golden-tests/manifest.json', import.meta.url);
const fixtureRef = '../../apps/backend/tests/golden/cases.json';
const fixtureUrl = new URL(fixtureRef, manifestUrl);
const requiredFields = [
  'output_preview_identity', 'prior_transcription_review', 'separate_input_record',
  'birth_date', 'local_time', 'utc_instant', 'historical_timezone_offset_basis',
  'birth_location', 'coordinates', 'ayanamsha', 'node_type', 'source_software',
  'source_version', 'calculation_settings', 'source_provenance', 'permitted_use',
  'reviewer_evidence', 'approved_provider_route', 'astronomical_comparison',
];

function requireValue(condition, message) {
  if (!condition) throw new Error(message);
}

function hasText(value) {
  return typeof value === 'string' && value.trim().length > 0;
}

function validDate(value) {
  if (typeof value !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
  const date = new Date(value + 'T00:00:00Z');
  return Number.isFinite(date.getTime()) && date.toISOString().startsWith(value);
}

function checkDasha(record, fixtureText) {
  requireValue(record.fixture === fixtureRef, 'Unexpected public fixture reference');
  requireValue(record.status === 'partial' && hasText(record.tolerance), 'Invalid partial case metadata');
  const digest = createHash('sha256').update(fixtureText.replaceAll('\r\n', '\n')).digest('hex');
  requireValue(record.sha256 === digest, 'Public fixture checksum mismatch');
  const f = JSON.parse(fixtureText);
  requireValue(f.case_id === record.case_id && f.status === record.status, 'Fixture identity or status mismatch');
  requireValue(hasText(f.source) && f.source.replace('Appendix ', '') === record.source && hasText(f.blocked), 'Missing or inconsistent fixture provenance');
  requireValue(Number.isInteger(f.birth_moon_mas) && f.birth_moon_mas >= 0 && f.birth_moon_mas < 1296000000, 'Invalid integer longitude');
  requireValue(Array.isArray(f.segments) && f.segments.length === 3 &&
    f.segments.every((s, i) => Number.isInteger(s) && s >= 1 && s <= [12, 27, 4][i]), 'Invalid segment tuple');
  requireValue(hasText(f.lord) && Number.isInteger(f.remaining_arcseconds) &&
    Number.isInteger(f.nakshatra_arcseconds) && f.remaining_arcseconds > 0 &&
    f.remaining_arcseconds <= f.nakshatra_arcseconds, 'Invalid balance fields');
  requireValue(validDate(f.first_end) && Array.isArray(f.subsequent_ends) && f.subsequent_ends.length === 8 &&
    f.subsequent_ends.every((d, i, dates) => validDate(d) && d > (i ? dates[i - 1] : f.first_end)), 'Invalid date sequence');
}

function checkBlocked(record) {
  requireValue(record.status === 'blocked' && hasText(record.reason) && hasText(record.evidence_scope), 'Missing blocked case evidence scope');
  requireValue(!Object.hasOwn(record, 'fixture') && !Object.hasOwn(record, 'sha256'), 'Unexpected blocked case fixture');
  const fields = record.field_status;
  requireValue(fields && typeof fields === 'object' && !Array.isArray(fields), 'Missing field statuses');
  const allowed = ['VERIFIED', 'UNCONFIRMED', 'BLOCKED', 'CONFLICTING'];
  requireValue(requiredFields.every(key => Object.hasOwn(fields, key)) &&
    Object.values(fields).every(value => allowed.includes(value)), 'Incomplete or invalid field statuses');
  requireValue(fields.astronomical_comparison === 'BLOCKED', 'Comparison inconsistent with blocked case');
}

export function checkManifest(records, fixtureText) {
  requireValue(Array.isArray(records), 'Manifest must be an array');
  const seen = new Set();
  for (const record of records) {
    requireValue(record && hasText(record.source) && record.reviewer === null, 'Invalid current intake metadata');
    requireValue(!seen.has(record.case_id), 'Duplicate case ID');
    seen.add(record.case_id);
    if (record.case_id === 'TC-DASHA-01') checkDasha(record, fixtureText);
    else if (record.case_id === 'TC-REF-01') checkBlocked(record);
    else throw new Error('Unsupported case schema');
  }
  requireValue(seen.size === 2, 'Required case missing');
}

if (process.argv[1] && pathToFileURL(process.argv[1]).href === import.meta.url) {
  try {
    // Only load these two public files. Never follow a path supplied by the manifest.
    for (const url of [manifestUrl, fixtureUrl]) {
      assert.equal(realpathSync(fileURLToPath(url)), fileURLToPath(url));
    }
    checkManifest(JSON.parse(readFileSync(manifestUrl, 'utf8')), readFileSync(fixtureUrl, 'utf8'));
    console.log('Integrity passed: two manifest cases, one public fixture checksum, zero independently validated profiles.');
  } catch (error) {
    // JSON parser and filesystem errors can include raw input or paths.
    console.error(error.constructor === Error && !error.code ? error.message : 'Public fixture read or schema error');
    process.exitCode = 1;
  }
}
