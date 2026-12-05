import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function collect(p,read,hash){
  function check(ok,why){if(!ok)throw Error(why);}
  const t=read(p.root+'/run.json'),m=JSON.parse(t);
  check(hash(t)===p.manifest_sha256 && m.source_sha===p.source_commit && Number(m.run_id)===p.run,'producer');
  function member(n){
    const t=read(p.root+'/output/'+n);
    check(hash(t)===p.members[n] && m.outputs[n].sha256===p.members[n],n);
    return JSON.parse(t);
  }
  const old=member('initial/point_result.json'),v=member('first5_corrected_material_response.json');
  const step=member('correction/progress.json'),id=member('correction_identity.json');
  check(v.contract===id.contract && step.contract===id.contract && old.field.x_sha256===id.original_field &&
        v.h_mm===.6 && v.degree===5 && old.source_stationarity_both && v.physical_coordinates===3045 &&
        v.fixed_S_allowed===3038 && id.self_entry_sha256===m.script_sha256 && m.job.args.includes(id.request_sha256),'controls');
  check(step.history[0].new_36_projected_inf>2e-5 && step.history.at(-1).x_sha256===v.field.x_sha256 &&
        step.field.x_sha256===v.field.x_sha256 && m.outputs[v.field.member].npy_raw_payload_sha256['x.npy']===v.field.x_sha256 &&
        m.outputs[v.field.member].sha256===v.field.sha256 && v.field_witness.physical_x_sha256===v.field.x_sha256,'corrected field');
  const metrics=['C_mm','membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs',
    'quadrature_interior_abs','maximum_surface_abs','torque_Nm'];
  function compare(before,after,actual){
    const table={};
    for(const n of metrics){
      const a=n==='maximum_surface_abs' ? Math.max(before.quadrature_exterior_abs,before.quadrature_interior_abs) : before[n],b=after[n],relative=Math.abs(a-b)/Math.abs(b),item=actual[n];
      check(item.previous===a && item.current===b && item.relative===relative &&
            item.passes_2pct===(relative<=.02),'quantity '+n);
      table[n]={previous:a,current:b,relative,passes_2pct:item.passes_2pct};
    }
    return table;
  }
  const rows={};
  for(const rule of ['G3','G5']){
    const q=v[rule],s=q.source,entry=m.outputs[s.member];
    check(entry.sha256===s.sha256 && entry.npy_raw_payload_sha256['gradient.npy']===s.gradient_sha256 &&
          s.coverage.blocks===(rule==='G3'?328:556) && q.positive_amplitude && q.constraint_pose_pass &&
          q.projected_inf<=2e-5 && q.qualified,'original source');
    rows[rule]={blocks:s.coverage.blocks,material_angles:s.coverage.rule.nt,physical_gradient_sha256:s.gradient_sha256,
      projected_inf:q.projected_inf,projected_l2:q.projected_l2,retained_F5_inf:q.retained_F5_projected_inf,
      added_36_inf:q.new_36_projected_inf,responses:compare(old[rule],q,v.old_to_new[rule])};
  }
  const pair=compare(v.G3,v.G5,v.source_pair);
  check(v.achieved_source_stationarity && v.qualified_adjacent_responses && Object.values(rows).every(q=>
    Object.values(q.responses).every(k=>k.passes_2pct)) && Object.values(pair).every(k=>k.passes_2pct),'response comparison');
  return {producer:p,theta_deg:v.degree,h_mm:v.h_mm,physical_coordinates:v.physical_coordinates,
    fixed_S_free_positive_C_directions:v.fixed_S_allowed,original_F5_field:old.field.x_sha256,
    corrected_F2p5_field:v.field,embedded_F5_new_direction_force_inf:step.history[0].new_36_projected_inf,
    accepted_updates:v.field.iteration,current_G3_HVPs:step.history.reduce((s,h)=>s+(h.pcg_actions||[]).length,0),
    source_responses:rows,G3_to_G5_at_new_field:pair,native_six_jet_relative:v.field_witness.native_sampled_six_jet_relative,
    adjacent_material_spacing_pass_at_this_angle:true,complete_deformed_spectrum_at_new_field:v.complete_deformed_stability_classified};
}

const base=process.argv[2]||'.';
const read=n=>fs.readFileSync(path.join(base,n),'utf8');
const hash=t=>createHash('sha256').update(t).digest('hex');
const p=JSON.parse(read('parameters/H060_first5_measured_F2p5_stationary_response_4f20805d.json'));
process.stdout.write(JSON.stringify(collect(p,read,hash),null,2)+'\n');
