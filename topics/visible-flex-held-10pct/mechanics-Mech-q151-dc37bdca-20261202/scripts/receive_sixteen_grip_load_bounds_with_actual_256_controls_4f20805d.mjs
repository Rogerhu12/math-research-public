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
  const prior = documents[plan.prior], cases = JSON.parse(JSON.stringify(prior.cases));
  const lookup = new Map(cases.map(row => [keyOf(row),row]));
  const terminals = new Map();
  for (const rec of prior.extensions) terminals.set(rec.case,rec.current_terminal);
  for (const c of cases) {
    if (c.current_endpoint) terminals.set(keyOf(c),c.current_endpoint);
    if (!terminals.has(keyOf(c))) {
      const last = Object.values(c.absolute_load_bounds).find(v => v.first_index === c.accepted_controls - 1);
      if (!last) throw Error('Original terminal field unavailable for ' + keyOf(c));
      terminals.set(keyOf(c),last.first_endpoint);
    }
  }
  const tally = () => cases.reduce((n,c) => n+c.accepted_controls,0);
  if (lookup.size !== 16 || prior.accepted_case_control_pairs !== tally() || tally() !== plan.previous_count) {
    throw Error('Different original load inventory');
  }
  const extensions = [];
  for (const added of plan.sources) {
    const source = documents[added.path], counts = added.cases;
    const records = added.single_case ? [source] : source.cases;
    if (source.new_equilibria !== 0 || source.new_source_integrations !== 0 ||
        records.length !== Object.keys(counts).length) throw Error('Different signed source: '+added.path);
    const used = new Set();
    for (const rec of records) {
      const key=keyOf(rec), c=lookup.get(key), target=counts[key];
      const previous=rec.previous_count ?? rec.previous_controls;
      if (!target || used.has(key) || previous !== target[0] || rec.accepted_count !== target[1] ||
          c.accepted_controls !== previous || rec.accepted.length !== target[1]-target[0]) throw Error('Different counts at '+key);
      used.add(key);
      const item=extend(c,rec.accepted,rec.previous_endpoint,terminals.get(key));
      terminals.set(key,item.current_terminal);
      extensions.push({...item,source:added.path,archive_id:rec.archive_id,archive_sha256:rec.archive_sha256});
    }
  }
  for (const c of cases) c.current_endpoint=terminals.get(keyOf(c));
  const final=tally();
  if (final !== plan.accepted_count) throw Error('Different measured control total');
  const maxima={};
  for(const name of channels) {
    const absolute_load=Math.max(...cases.map(c => c.absolute_load_bounds[name].absolute_load));
    maxima[name]={absolute_load,attained_on:cases.filter(c => c.absolute_load_bounds[name].absolute_load===absolute_load)
      .map(c => ({case:keyOf(c),...c.absolute_load_bounds[name]}))};
  }
  return {schema:plan.schema,scope:prior.scope,previous_receipt:plan.prior,previous_accepted_case_control_pairs:plan.previous_count,
    accepted_case_control_pairs:final,complete_first_return_paths:cases.filter(c=>c.accepted_controls===145).length,
    units:prior.units,extensions,observed_maxima_across_cases:maxima,cases};
}

const [root, parameters, output] = process.argv.slice(2);
const plan=JSON.parse(readFileSync(parameters,'utf8')), documents={};
for (const [path, expected] of Object.entries(plan.inputs)) {
  const raw=readFileSync(resolve(root,path));
  if (raw.length !== expected.bytes || createHash('sha256').update(raw).digest('hex') !== expected.sha256) throw Error('Different source ' + path);
  documents[path]=JSON.parse(raw.toString('utf8'));
}
writeFileSync(output,JSON.stringify(build(plan,documents),null,2)+'\n');
