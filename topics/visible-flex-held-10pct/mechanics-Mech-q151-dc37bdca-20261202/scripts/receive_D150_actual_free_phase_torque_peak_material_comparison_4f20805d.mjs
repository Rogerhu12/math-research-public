export function receive(plan,read) {
  const check=(condition,message)=>{if(!condition)throw new Error(message);};
  const metrics=['C_mm','membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs','torque_Nm'];
  const comparison=(oldValue,newValue)=>{
    check(Number.isFinite(oldValue)&&Number.isFinite(newValue),'Nonfinite measured quantity');
    const absolute=Math.abs(oldValue-newValue);
    const relative=absolute===0?0:absolute/Math.max(Math.abs(newValue),Number.MIN_VALUE);
    return {previous:oldValue,current:newValue,absolute,relative,passes_2pct:relative<=.02};
  };
  const rows=plan.cases.map(item=>{
    const m=read(item.manifest),s=read(item.response);
    check(m.run_id===String(plan.run_id)&&m.source_sha===plan.source_commit&&m.solver_step==='success'&&m.source_recovery==='success','Different actual producer');
    check(m.job.name===item.case&&m.script_sha256===plan.script_sha256&&m.request_sha256===plan.request_sha256,'Different numerical script/request');
    const at=m.job.args.indexOf('--plan'),ps=m.job.args.indexOf('--plan-sha');
    check(at>=0&&ps>=0&&m.job.args[at+1]===item.parameter.path&&m.job.args[ps+1]===item.parameter.sha256,'Different physical parameter');
    const declared=m.outputs['selected_fine_phase_peak_material_response.json'];
    check(declared.bytes===item.response.bytes&&declared.sha256===item.response.sha256,'Result differs from actual producer');
    check(plan.cases.length===1&&item.body==='D150'&&item.h_mm===.6&&item.degree===20&&item.index===136&&item.leg==='return'&&item.size==='D150'&&item.scale===0.8268001397202,'Different original D150 control');
    check(s.body===item.body&&s.h_mm===item.h_mm&&s.size===item.size&&s.scale===item.scale&&s.degree===item.degree,'Different shell or control');
    check(s.original_fine_control.index===item.index&&s.original_fine_control.leg===item.leg,'Different actual history point');
    check(s.original_fine_control.parent_document_sha256===s.actual_original_predecessor.document_sha256&&s.actual_original_predecessor.index===item.index-1,'Different chronological predecessor');
    for(const [name,digest] of [['selected_original/point_result.json',s.original_fine_control.document_sha256],['selected_original/parent_point_result.json',s.actual_original_predecessor.document_sha256]])check(m.outputs[name]?.sha256===digest,'Original control ownership mismatch '+name);
    check(s.physical_coordinates===3045&&s.fixed_S_allowed===3038&&s.frame_measurement.old_physical_coordinates===3009&&s.frame_measurement.new_physical_coordinates===3045,'Different displacement spaces');
    check(s.field.iteration===0&&!s.source_measures_at_changed_field&&!s.frame_measurement.old_natural_matrix_recomputed,'Unexpected recalculation of accepted field');
    const f=m.outputs[s.field.member];
    check(f?.sha256===s.field.sha256&&f.npy_raw_payload_sha256['x.npy']===s.field.x_sha256&&f.npy_raw_payload_sha256['g.npy']===s.field.g_sha256,'Different actual field or gradient');
    check(s.field_witness.physical_x_sha256===s.field.x_sha256&&Math.max(...s.field_witness.native_sampled_six_jet_relative)<1e-8,'Physical field replay differs');
    check(s.achieved_source_stationarity&&s.frame_measurement.same_field_two_source_stationarity&&s.qualified_adjacent_responses,'Original engineering qualification failed');
    for(const [rule,blocks] of [['G3',328],['G5',556]]) {
      const q=s[rule],src=q.source.measured_same_x_source;
      check(q.qualified&&q.constraint_pose_pass&&q.positive_amplitude&&q.projected_inf<=2e-5,'Original source stationarity failed');
      check(src.blocks===blocks&&m.outputs[src.member]?.sha256===src.sha256&&!q.source.accepted_source_field_recomputed,'Different complete source work');
      check(s.frame_measurement.allowed.fixed_S.rank===36&&s.frame_measurement.allowed.fixed_S.requested===36,'Missing added material directions');
    }
    const source={},spatial={};
    for(const key of metrics) {
      source[key]=comparison(s.G3[key],s.G5[key]);
      spatial[key]=comparison(s.old_to_new.G5[key].previous,s.G5[key]);
      check(source[key].passes_2pct===s.source_pair[key].passes_2pct&&spatial[key].passes_2pct===s.old_to_new.G5[key].passes_2pct,'Different adjacent comparison');
    }
    return {body:s.body,h_mm:s.h_mm,size:s.size,degree:s.degree,index:item.index,leg:item.leg,
      control:s.original_fine_control,parent:s.actual_original_predecessor,field:s.field,
      source_archive:item.archive,source_files:{manifest:item.manifest,response:item.response,parameter:item.parameter},
      physical_dimensions:[3009,3045],allowed_dimensions:[3002,3038],added_material_directions:36,physical_corrections:0,
      G5:Object.fromEntries(metrics.map(k=>[k,s.G5[k]])),projected_inf:{G3:s.G3.projected_inf,G5:s.G5.projected_inf},
      original_material_work:{G3:s.G3.source.measured_same_x_source,G5:s.G5.source.measured_same_x_source},
      source_comparison:source,displacement_comparison:spatial,
      source_passes:Object.values(source).filter(x=>x.passes_2pct).length,displacement_passes:Object.values(spatial).filter(x=>x.passes_2pct).length,
      maximum_source_relative:Math.max(...Object.values(source).map(x=>x.relative)),
      maximum_displacement_relative:Math.max(...Object.values(spatial).map(x=>x.relative))};
  });
  return {session:plan.session,run_id:plan.run_id,source_commit:plan.source_commit,numerical_script:plan.script,
    numerical_script_sha256:plan.script_sha256,original_request_sha256:plan.request_sha256,
    scope:'One actual return-20-degree torque-peak control from the accepted D150 h=0.6 mm 2.5-degree free-amplitude history. Its original field meets the original source residual gate in the enlarged space; no physical correction was needed.',
    acceptance_relative:.02,source_comparisons:rows.length*metrics.length,source_passes:rows.reduce((n,x)=>n+x.source_passes,0),
    displacement_comparisons:rows.length*metrics.length,displacement_passes:rows.reduce((n,x)=>n+x.displacement_passes,0),rows,
    whole_history_recomputed:false,whole_history_new_space_convergence_claimed:false,complete_deformed_stability_classified:false};
}
export function csv(result) {
  const keys=['body','h_mm','degree','index','leg','C_mm','total_J','membrane_J','bending_J','torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs','maximum_source_relative','maximum_displacement_relative'];
  return keys.join(',')+'\n'+result.rows.map(row=>keys.map(k=>(k in row?row[k]:row.G5[k])).join(',')).join('\n')+'\n';
}
import fs from 'node:fs';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import path from 'node:path';
if (process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const parameter=process.argv[2]||'parameters/D150_actual_free_phase_torque_peak_material_comparison_4f20805d.json';
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,parameter),'utf8'));
  const read=spec=>{
    if(!/^[0-9a-f]{40}$/.test(spec.ref)||spec.path.startsWith('/')||spec.path.split('/').includes('..'))throw new Error('Invalid original source');
    let raw;const local=path.join(root,spec.path);
    if(fs.existsSync(local)) {const candidate=fs.readFileSync(local);if(candidate.length===spec.bytes&&createHash('sha256').update(candidate).digest('hex')===spec.sha256)raw=candidate;}
    if(!raw)raw=execFileSync('git',['show',spec.ref+':./'+spec.path],{cwd:root,maxBuffer:100000});
    if(raw.length!==spec.bytes||createHash('sha256').update(raw).digest('hex')!==spec.sha256)throw new Error('Different original source '+spec.path);
    return JSON.parse(raw);
  };
  const result=receive(plan,read);process.stdout.write(process.argv.includes('--csv')?csv(result):JSON.stringify(result,null,2)+'\n');
}
