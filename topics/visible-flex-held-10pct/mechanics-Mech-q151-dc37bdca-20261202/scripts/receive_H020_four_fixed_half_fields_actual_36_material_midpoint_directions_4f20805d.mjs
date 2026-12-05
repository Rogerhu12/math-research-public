import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {existsSync, readFileSync, writeFileSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {fileURLToPath} from 'node:url';

function receive(plan,data) {
  const {run,identity,initial}=data;
  const check=(ok,msg)=>{if(!ok) throw Error(msg)};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const degrees=[30,45,60,90];
  const labels=['total_J','membrane_J','bending_J','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm',
    'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  check(Number(run.run_id)===plan.producer.run_id && run.source_sha===plan.producer.source_commit &&
    initial.contract===identity.contract && same(initial.degrees,degrees) && same(identity.degrees,degrees) &&
    initial.h_mm===.2 && identity.h_mm===.2 && initial.fixed_directions===3037 &&
    identity.field_and_midpoint_chart.angular_values_deg.length===36 &&
    identity.field_and_midpoint_chart.angular_values_deg.every((v,i)=>v===2.5+5*i),'Physical chart or source');
  for(const [key,source] of Object.entries(plan.source_files)) {
    if(key==='run') continue;
    const member=source.path.split('/output/')[1];
    check(run.outputs[member].bytes===source.bytes && run.outputs[member].sha256===source.sha256,'Changed '+member);
  }
  const rows=[];
  let adjacentPasses=0,quadraturePasses=0;
  const nearZero=[];
  for(const angle of degrees){
    const v=data['a'+angle],sources=v.measured_sources,field=v.actual_field;
    check(v.degree===angle && v.h_mm===.2 && v.target_C_mm===4.488711102974449 &&
      same(v.displacement_spaces,[3009,3045]) && v.measured_fixed_directions===3037 &&
      v.full_3037_source_stationarity===true && v.original_field_reused && v.correction_iterations===0,
      'Actual field or allowed space');
    const saved=run.outputs['angles/'+angle+'/'+field.member];
    check(saved.sha256===field.sha256 && saved.npy_raw_payload_sha256['x.npy']===field.x_sha256 &&
      saved.npy_raw_payload_sha256['g.npy']===field.g_sha256 && field.iteration===0,'Measured equilibrium identity');
    const rules={};
    for(const [label,order,blocks] of [['G3',3,328],['G5',5,556]]){
      const q=sources[label],p=initial.by_angle[angle][label],bank=q.current_force_provenance.shared_sweep;
      check(same(bank,initial.source_blocks[label]) && bank.source.order===order && bank.block_count===blocks &&
        bank.sha256===run.outputs[bank.member].sha256 && same(bank.source,identity.source_rules.find(r=>r.order===order)) &&
        q.archive.field_sha256===initial.original_fields[angle] && q.current_force_provenance.old_gradient===q.archive.joined_gradient_sha256 &&
        q.qualified && q.stationarity_pass && q.projected_inf<=q.stationarity_gate && q.stationarity_gate===2e-5 &&
        q.constraint_pose_pass && labels.every(k=>q[k]===p[k]) &&
        q.projected_inf===p.projected_inf && q.added_inf===p.added_inf,'Source-owned force, field or material response');
      rules[label]={old_field:q.archive.field_sha256,old_gradient:q.archive.joined_gradient_sha256,new_force_blocks:blocks,
        joined_projected_inf:q.projected_inf,additional_projected_inf:q.added_inf,pose_error:q.pose_error,
        constraint_error_mm:q.constraint_error_mm,remaining_raw_direction_work_max_N_mm:Math.max(...v.unresolved_direction_work_N_mm[label].map(Math.abs))};
    }
    const measured={};
    function verify(record,a,b){
      const abs=Math.abs(a-b),relative=b===0?null:abs/Math.abs(b);
      check(record.first===a && record.second===b && record.abs_difference===abs &&
        record.relative_to_second===relative && record.passes_2pct===(relative===null?abs===0:relative<=.02),
        'Different comparison or denominator');
    }
    for(const k of labels){
      const g3=sources.G3[k],g5=sources.G5[k],adj=v.held_and_midpoint_comparison.G5[k],ri=v.between_two_integrations[k];
      verify(ri,g3,g5); verify(adj,adj.first,g5);
      adjacentPasses+=Number(adj.passes_2pct); quadraturePasses+=Number(ri.passes_2pct);
      measured[k]={G3:g3,G5:g5,old_G5:adj.first,successive_difference:adj.abs_difference,
        successive_relative:adj.relative_to_second,source_difference:ri.abs_difference,source_relative:ri.relative_to_second};
      if(k==='S_mm') nearZero.push({angle,old_G5:adj.first,G5:g5,absolute_difference_mm:adj.abs_difference,
        relative_to_new_G5:adj.relative_to_second});
    }
    rows.push({angle,actual_field:field,original_coefficients:3009,physical_coefficients:3045,
      fixed_directions:3037,changed_nonlinear_iterations:v.correction_iterations,by_rule:rules,responses:measured});
  }
  return {h_mm:.2,C_target_mm:4.488711102974449,fixed_half_amplitude:true,degrees,chart_size:36,
    fixed_section_dimension:3037,old_reference_H_sha256:identity.single_natural_reference.old_matrix_sha256,
    comparisons_per_axis:48,G5_adjacent_passes:adjacentPasses,G3_G5_passes:quadraturePasses,
    near_zero_S_mm:nearZero,rows,scope:'Four positive half-amplitude sections on the measured 0.2 mm body, with signed S held at zero. The material comparison spans its 3009- and 3045-coordinate charts at these controls.',
    producer:plan.producer,sources:plan.source_files};
}
const base=dirname(dirname(fileURLToPath(import.meta.url)));
const plan=JSON.parse(readFileSync(join(base,'parameters/H020_four_fixed_half_fields_actual_36_material_midpoint_directions_4f20805d.json'),'utf8'));
const data=Object.fromEntries(Object.entries(plan.source_files).map(([key,s])=>{
  const path=join(base,s.path);
  const bytes=existsSync(path)?readFileSync(path):execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000});
  if(bytes.length!==s.bytes||createHash('sha256').update(bytes).digest('hex')!==s.sha256) throw Error(s.path);
  return [key,JSON.parse(bytes)];
}));
writeFileSync(join(base,'results/source_receipts/H020_four_fixed_half_fields_actual_36_material_midpoint_directions_4f20805d.json'),JSON.stringify(receive(plan,data),null,2)+'\n');
