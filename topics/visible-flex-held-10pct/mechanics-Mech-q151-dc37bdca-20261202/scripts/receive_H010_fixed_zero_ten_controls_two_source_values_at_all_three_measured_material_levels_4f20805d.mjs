import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { receive } from './receive_H010_fixed_zero_ten_measured_material_controls_at_three_displacement_levels_4f20805d.mjs';

const planPath = 'parameters/H010_fixed_zero_ten_measured_material_controls_at_three_displacement_levels_4f20805d.json';
const acceptedPath = 'results/source_receipts/H010_fixed_zero_ten_measured_material_controls_at_three_displacement_levels_4f20805d.json';
const resultPath = 'results/source_receipts/H010_fixed_zero_ten_controls_two_source_values_at_all_three_measured_material_levels_4f20805d.json';
const digest = bytes => createHash('sha256').update(bytes).digest('hex');

export function measuredTable(plan, docs, accepted) {
  const metrics = [...accepted.primary_metrics, 'C_mm', 'S_mm', 'C_reaction_N',
    'S_constraint_reaction_N', 'torque_Nm', 'maximum_surface_abs'];
  const rules = ['G3', 'G5'];
  const controls = [];
  for (const point of accepted.controls) {
    const i = point.control;
    const middle = docs['middle' + i];
    const comparison = docs['comparison' + i];
    const byRule = {};
    for (const rule of rules) {
      const source = middle.measured_sources[rule];
      const old = comparison.original_2985_to_3009[rule];
      const fine = comparison.actual_3009_to_actual_3045[rule];
      byRule[rule] = {
        values_by_metric: metrics.map(k => [old[k].first, source[k], fine[k].second]),
        correction_checks: Object.fromEntries(Object.entries(source).filter(([k]) =>
          !metrics.includes(k) && k !== 'current_force_provenance')),
        source_member: source.current_force_provenance.member,
        source_sha256: source.current_force_provenance.sha256,
        gradient_sha256: source.current_force_provenance.gradient_sha256,
        source_contract: source.current_force_provenance.coverage.contract,
        completed_blocks: source.current_force_provenance.coverage.blocks,
        restored_blocks: source.current_force_provenance.coverage.restored,
        unresolved_direction_work_N_mm: middle.unresolved_direction_work_N_mm[rule]
      };
    }
    controls.push({
      i, target_C_mm: point.target_C_mm,
      actual_3009: middle.actual_field, contract: middle.contract,
      actual_3045: point.actual_3045.field,
      original_2985_x: point.parent_2985,
      raw_members: [plan.sources['middle' + i], plan.sources['comparison' + i]],
      measurements: byRule
    });
  }
  return {body: 'H010', thickness_mm: 0.1, fixed_degree: 0,
    measured_displacement_spaces: [2985, 3009, 3045], metrics,
    source_coverage_and_all_comparison_checks: acceptedPath,
    original_input_plan: planPath, original_archive: plan.archive,
    controls};
}

function main() {
  const plan = JSON.parse(readFileSync(planPath, 'utf8'));
  const docs = {};
  for (const [key, entry] of Object.entries(plan.sources)) {
    const bytes = execFileSync('git', ['show', entry.ref + ':./' + entry.path],
      {maxBuffer: 100000});
    if (bytes.length !== entry.bytes || digest(bytes) !== entry.sha256)
      throw Error('Different original measured source ' + key);
    docs[key] = JSON.parse(bytes);
  }
  const accepted = receive(plan, docs);
  const scientificReceipt = readFileSync(acceptedPath);
  if (digest(scientificReceipt) !== 'b0b4515ba96c7c7769753e0c67d5c78ec15b339f1d4bffd4257b48e77bff73a7'
      || scientificReceipt.toString('utf8') !== JSON.stringify(accepted) + '\n')
    throw Error('Different original ten-control receipt');
  writeFileSync(resultPath, JSON.stringify(measuredTable(plan, docs, accepted)) + '\n');
}

if (process.argv[1] && pathToFileURL(resolve(process.argv[1])).href === import.meta.url) main();
