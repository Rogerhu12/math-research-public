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


function appendMeasured(entry, record, precedingEndpoint, source) {
  const before = entry.accepted_controls;
  const previous = Object.values(entry.absolute_load_bounds).filter(v => v.first_index === before - 1);
  if (!previous.length || previous.some(v => v.first_endpoint !== precedingEndpoint) || !record.length) {
    throw Error('The measured continuation starts at a different field for ' + source);
  }
  let parent = precedingEndpoint;
  for (const [extra, row] of record.entries()) {
    const i = before + extra;
    const values = readings(row);
    if (row.index !== i || !Number.isFinite(row.theta_deg) || Math.abs(row.theta_deg - i*5) > 1e-8 ||
        row.source_predecessor !== parent || !/^path_objects\/[0-9a-f]{64}\.npz$/.test(row.endpoint) ||
        ![row.x, row.d, row.material_gradient, row.source_step_sha256, row.operator].every(v => /^[a-f0-9]{64}$/.test(v)) ||
        values.length !== 5 || !values.every(Number.isFinite)) throw Error('Invalid accepted control ' + source + ' ' + i);
    parent = row.endpoint;
    for (const [j, name] of channels.entries()) {
      const old = entry.absolute_load_bounds[name];
      const magnitude = Math.abs(values[j]);
      if (magnitude > old.absolute_load) {
        entry.absolute_load_bounds[name] = {absolute_load: magnitude, signed_first_value: values[j],
          first_index: i, first_angle_deg: row.theta_deg, first_endpoint: row.endpoint, sampled_ties: 1};
      } else if (magnitude === old.absolute_load) {
        old.sampled_ties += 1;
      }
    }
  }
  entry.accepted_controls += record.length;
  entry.through_outgoing_deg = record.at(-1).theta_deg;
  return {case: caseKey(entry), source, previous_controls: before, additional_controls: record.length,
    current_controls: entry.accepted_controls, previous_terminal: precedingEndpoint, current_terminal: parent};
}


function fullPrefix(entry, rows, source) {
  const before = entry.accepted_controls;
  if (before >= rows.length || rows[0].index !== 0) throw Error('Different original prefix at ' + source);
  for (const [i,r] of rows.entries()) if (r.index !== i || (i && r.source_predecessor !== rows[i-1].endpoint)) {
    throw Error('Different original measured sequence at ' + source + ' ' + i);
  }
  const oldBounds = summarize(rows.slice(0,before));
  for (const name of channels) {
    const old = entry.absolute_load_bounds[name], now = oldBounds[name];
    for (const k of ['absolute_load','signed_first_value','first_index','first_endpoint','sampled_ties']) {
      if (now[k] !== old[k]) throw Error('Different common-prefix bound ' + name + ' at ' + source);
    }
    if (Math.abs(now.first_angle_deg - old.first_angle_deg) > 1e-8) throw Error('Different prior peak location');
  }
  return appendMeasured(entry, rows.slice(before), rows[before-1].endpoint, source);
}

function build(plan, docs) {
  const old = docs[plan.previous_receipt], cases = JSON.parse(JSON.stringify(old.cases));
  const table = new Map(cases.map(v => [caseKey(v),v]));
  const count = () => cases.reduce((n,v) => n+v.accepted_controls,0);
  if (old.accepted_case_control_pairs !== 148 || count() !== 148 || table.size !== 16) throw Error('Wrong starting table');
  const six = table.get('0.6/fixed/free_yaw');
  const extensions = [fullPrefix(six, docs[plan.H060_fixed_free].accepted, plan.H060_fixed_free)];
  if (count() !== 151) throw Error('Wrong 151-point base');
  const current = docs[plan.extensions_receipt];
  if (current.previous_measured_case_controls !== 151 || current.measured_case_controls !== 159 ||
      current.additional_case_controls !== 8 || current.new_equilibria !== 0 ||
      current.new_source_integrations !== 0 || current.cases.length !== 2) throw Error('Different source receipt');
  const seen = new Set();
  for (const record of current.cases) {
    const key = caseKey(record);
    const entry = table.get(key);
    const required = plan.counts[key];
    if (seen.has(key) || !entry || !required || entry.accepted_controls !== required[0] ||
        record.previous_count !== required[0] || record.accepted_count !== required[1] ||
        record.accepted.length !== required[1]-required[0]) throw Error('Different registered original history');
    seen.add(key);
    const ext = appendMeasured(entry, record.accepted, record.previous_endpoint, plan.extensions_receipt);
    extensions.push({...ext, archive_id: record.archive_id, archive_sha256: record.archive_sha256,
      history_pointer: record.history_pointer});
  }
  if (count() !== 159 || extensions.length !== 3) throw Error('Different accepted coverage');
  const largest = Object.fromEntries(channels.map(name => {
    const value = Math.max(...cases.map(c => c.absolute_load_bounds[name].absolute_load));
    return [name, {absolute_load: value, attained_on: cases.filter(c => c.absolute_load_bounds[name].absolute_load === value)
      .map(c => ({case: caseKey(c), ...c.absolute_load_bounds[name]}))}];
  }));
  return {schema: plan.schema, source_commits: plan.source_commits, previous_receipt: plan.previous_receipt,
    units: old.units, previous_accepted_case_control_pairs: 148, earlier_H060_fixed_free_update: 151,
    additional_Q0_controls: 8, accepted_case_control_pairs: count(), observed_maxima_across_cases: largest, cases, extensions,
    complete_first_return_paths: 0,
    scope: 'Maximum absolute signed opening load or drive moment recorded along each own natural-A trajectory, with the first measured maximizing node. A sampled magnitude bounds the entire-cycle maximum from below. Published independent held points and release branches do not enter this chronological load table.'};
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
