import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';

function advance603(cases, inventory, acceptedPoint) {
  const parent=inventory.accepted_outgoing_controls.at(-1);
  const existing=inventory.updated_case;
  const labels=['plus_open_N','minus_open_N','upper_torque_Nm','lower_torque_Nm','total_torque_Nm'];
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const name=c=>[c.thickness_mm,c.waist,c.lower_pole].join('/');
  if (cases.length!==16 || new Set(cases.map(name)).size!==16 || cases.reduce((s,c)=>s+c.accepted_controls,0)!==603 || inventory.accepted_case_control_pairs!==603 || !same(cases.find(c=>name(c)==='0.6/fixed/free_yaw'),existing) || parent.index!==24 || parent.endpoint!==existing.current_endpoint || existing.accepted_controls!==25) throw Error('Invalid 603-point predecessor inventory');
  if (!acceptedPoint) return {case_control_count:603,added_control_count:0,updated_inventory:null};
  const p=acceptedPoint;
  if (p.index!==25 || Math.abs(p.theta_deg-125)>1e-10 || p.source_predecessor!==parent.endpoint || !/^path_objects\/[0-9a-f]{64}\.npz$/.test(p.endpoint) || ![p.x,p.d,p.operator,p.material_gradient,p.source_step_sha256].every(v=>/^[a-f0-9]{64}$/.test(v)) || p.source_rule!=='g5t512' || p.d!==parent.d || !p.proper_pose || !Number.isFinite(p.projected_inf) || p.projected_inf>2e-5 || !Number.isFinite(p.constraint_residual)||p.constraint_residual>=1e-7) throw Error('Invalid accepted 125-degree field');
  const o=p.observed, v=[...o.finger_N,o.upper_drive_torque_Nm,o.lower_drive_torque_Nm,o.drive_torque_Nm];
  if (v.length!==5 || !v.every(Number.isFinite)) throw Error('Invalid five-load response');
  const updated=JSON.parse(JSON.stringify(existing));
  for(const [j,k] of labels.entries()){
    const a=Math.abs(v[j]), old=updated.absolute_load_bounds[k];
    if(a>old.absolute_load)updated.absolute_load_bounds[k]={absolute_load:a,signed_first_value:v[j],first_index:p.index,first_angle_deg:p.theta_deg,first_endpoint:p.endpoint,sampled_ties:1};
    else if(a===old.absolute_load)old.sampled_ties+=1;
  }
  Object.assign(updated,{accepted_controls:26,through_outgoing_deg:p.theta_deg,current_endpoint:p.endpoint});
  const all=cases.map(c=>name(c)===name(existing)?updated:c);
  const maxima=Object.fromEntries(labels.map(k=>{
    const m=Math.max(...all.map(c=>c.absolute_load_bounds[k].absolute_load));
    const attained=all.filter(c=>c.absolute_load_bounds[k].absolute_load===m).map(c=>({case:name(c),...c.absolute_load_bounds[k]}));
    return [k,{absolute_load:m,attained_on:attained,total_sampled_ties:attained.reduce((n,c)=>n+c.sampled_ties,0)}];
  }));
  const positive=inventory.opposing_total_torque.positive_Nm, t120=parent.loads.total_torque_Nm, t115=inventory.accepted_outgoing_controls.at(-2).loads.total_torque_Nm,t125=o.drive_torque_Nm;
  return {case_control_count:all.reduce((s,c)=>s+c.accepted_controls,0),added_control_count:1,updated_case:updated,observed_maxima_across_cases:maxima,torque_Nm:{positive60:positive,negative115:t115,negative120:t120,actual125:t125},sampled_negative_peak_at_120:t115>t120&&t125>t120&&t120<0,absolute_torque_decreased_120_to_125:Math.abs(t125)<Math.abs(t120)};
}

