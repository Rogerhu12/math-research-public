#!/usr/bin/env node
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function measure(spec, original) {
  const passes = record => record?.passes_2pct === true;
  if(original.angle_deg !== spec.degree || !original.both_center_equations_solved ||
     JSON.stringify(original.native_grid)!==JSON.stringify(spec.native_grid)) throw Error('Unresolved measured center');
  const stages = {};
  for (const rule of ['G3','G5']) {
    const d=original.centers[rule], o=d.observation;
    const dim=3*(2*spec.M+1)*spec.K+15-8;
    if(d.status!=='solved' || d.order!==Number(rule.slice(1)) || d.K!==spec.K || d.M!==spec.M ||
       !o.fixed_section_minimum_resolved || o.negative!==0 || o.near_zero!==0 ||
       o.all_fixed_coefficients!==dim || Math.abs(o.force_N)>1e-7 || Math.abs(o.k_N_per_mm)>3e-6 ||
       o.projected_inf>1e-8) throw Error('Unknown physical section or unresolved equations for '+rule);
    stages[rule]={h_mm:d.h_mm,C_mm:d.C_mm,x_sha256:d.x_sha256,npz_sha256:d.checkpoint_sha256,
      fixed_section_dimension:dim,lowest_normalized_eigenvalue:o.fixed_section_lambda_min,
      radial_force_N:o.force_N,relaxed_force_N:o.relaxed_radial_force_N,
      radial_stiffness_N_per_mm:o.k_N_per_mm,direct_schur_N_per_mm:o.direct_schur_N_per_mm,
      fixed_section_projected_inf:o.projected_inf};
  }
  const angular=original['angular_M'+(spec.M-2)+'_to_M'+spec.M], fine=stages.G5.h_mm;
  const diff=Math.abs(angular.h_mm.coarse-fine)/Math.abs(fine);
  if(angular.h_mm.fine!==fine || Math.abs(diff-angular.h_mm.relative_to_abs_fine)>1e-14 ||
      passes(angular.h_mm)!==(diff<=.02) || passes(angular.h_mm)!==original.critical_h_adjacent_angular_2pct ||
      passes(original.source_rule_h_and_C.h_mm)!==original.critical_h_radial_source_2pct) throw Error('Reported critical thickness');
  return {source:spec,old_physical_center:original.original,contract:original.contract,stages,
    near_full_local_branch:'Coalescence of a relaxed high-amplitude equilibrium and a radial saddle.',
    same_field_on_both_radial_rules:stages.G3.x_sha256===stages.G5.x_sha256,
    source_h_and_C:original.source_rule_h_and_C,physical_M_comparison:angular,
    h_converged_in_M:passes(angular.h_mm), meridian_adjacency_in_this_M:original['adjacent_radial_space_at_M'+spec.M+'_measured'],
    side_brackets_in_this_M:original.source_side_brackets_verified,additional_equilibria_by_receiver:0};
}

const [project,planPath,output]=process.argv.slice(2);
if(!project||!planPath||!output)throw Error('Usage: node receiver.mjs PROJECT PLAN OUTPUT');
const spec=JSON.parse(readFileSync(planPath,'utf8'));
const b=readFileSync(resolve(project,spec.rule_pair.path));
if(b.length!==spec.rule_pair.bytes || createHash('sha256').update(b).digest('hex')!==spec.rule_pair.sha256)
  throw Error('Different signed source result');
writeFileSync(output,JSON.stringify(measure(spec,JSON.parse(b)),null,2)+'\n');
