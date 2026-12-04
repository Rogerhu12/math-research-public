#!/usr/bin/env node
import {readFileSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';

function receive(p,m,d) {
  if(Number(m.run_id)!==p.run_id||m.case!==p.case||m.source_sha!==p.commit||m.solver_step!=='success'||
     m.outputs['common_wall_angular_readback.json'].sha256!==p.result.sha256||d.original!==p.physical_parent||
     m.job.args[m.job.args.indexOf('--request-sha')+1]!==d.request_sha256||d.new_equilibria!==0||d.new_spectra!==0)
    throw Error('Source job or physical parent differs');
  const points={};
  for(const role of ['saddle','minimum']){
    const point=d.points[role], v=point.composite256, e=point.even128, o=point.odd128;
    if(point.actual_x_sha256!==p.x_sha256[role]||point.source_section_status_128!=='solved'||
       !point.exact_angular_pair.original_nodes_and_weights||!v.fixed_section_and_released_C_first_order)
      throw Error('Signed field and available stationarity '+role);
    for(const k of ['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs','surface_abs']){
      const a=point.observable_changes[k], union=k.endsWith('_J')?(e[k]+o[k])/2:Math.max(e[k],o[k]);
      if(Math.abs(v[k]-union)>1e-18||a.composite_256!==v[k])throw Error('Even/odd field observation '+k);
    }
    points[role]={x_sha256:point.actual_x_sha256,first_order_256:v.fixed_section_and_released_C_first_order,
      projected_inf:v.section_inf,projected_l2:v.section_l2,C_mm:v.C_mm,signed_C_force_N:v.signed_C_force_N,
      signed_S_force_N:v.signed_S_force_N,torque_Nm:v.torque_Nm,minimum_area_ratio:v.min_area_ratio,
      full_gradient_sha256:v.whole_physical_gradient_sha256,
      measurements:Object.fromEntries(Object.entries(point.observable_changes).map(([key,b])=>[key,{
        even128:b.original_128,composite256:b.composite_256,absolute_difference:b.absolute_difference,
        relative_to_abs_256:b.relative_to_abs_256,adjacent_2pct:b.adjacent_2pct}]))};
  }
  const barrier=d.held_pair_difference, observed=points.saddle.measurements.energy_J.composite256-points.minimum.measurements.energy_J.composite256;
  if(Math.abs(barrier.energy_difference_J.composite_256-observed)>1e-18||!barrier.both_registered_fields_first_order_256)
    throw Error('Different held pair energy difference');
  return {source:p,original_grid:d.original_grid,degree:d.angle_deg,h_mm:d.h_mm,K:d.K,M:d.M,points,
    common_h_escape_barrier:barrier,stable_negative_mode_types_from_128_only:true,
    composite256_deformed_inertia_measured:d.composite256_radial_stability_or_fold_rank_measured,
    new_equilibria:0,new_full_domain_even_integrals:0};
}

const [root,request,output]=process.argv.slice(2);
if(!root||!request||!output)throw Error('Usage: node receive.mjs PROJECT INPUTS OUTPUT');
const p=JSON.parse(readFileSync(request));
function read(s){const b=readFileSync(resolve(root,s.path));
  if(b.length!==s.bytes||createHash('sha256').update(b).digest('hex')!==s.sha256)throw Error('Signed input '+s.path);
  return JSON.parse(b);}
writeFileSync(output,JSON.stringify(receive(p,read(p.manifest),read(p.result)),null,2)+'\n');
