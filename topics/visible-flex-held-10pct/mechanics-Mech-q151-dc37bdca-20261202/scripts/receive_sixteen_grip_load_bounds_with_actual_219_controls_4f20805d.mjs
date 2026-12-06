import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';

const channels = ['plus_open_N','minus_open_N','upper_torque_Nm','lower_torque_Nm','total_torque_Nm'];
const keyOf = item => [item.thickness_mm, item.waist, item.lower_pole].join('/');

function extend(entry, record, previous, expectedTerminal) {
  const n = entry.accepted_controls;
  const same = Object.values(entry.absolute_load_bounds).filter(v => v.first_index === n - 1);
  if ((!expectedTerminal && !same.length) || (expectedTerminal && previous !== expectedTerminal) ||
      same.some(v => v.first_endpoint !== previous) || !record.length) throw Error('Different start at ' + keyOf(entry));
  let parent = previous;
  for (const [j, row] of record.entries()) {
    const m = row.observed;
    const values = [...m.finger_N,m.upper_drive_torque_Nm,m.lower_drive_torque_Nm,m.drive_torque_Nm];
    if (row.index !== n + j || Math.abs(row.theta_deg - 5*row.index) > 1e-8 || !Number.isFinite(row.theta_deg) ||
        row.source_predecessor !== parent || !/^path_objects\/[a-f0-9]{64}\.npz$/.test(row.endpoint) ||
        ![row.x,row.d,row.operator,row.material_gradient,row.source_step_sha256].every(v => /^[a-f0-9]{64}$/.test(v)) ||
        values.length !== 5 || !values.every(Number.isFinite)) throw Error('Different measured row at ' + keyOf(entry) + ':' + row.index);
    parent = row.endpoint;
    for (const [k, name] of channels.entries()) {
      const bound = entry.absolute_load_bounds[name], magnitude = Math.abs(values[k]);
      if (magnitude > bound.absolute_load) {
        entry.absolute_load_bounds[name] = {absolute_load:magnitude,signed_first_value:values[k],first_index:row.index,
          first_angle_deg:row.theta_deg,first_endpoint:row.endpoint,sampled_ties:1};
      } else if (magnitude === bound.absolute_load) bound.sampled_ties += 1;
    }
  }
  entry.accepted_controls += record.length;
  entry.through_outgoing_deg = record.at(-1).theta_deg;
  return {case:keyOf(entry),previous_controls:n,additional_controls:record.length,current_controls:entry.accepted_controls,
    previous_terminal:previous,current_terminal:parent};
}

function build(plan, documents) {
  const prior = documents[plan.previous_receipt], replay = documents[plan.ten_archive_readback], later = documents[plan.later_extensions];
  const cases = JSON.parse(JSON.stringify(prior.cases)), lookup = new Map(cases.map(row => [keyOf(row),row]));
  const count = () => cases.reduce((s,row) => s+row.accepted_controls,0);
  if (count() !== 159 || prior.accepted_case_control_pairs !== 159 || lookup.size !== 16 || cases.length !== 16 ||
      replay.previous_case_control_pairs !== 151 || replay.additional_case_control_pairs !== 49 || replay.measured_case_control_pairs !== 200 ||
      replay.cases.length !== 10 || replay.new_equilibria !== 0 || replay.new_source_integrations !== 0 ||
      later.cases.length !== 2 || later.additional_measured_case_controls !== 8 || later.new_source_integrations !== 0 || later.new_equilibria !== 0) {
    throw Error('Different input rows and controls');
  }
  const terminal = new Map(), extensions = [];
  for (const rec of replay.cases) {
    const key = keyOf(rec), entry = lookup.get(key);
    if (!entry || terminal.has(key) || rec.previous_controls !== entry.accepted_controls ||
        rec.accepted_count !== entry.accepted_controls+rec.accepted.length || rec.accepted.at(-1).endpoint !== rec.current_endpoint ||
        ![rec.archive_sha256,rec.physical_owner,rec.pointer_sha256].every(v => /^[0-9a-f]{64}$/.test(v))) {
      throw Error('Different original archive extension at '+key);
    }
    const item = extend(entry,rec.accepted,rec.previous_endpoint);
    terminal.set(key,item.current_terminal);
    extensions.push({...item,source:plan.ten_archive_readback,run_id:rec.run_id,archive_id:rec.archive_id,archive_sha256:rec.archive_sha256,
      physical_owner:rec.physical_owner,pointer_sha256:rec.pointer_sha256});
  }
  if (count() !== 208) throw Error('Different ten-archive total');
  function appendSigned(path, expectedRows, expectedControls) {
    const source = documents[path];
    const expected = new Map(expectedRows);
    if (source.additional_measured_case_controls !== expectedControls || source.new_source_integrations !== 0 ||
        source.new_equilibria !== 0 || source.cases.length !== expected.size) throw Error('Different signed source ' + path);
    for (const rec of source.cases) {
      const key = keyOf(rec), entry = lookup.get(key), target = expected.get(key);
      if (!target || rec.previous_count !== target[0] || rec.accepted_count !== target[1] ||
          entry.accepted_controls !== rec.previous_count || rec.accepted.length !== rec.accepted_count - rec.previous_count) {
        throw Error('Different signed extension at ' + key);
      }
      expected.delete(key);
      const item = extend(entry,rec.accepted,rec.previous_endpoint,terminal.get(key));
      terminal.set(key,item.current_terminal);
      extensions.push({...item,source:path,archive_id:rec.archive_id,archive_sha256:rec.archive_sha256});
    }
    if (expected.size) throw Error('Missing registered source rows in ' + path);
  }
  appendSigned(plan.later_extensions,[['0.2/compliant/synchronous',[9,12]],['0.8/compliant/free_yaw',[16,21]]],8);
  if (count() !== 216) throw Error('Different total after the compliant branches');
  appendSigned(plan.later_fixed_free,[['0.4/fixed/free_yaw',[12,15]]],3);
  if (count() !== 219) throw Error('Different total after the fixed-free branch');
  const largest = Object.fromEntries(channels.map(name => {
    const value = Math.max(...cases.map(c => c.absolute_load_bounds[name].absolute_load));
    return [name,{absolute_load:value,attained_on:cases.filter(c => c.absolute_load_bounds[name].absolute_load === value)
      .map(c => ({case:keyOf(c),...c.absolute_load_bounds[name]}))}];
  }));
  return {schema:plan.schema,source_commit:plan.source_commit,scope:plan.scope,units:prior.units,previous_receipt:plan.previous_receipt,
    previous_accepted_case_control_pairs:159,ten_archive_base:151,from_ten_original_archives:49,accepted_before_two_compliant_extensions:208,
    additional_compliant_original_controls:8,additional_fixed_free_original_controls:3,accepted_case_control_pairs:count(),complete_first_return_paths:cases.filter(c => c.accepted_controls===145).length,extensions,observed_maxima_across_cases:largest,cases};
}

const [root, parameters, output] = process.argv.slice(2);
const plan=JSON.parse(readFileSync(parameters,'utf8')), documents={};
for (const [path, expected] of Object.entries(plan.inputs)) {
  const raw=readFileSync(resolve(root,path));
  if (raw.length !== expected.bytes || createHash('sha256').update(raw).digest('hex') !== expected.sha256) throw Error('Different source ' + path);
  documents[path]=JSON.parse(raw.toString('utf8'));
}
writeFileSync(output,JSON.stringify(build(plan,documents),null,2)+'\n');