function comparisonSummary(axis) {
  const entries=Object.entries(axis.items), failures=[], zeros={}, relative=[];
  for (const [quantity,v] of entries) {
    const delta=Math.abs(v.coarse-v.fine), recorded=v.absolute_difference??v.abs_difference;
    if (!Number.isFinite(delta)||recorded!==delta) throw Error('Unmatched absolute difference for '+quantity);
    if(v.relative_to_fine===null){zeros[quantity]=recorded;continue}
    const r=Math.abs(delta/v.fine);
    if(!Number.isFinite(r)||Math.abs(r-v.relative_to_fine)>1e-12*Math.max(1,r))throw Error('Unmatched relative difference for '+quantity);
    relative.push({quantity,ratio:v.relative_to_fine});
    if(v.relative_to_fine>.02)failures.push(quantity);
  }
  relative.sort((a,b)=>b.ratio-a.ratio);
  return {quantities:entries.length,with_relative_difference:relative.length,largest_relative_difference:relative[0]??null,above_two_percent:failures,absolute_difference_when_relative_is_null:zeros};
}

function receive604(plan,base,previous600,previous603,source,manifest) {
  const check=(ok,message)=>{if(!ok)throw Error(message)};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const label=c=>[c.thickness_mm,c.waist,c.lower_pole].join('/');
  check(base.accepted_case_control_pairs===599 && previous600.previous_accepted_case_control_pairs===599 && previous600.accepted_case_control_pairs===600 && previous603.previous_accepted_case_control_pairs===600 && previous603.accepted_case_control_pairs===603,'Different predecessor ledgers');
  const cases=base.cases.map(c=>label(c)===label(previous603.updated_case)?previous603.updated_case:label(c)===label(previous600.updated_case)?previous600.updated_case:c);
  const counts=Object.fromEntries(cases.map(c=>[label(c),c.accepted_controls]));
  check(same(counts,previous603.case_control_counts),'Different accepted case counts');
  const prior=previous603.accepted_outgoing_controls, last=prior.at(-1), row=source.actual_125;
  const src=source.archive,member=manifest.outputs[plan.current.path.split('/').at(-1)];
  check(member.sha256===plan.current.sha256 && member.bytes===plan.current.bytes && manifest.source_sha===plan.readback_source && manifest.run_id===plan.readback_run_id && manifest.script_sha256===plan.reader_sha256,'Different original reader output');
  check(source.producer[1]===plan.producer_sha256 && source.registration[1]===plan.producer_plan && source.measured_120[0]===previous603.current_source && source.measured_120[1]===plan.previous_control_sha256 && same(src,plan.physical_archive) && source.new_equilibria===0 && source.new_integrations===0,'Different physical archive or measured predecessor');
  check(source.previously_accepted===25 && source.accepted_count===26 && source.added_count===1 && source.stage==='accepted 125-degree control' && row && source.physical_model===plan.physical_model && source.coordinates.shell===4131 && source.coordinates.allowed_shell===4125 && source.coordinates.polar_gauge_rows===6 && source.coordinates.equatorial_finger_travel===0 && source.coordinates.material_rule==='g5t512','Different accepted control or material chart');
  check(row.selected==='source_predecessor' && source.verified_parent.member==='actual_120_parent_for_single_125_control.json' &&
    /^path_objects\/[0-9a-f]{64}\.npz$/.test(row.material_member) && manifest.solver_step==='success','Different selected predecessor or material state');
  const a=advance603(cases,previous603,row);
  check(a.case_control_count===604 && a.added_control_count===1,'Different updated count');
  for(const[k,v] of [['upper_drive_torque_Nm','upper_torque_Nm'],['lower_drive_torque_Nm','lower_torque_Nm'],['drive_torque_Nm','total_torque_Nm']]){
    const torque=[prior.at(-2).loads[v],last.loads[v],row.observed[k]],window=source.torque_window[k];
    check(same(window.signed_Nm,torque) && same(window.degrees,[prior.at(-2).angle_deg,last.angle_deg,row.theta_deg]) && window.change_abs_120_to_125_Nm===Math.abs(torque[2])-Math.abs(torque[1]) && window.falls_after_120===(Math.abs(torque[2])<Math.abs(torque[1])),'Different measured signed torque window');
  }
  const updatedCounts={...counts,[label(a.updated_case)]:a.updated_case.accepted_controls};
  const loads={plus_open_N:row.observed.finger_N[0],minus_open_N:row.observed.finger_N[1],upper_torque_Nm:row.observed.upper_drive_torque_Nm,lower_torque_Nm:row.observed.lower_drive_torque_Nm,total_torque_Nm:row.observed.drive_torque_Nm};
  const axes={};
  for(const [k,v] of Object.entries(row.source_axes??{})){
    const rule={angular_probe:'g5t256',radial_probe:'g3t512'}[k];
    check(v.rule===rule && Number.isFinite(v.projected_inf) && v.stationary===(v.projected_inf<=2e-5) && [v.shell_gradient_sha256,v.projected_gradient_sha256].every(s=>/^[a-f0-9]{64}$/.test(s)),'Different material source evidence');
    axes[k]={rule:v.rule,projected_inf:v.projected_inf,stationary:v.stationary,shell_gradient_sha256:v.shell_gradient_sha256,projected_gradient_sha256:v.projected_gradient_sha256,comparison:comparisonSummary(v.comparison)};
  }
  const faceAxes=Object.fromEntries(Object.entries(row.face_axes??{}).map(([key,axis])=>[key,comparisonSummary(axis)]));
  return {schema:plan.stem,previous_receipt:plan.previous.path,previous_accepted_case_control_pairs:603,accepted_case_control_pairs:a.case_control_count,complete_first_return_paths:previous603.complete_first_return_paths,coverage:previous603.coverage,current_source:plan.current.path,physical_archive:src,case_control_counts:updatedCounts,updated_case:a.updated_case,observed_maxima_across_cases:a.observed_maxima_across_cases,added_controls:[{index:row.index,angle_deg:row.theta_deg,endpoint:row.endpoint,predecessor:row.source_predecessor,x:row.x,d:row.d,operator:row.operator,source_step_sha256:row.source_step_sha256,material_gradient:row.material_gradient,loads,amplitude_ratio:row.amplitude_ratio,primary_projected_inf:row.projected_inf,constraint_residual:row.constraint_residual,independent_sources:axes,face_axes:faceAxes,face_grid:row.face_grid??null,fine_envelope:row.fine_envelope??null,partial_source_members:Object.fromEntries(Object.entries(row.partial_sources_and_face??{}).map(([k,v])=>[k,v.member])),full_surface_and_material_member:row.source_member??null}],observed_torque_window:source.torque_window,opposing_total_torque:a.torque_Nm,sampled_negative_peak_at_120:a.sampled_negative_peak_at_120,absolute_torque_decreased_120_to_125:a.absolute_torque_decreased_120_to_125};
}

const root=path.resolve(process.argv[2] || '.');
const plan=JSON.parse(fs.readFileSync(path.join(root,'parameters/sixteen_grip_load_bounds_with_actual_604_controls_4f20805d.json'),'utf8'));
function read(spec) {
  const full=path.join(root,spec.path);
  const matches=b=>b.length===spec.bytes && crypto.createHash('sha256').update(b).digest('hex')===spec.sha256;
  let data=fs.existsSync(full)?fs.readFileSync(full):null;
  if(!data || !matches(data)) data=execFileSync('git',['-C',root,'show',spec.commit+':./'+spec.path],{maxBuffer:100000});
  if(!matches(data))throw Error('Changed registered source '+spec.path);
  return JSON.parse(data);
}
const result=receive604(plan,read(plan.base),read(plan.previous600),read(plan.previous),read(plan.current),read(plan.manifest));
fs.writeFileSync(path.join(root,'results/source_receipts',plan.stem+'.json'),JSON.stringify(result)+'\n');
