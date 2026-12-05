import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';

const channels = ['plus_open_N', 'minus_open_N', 'upper_torque_Nm', 'lower_torque_Nm', 'total_torque_Nm'];

function readings(row) {
  const m = row.observed;
  return [...m.finger_N, m.upper_drive_torque_Nm, m.lower_drive_torque_Nm, m.drive_torque_Nm];
}

function summarize(rows) {
  return Object.fromEntries(channels.map((name, i) => {
    const maximum = Math.max(...rows.map(row => Math.abs(readings(row)[i])));
    const ties = rows.filter(row => Math.abs(readings(row)[i]) === maximum);
    const first = ties[0];
    return [name, {absolute_load: maximum, signed_first_value: readings(first)[i],
      first_index: first.index, first_angle_deg: first.theta_deg, first_endpoint: first.endpoint, sampled_ties: ties.length}];
  }));
}

function caseKey(item) {
  return [item.thickness_mm, item.waist, item.lower_pole].join('/');
}

function extend(entry, update, record) {
  const rows = record.nodes;
  const before = entry.accepted_controls;
  if (record.case !== update.case || record.physical_owner !== update.physical_owner ||
      record.archive_id !== update.archive_id || rows.length !== update.accepted_controls || before >= rows.length) {
    throw Error('Different archive history or extent ' + update.source);
  }
  for (const [i, row] of rows.entries()) {
    const parent = i === 0 ? 'declared-natural-A-at-zero' : rows[i-1].endpoint;
    const values = readings(row);
    if (row.index !== i || !Number.isFinite(row.theta_deg) || Math.abs(row.theta_deg-5*i) > 1e-8 ||
        row.source_predecessor !== parent || !/^path_objects\/[a-f0-9]{64}\.npz$/.test(row.endpoint) ||
        ![row.x_sha256, row.d_sha256, row.G5_gradient_sha256].every(x => /^[a-f0-9]{64}$/.test(x)) ||
        !(row.observed.projected_inf >= 0 && row.observed.projected_inf <= 2e-5) ||
        values.length !== channels.length || !values.every(Number.isFinite)) throw Error('Invalid measured node ' + i);
  }
  const oldBounds = summarize(rows.slice(0, before));
  for (const channel of channels) {
    const actual = oldBounds[channel];
    const old = entry.absolute_load_bounds[channel];
    const keys = ['absolute_load', 'signed_first_value', 'first_index', 'first_endpoint', 'sampled_ties'];
    if (keys.some(k => actual[k] !== old[k]) || Math.abs(actual.first_angle_deg-old.first_angle_deg) > 1e-8) {
      throw Error('Different original maximum in the common prefix ' + channel);
    }
  }
  entry.accepted_controls = rows.length;
  entry.through_outgoing_deg = rows.at(-1).theta_deg;
  entry.absolute_load_bounds = summarize(rows);
  return {case: caseKey(entry), source: update.source, archive_id: record.archive_id, previous_controls: before,
    additional_controls: rows.length-before, current_controls: rows.length, previous_terminal: rows[before-1].endpoint,
    current_terminal: rows.at(-1).endpoint};
}

function build(plan, documents) {
  const previous = documents[plan.previous_receipt];
  const cases = JSON.parse(JSON.stringify(previous.cases));
  const byKey = new Map(cases.map(item => [caseKey(item), item]));
  const count = () => cases.reduce((n, item) => n+item.accepted_controls, 0);
  if (cases.length !== 16 || byKey.size !== 16 || count() !== previous.accepted_case_control_pairs ||
      count() !== plan.previous_control_pairs || new Set(plan.updates.map(caseKey)).size !== plan.updates.length) {
    throw Error('Invalid previous table or repeated case');
  }
  const extensions = plan.updates.map(update => extend(byKey.get(caseKey(update)), update, documents[update.source]));
  if (count() !== plan.expected_control_pairs) throw Error('Incorrect updated count');
  const largest = Object.fromEntries(channels.map(name => {
    const value = Math.max(...cases.map(c => c.absolute_load_bounds[name].absolute_load));
    return [name, {absolute_load: value, attained_on: cases.filter(c => c.absolute_load_bounds[name].absolute_load === value)
      .map(c => ({case: caseKey(c), ...c.absolute_load_bounds[name]}))}];
  }));
  return {schema: plan.schema, source_commit: plan.source_commit, scope: plan.scope, units: previous.units,
    previous_receipt: plan.previous_receipt, previous_accepted_case_control_pairs: previous.accepted_case_control_pairs,
    accepted_case_control_pairs: count(), extensions, observed_maxima_across_cases: largest, cases};
}

const [root, parameters, output] = process.argv.slice(2);
const plan = JSON.parse(readFileSync(parameters, 'utf8'));
const documents = {};
for (const [path, expected] of Object.entries(plan.inputs)) {
  const raw = readFileSync(resolve(root, path));
  if (raw.length !== expected.bytes || createHash('sha256').update(raw).digest('hex') !== expected.sha256) {
    throw Error('Different measured input ' + path);
  }
  documents[path] = JSON.parse(raw.toString('utf8'));
}
writeFileSync(output, JSON.stringify(build(plan, documents), null, 2) + '\n');
