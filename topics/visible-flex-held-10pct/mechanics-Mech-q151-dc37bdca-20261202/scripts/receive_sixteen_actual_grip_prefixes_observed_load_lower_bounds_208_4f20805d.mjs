import { readFileSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { resolve } from 'node:path';

function seriesFor(entry, documents) {
  const source = documents[entry.source];
  if (entry.source_steps) {
    const accepted = source.held_from_natural_A.accepted_indices;
    const rows = entry.source_steps.map(path => documents[path]);
    if (rows.length !== accepted.length ||
        rows.some((row, index) => row.index !== accepted[index] || !row.stationary_on_fine_rule)) {
      throw Error('Incomplete measured first-cycle source steps');
    }
    return rows;
  }
  if (source.cases) {
    const pair = entry.waist === 'fixed' ? source.cases.FS : source.cases.CF;
    return pair.nodes;
  }
  return source.accepted;
}

function measuredStates(entry, documents) {
  const rows = seriesFor(entry, documents);
  return rows.map((row, index) => {
    const measured = row.observed || row.actual || row;
    const predecessor = row.predecessor ?? row.source_predecessor;
    const theta = row.theta_deg;
    if (row.index !== index || !Number.isFinite(theta) || Math.abs(theta - 5 * index) > 1e-8 ||
        (index > 0 && predecessor !== rows[index - 1].endpoint)) {
      throw Error('Broken first-cycle predecessor or control at ' + entry.source);
    }
    const opening = measured.finger_N || measured.open_N;
    const values = [
      opening[0], opening[1], measured.upper_drive_torque_Nm ?? measured.upper_Nm,
      measured.lower_drive_torque_Nm ?? measured.lower_Nm, measured.drive_torque_Nm ?? measured.drive_Nm
    ];
    if (values.some(value => !Number.isFinite(value))) throw Error('Missing recorded load at ' + theta);
    return {index, theta, endpoint: row.endpoint, values};
  });
}

function maximum(states, channel) {
  const largest = Math.max(...states.map(state => Math.abs(state.values[channel])));
  const tied = states.filter(state => Math.abs(state.values[channel]) === largest);
  const first = tied[0];
  return {absolute_load: largest, signed_first_value: first.values[channel], first_index: first.index,
    first_angle_deg: first.theta, first_endpoint: first.endpoint, sampled_ties: tied.length};
}

function build(plan, documents) {
  const channels = ['plus_open_N', 'minus_open_N', 'upper_torque_Nm', 'lower_torque_Nm', 'total_torque_Nm'];
  const cases = plan.cases.map(entry => {
    const states = measuredStates(entry, documents);
    return {thickness_mm: entry.thickness_mm, waist: entry.waist, lower_pole: entry.lower_pole,
      accepted_controls: states.length, through_outgoing_deg: states.at(-1).theta,
      absolute_load_bounds: Object.fromEntries(channels.map((name, i) => [name, maximum(states, i)]))};
  });
  if (cases.length !== 16 || new Set(cases.map(c => [c.thickness_mm, c.waist, c.lower_pole].join('/'))).size !== 16) {
    throw Error('Expected all sixteen different grip and thickness cases');
  }
  return {schema: plan.schema, source_commit: plan.source_commit, scope: plan.scope, units: plan.units,
    accepted_case_control_pairs: cases.reduce((total, entry) => total + entry.accepted_controls, 0), cases};
}

const [root, parameters, output] = process.argv.slice(2);
const plan = JSON.parse(readFileSync(parameters, 'utf8'));
const documents = {};
for (const [path, expected] of Object.entries(plan.inputs)) {
  const raw = readFileSync(resolve(root, path));
  if (raw.length !== expected.bytes || createHash('sha256').update(raw).digest('hex') !== expected.sha256) {
    throw Error('Measured source differs: ' + path);
  }
  documents[path] = JSON.parse(raw.toString('utf8'));
}
writeFileSync(output, JSON.stringify(build(plan, documents), null, 2) + '\n');
