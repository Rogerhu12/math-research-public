import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

function receive(plan, {M11, M13}) {
  const well = M13.accepted_minimum;
  if (M11.degree !== 30 || M13.degree !== 30 || M11.K !== 81 || M13.K !== 81 ||
      M11.M !== 11 || M13.M !== 13 || M11.h_mm !== .00365 || M13.h_mm !== M11.h_mm ||
      M13.minimum_stage !== 'measured_connected_root' || M13.accepted_pair !== null ||
      !well || well.parent !== M13.common_negative || well.G5_state !== well.by_rule.G5.state_sha256) {
    throw Error('Different measured well or material branch');
  }
  const tags = ['G3', 'G5'];
  for (const tag of tags) {
    const before = M11.minimum.by_rule[tag], after = well.by_rule[tag];
    if (before.h_mm !== M13.h_mm || !before.fixed_section_positive || !after.fixed_section_positive ||
        before.k_N_per_mm <= 0 || after.k_N_per_mm <= 0 || after.C_mm !== well.C_mm) {
      throw Error('Different fixed section or radial sign at ' + tag);
    }
  }
  function compare(a, b) {
    const absolute = Math.abs(b - a);
    return [absolute, b === 0 ? null : absolute / Math.abs(b), absolute <= .02 * Math.abs(b)];
  }
  const rows = {};
  for (const key of ['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs','C_mm','k_N_per_mm']) {
    const read = point => tags.map(tag => {
      const row = point.by_rule[tag];
      const value = row[key] ?? row.source_observables[key];
      if (!Number.isFinite(value)) throw Error('Missing measurement ' + key + ' ' + tag);
      return value;
    });
    const old = read(M11.minimum), current = read(well);
    rows[key] = {M11: old, M13: current, space: old.map((v,i) => compare(v,current[i])),
                 M13_source: compare(current[0],current[1])};
  }
  return {degree: 30, h_mm: M13.h_mm, source_order: tags,
          comparison_columns: ['absolute_change','relative_to_second','passes_2pct'], accepted_minimum: well.G5_state,
          accepted_pair: null, common_negative: well.parent, force_interval_N: well.force_interval_N,
          slope_interval_N_per_mm: well.slope_interval_N_per_mm, input_sha256: Object.fromEntries(
            Object.entries(plan.source_inputs).map(([tag,item]) => [tag,item.sha256])), rows};
}

const root = path.resolve(process.argv[2] || '.');
const plan = JSON.parse(fs.readFileSync(path.join(root,'parameters/a30_M13_measured_minimum_and_adjacent_M11_observables_4f20805d.json'),'utf8'));
const inputs = {};
for (const [tag,item] of Object.entries(plan.source_inputs)) {
  const valid = b => b && b.length === item.bytes && crypto.createHash('sha256').update(b).digest('hex') === item.sha256;
  const local = path.join(root,item.path);
  let raw = fs.existsSync(local) ? fs.readFileSync(local) : null;
  if (!valid(raw)) {
    const prefix = execFileSync('git',['rev-parse','--show-prefix'],{cwd:root,encoding:'utf8'}).trim();
    raw = execFileSync('git',['show',item.ref + ':' + prefix + item.path],{cwd:root});
  }
  if (!valid(raw)) throw Error('Different registered source ' + tag);
  inputs[tag] = JSON.parse(raw);
}
fs.writeFileSync(path.join(root,'results/source_receipts',plan.stem + '.json'),JSON.stringify(receive(plan,inputs))+'\n');
