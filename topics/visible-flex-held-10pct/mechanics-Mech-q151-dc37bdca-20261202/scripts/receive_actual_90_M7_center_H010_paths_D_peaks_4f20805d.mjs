#!/usr/bin/env node
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function receive(inputs, documents) {
  const [center, path, peaks] = documents;
  if (!center.both_center_equations_solved || !center.critical_h_radial_source_2pct) throw new Error('Center source equations');
  const stages = {};
  for (const [rule, v] of Object.entries(center.centers)) {
    const o = v.observation;
    if (v.status !== 'solved' || v.K !== 65 || v.M !== 7 || o.all_fixed_coefficients !== 2932 ||
        o.negative || o.near_zero || !o.fixed_section_minimum_resolved) throw new Error('Center section ' + rule);
    stages[rule] = {h_mm:v.h_mm, C_mm:v.C_mm, x_sha256:v.x_sha256, npz_sha256:v.checkpoint_sha256,
      force_N:o.force_N, curvature_N_per_mm:o.k_N_per_mm, projected_inf:o.projected_inf,
      section_minimum:o.fixed_section_lambda_min, dimension:o.all_fixed_coefficients};
  }
  if (!path.complete || path.requested !== 22 || Object.keys(path.states).length !== 22) throw new Error('Path coverage');
  const histories = [0,30].map(angle => {
    const actual = Array.from({length:11},(_,i)=>path.states['H150_h010-a'+angle+'-i'+(13+i)]);
    if (actual.some(x=>!x)) throw new Error('Missing path point');
    return {angle_deg:angle, indices:[13,23], actual_count:actual.length,
      qualified_chain_count:actual.filter(x=>x.chain_source_qualified).length,
      energy_response_source_pass_count:actual.filter(x=>x.rule_2pct).length,
      sampled_strains_source_pass_count:actual.filter(x=>x.mid_and_both_2pct && x.each_surface_2pct.quadrature_exterior_abs && x.each_surface_2pct.quadrature_interior_abs).length,
      terminal_field:actual.at(-1).field};
  });
  if (!peaks.complete || peaks.new_equilibria !== 0 || Object.keys(peaks.points).length !== 3) throw new Error('Peak records');
  const sampled = [4,5,6].map(index=>{
    const p = peaks.points['D150_h060-a0-i0'+index];
    return {index,field:p.field,old_128_to256_relative:p.actual_128_256_relative,
      G5_domain_256_to512:p.source_G5_sampled_peak, G5_plus_material_traces_256_to512:p.G5_plus_exact_traces};
  });
  return {inputs, near_full_fold_90:{original_M5:center.original, contract:center.contract, stages,
    source_rule_h_and_C:center.source_rule_h_and_C, angular_M5_to_M7:center.angular_M5_to_M7,
    angular_h_qualified:center.critical_h_adjacent_angular_2pct, local_sides_at_M7:center.source_side_brackets_verified,
    radial_space_at_M7:center.adjacent_radial_space_at_M7_measured},
    H150_h010_L2_positive:{contract:path.contract,histories,space_or_stability_assumed:path.source_displacement_space_or_stability_assumed},
    D150_h060_L2_membrane_peaks:{contract:peaks.contract, physical_blocks:peaks.physical_blocks, sampled},
    additional_solves_or_integrals_by_reception:0};
}

const [project,plan,output] = process.argv.slice(2);
if (!project || !plan || !output) throw new Error('Usage: node receiver.mjs PROJECT PLAN OUTPUT');
const inputs = JSON.parse(readFileSync(plan,'utf8')).inputs;
const documents = inputs.map(entry => {
  const raw = readFileSync(resolve(project,entry.path));
  const digest = createHash('sha256').update(raw).digest('hex');
  if (raw.length !== entry.bytes || digest !== entry.sha256) throw new Error('Changed source ' + entry.path);
  return JSON.parse(raw.toString('utf8'));
});
writeFileSync(output,JSON.stringify(receive(inputs,documents),null,2) + '\n');
