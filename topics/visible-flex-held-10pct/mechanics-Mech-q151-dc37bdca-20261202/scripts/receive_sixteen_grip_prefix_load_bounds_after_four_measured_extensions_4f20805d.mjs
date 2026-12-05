import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { createHash } from 'node:crypto';

const channelNames = ['plus_open_N', 'minus_open_N', 'upper_torque_Nm', 'lower_torque_Nm', 'total_torque_Nm'];

function readings(row) {
  if (row.observed) {
    const obs = row.observed;
    return [...obs.finger_N, obs.upper_drive_torque_Nm, obs.lower_drive_torque_Nm, obs.drive_torque_Nm];
  }
  return [...row.open_N, row.upper_Nm, row.lower_Nm, row.drive_Nm];
}

function caseKey(item) {
  return [item.thickness_mm, item.waist, item.lower_pole].join('/');
}

function extend(entry, update, source) {
  const before = entry.accepted_controls;
  const previousEndpoint = update.previous_final_endpoint;
  const confirmed = Object.values(entry.absolute_load_bounds).some(bound =>
    bound.first_index === before - 1 && bound.first_endpoint === previousEndpoint);
  if (!confirmed) throw Error('Old terminal state not identified in previous receipt: ' + caseKey(entry));
  const measured = source.accepted || source.accepted_fields;
  const oldTerminal = measured.find(row => row.index === before - 1);
  if (oldTerminal && oldTerminal.endpoint !== previousEndpoint) throw Error('Changed common terminal field');
  const additional = measured.filter(row => row.index >= before);
  if (!additional.length) throw Error('No accepted successor in ' + update.source);
  let parent = previousEndpoint;
  for (const row of additional) {
    const index = entry.accepted_controls;
    const angle = index * 5;
    if (row.index !== index || !Number.isFinite(row.theta_deg) || Math.abs(row.theta_deg - angle) > 1e-8 ||
        row.source_predecessor !== parent || !/^path_objects\/[0-9a-f]{64}\.npz$/.test(row.endpoint)) {
      throw Error('Discontinuous measured history at ' + caseKey(entry) + ' index ' + index);
    }
    const loads = readings(row);
    if (loads.length !== channelNames.length || !loads.every(Number.isFinite)) throw Error('Missing measured load');
    for (const [i, name] of channelNames.entries()) {
      const bound = entry.absolute_load_bounds[name];
      const signed = loads[i];
      const absolute = Math.abs(signed);
      if (absolute > bound.absolute_load) {
        entry.absolute_load_bounds[name] = {absolute_load: absolute, signed_first_value: signed,
          first_index: index, first_angle_deg: angle, first_endpoint: row.endpoint, sampled_ties: 1};
      } else if (absolute === bound.absolute_load) {
        bound.sampled_ties += 1;
      }
    }
    parent = row.endpoint;
    entry.accepted_controls++;
    entry.through_outgoing_deg = angle;
  }
  return {source: update.source, source_publication: update.source_publication, case: caseKey(entry),
    previous_controls: before, additional_controls: additional.length, current_controls: entry.accepted_controls,
    previous_terminal: previousEndpoint, current_terminal: parent};
}

function build(plan, documents) {
  const previous = documents[plan.previous_receipt];
  const cases = JSON.parse(JSON.stringify(previous.cases));
  const byKey = new Map(cases.map(entry => [caseKey(entry), entry]));
  const total = () => cases.reduce((sum, item) => sum + item.accepted_controls, 0);
  if (byKey.size !== 16 || cases.length !== 16 || total() !== plan.previous_control_pairs ||
      total() !== previous.accepted_case_control_pairs ||
      new Set(plan.updates.map(caseKey)).size !== plan.updates.length) throw Error('Unexpected baseline or repeated update');
  const extensions = plan.updates.map(update => extend(byKey.get(caseKey(update)), update, documents[update.source]));
  if (total() !== plan.expected_control_pairs) throw Error('Wrong number of accepted controls');
  return {schema: plan.schema, source_commit: plan.source_commit, scope: plan.scope, units: previous.units,
    previous_receipt: plan.previous_receipt, previous_accepted_case_control_pairs: previous.accepted_case_control_pairs,
    accepted_case_control_pairs: total(), extensions, cases};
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
