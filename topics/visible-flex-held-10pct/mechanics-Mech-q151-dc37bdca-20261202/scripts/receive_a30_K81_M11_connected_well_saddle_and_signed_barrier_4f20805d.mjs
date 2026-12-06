import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const sha = x => crypto.createHash('sha256').update(x).digest('hex');
const require = (ok, message) => { if (!ok) throw new Error(message); };
const signs = {minimum:1,saddle:-1};
const count = {G3:328,G5:556};

export function receive(plan, docs) {
  const {readback:r, execution:a, well:w, M9:old, reader_run:run, reader_registration:reg}=docs;
  for(const key of ['archive_bytes','archive_sha256','archive_id','job_id','run_id','source_commit'])
    require(r.resumed_archive[key]===r[key] && r[key]===reg[key], 'Changed measured saddle producer');
  const outputs={'readback':'actual_K81_M11_30_degree_saddle_after_552_G5_blocks.json',
    'execution':'actual_saddle_execution_and_stop.json'};
  for(const [node,e] of Object.entries(r.source_records))outputs['source_'+node]=e.member;
  for(const [key,name] of Object.entries(outputs)) {
    const f=plan.sources[key], m=run.outputs[name];
    require(f.bytes===m.bytes && f.sha256===m.sha256,'Different source document '+name);
  }
  const original=old.a30.connected_pair, t=r.two_measured_endpoints, common=r.interior.at(-1),
    wb=w.branches.minimum, sb=r.branches.saddle, well=wb.accepted_root, saddle=sb.root;
  require(run.solver_step==='success' && run.source_recovery==='success' && run.source_sha===plan.reader.source_commit &&
    run.run_id===String(plan.reader.run_id) && run.job.args.includes(plan.sources.reader_registration.sha256) &&
    r.role_execution.physical_contract===r.contract && w.contract===r.contract &&
    r.registered_minimum[1]===plan.sources.well.sha256 && w.original_pair[1]===plan.sources.M9.sha256 &&
    w.K===81 && w.M===11 && w.angle_deg===30 && w.h_mm===r.h_mm && r.h_mm===t.h_mm && t.h_mm===plan.physical_h_mm &&
    w.physical===r.physical && r.physical===5628 && w.fixed_C_S===r.fixed_C_S && r.fixed_C_S===5620 &&
    original.common_parent.common_middle_state===r.original_M9_middle && common.parent===r.original_M9_middle &&
    common.force_sign===-1 && common.G5_state===t.common_M11_middle && sb.common_middle===common.G5_state &&
    wb.common_M11_middle===common.G5_state && wb.status==='measured_connected_root' &&
    wb.steps.length===3 && sb.steps.length===3 && a.recorded_report.accepted_root_state===saddle.G5_state &&
    a.stops['incomplete.json'].actual.exception==='KeyError' && a.stops['incomplete.json'].actual.reason==="'status'",
    'Different physical control, path, raw stop or recovered root');
  const saddleFields={};
  for(const [node,entry] of Object.entries(r.source_records)){
    const tagData={}, source=docs['source_'+node];
    require(entry.sha256===plan.sources['source_'+node].sha256,'Different section material index');
    for(const [tag,total] of Object.entries(count)){
      const base='points/'+node+'/'+tag+'/', q=source.latest_states[base+'progress.json'],
        m=source.source_cursors[base+'states/blocks/full_section/index.json'];
      require(q.member===base+'states/'+q.checkpoint_sha256+'.npz' && q.status==='solved' &&
        q.order===Number(tag.slice(1)) && q.h_mm===r.h_mm && m.completed===total && m.total===total,
        'Incomplete fixed-section material response');
      tagData[tag]={C_mm:q.C_mm,x:q.x_sha256,state:q.checkpoint_sha256,parent:q.parent.state_sha256,
        index:m.sha256,material_contract:m.contract,blocks:total};
    }
    require(tagData.G5.parent===tagData.G3.state && tagData.G5.C_mm===tagData.G3.C_mm,'Disconnected G3/G5 section');
    saddleFields[node]=tagData;
  }
  require(saddleFields.same_middle_M11.G5.state===common.G5_state &&
    saddleFields.same_middle_M11.G3.parent===r.original_M9_middle,'Unrelated negative middle section');
  const states=new Set([common.G5_state]), wells=new Set([common.G5_state]), wellSteps=[];
  for(const [i,step] of sb.steps.entries()){
    const o=saddleFields['saddle-M11-0'+(i+1)];
    require(step.accepted && states.has(step.parent) && step.state===o.G5.state && step.parent===o.G3.parent &&
      step.C_mm===o.G5.C_mm, 'Disconnected continuation to saddle');
    states.add(step.state);
  }
  for(const s of wb.steps) {
    const pair=s.measurement.by_rule;
    require(s.continuation_accepted && wells.has(s.parent_state) && s.G3_solver_parent.state_sha256===s.parent_state &&
      s.G5_solver_parent.state_sha256===pair.G3.state_sha256 && s.G5_state===pair.G5.state_sha256 &&
      Object.entries(count).every(([k,n])=>pair[k].source_blocks===n && pair[k].fixed_section_positive &&
        pair[k].fixed_section_dimensions===5620 && pair[k].status==='solved'), 'Disconnected continuation to well');
    wellSteps.push({parent:s.parent_state,C_mm:s.actual_C_mm,state:s.G5_state,by_rule:Object.fromEntries(
      Object.entries(pair).map(([k,v])=>[k,{state:v.state_sha256,x:v.x_sha256,blocks:v.source_blocks}]))});
    wells.add(s.G5_state);
  }
  require(wells.has(well.source_state) && states.has(saddle.G5_state) && t.minimum_state===well.source_state &&
    t.saddle_state===saddle.G5_state && t.minimum_C_mm===well.measurement.C_mm && t.saddle_C_mm===saddle.C_mm &&
    t.minimum_C_mm>t.saddle_C_mm && saddle.G5_state===saddleFields['saddle-M11-03'].G5.state &&
    well.accuracy.maximum_linearized_force_N<=1e-7 && saddle.accuracy.maximum_linearized_force_N<=1e-7,
    'Unmatched connected root');
  const paired={};
  for(const [tag,oldRow] of Object.entries(original.by_rule)) {
    const row=t.by_rule[tag], floor=well.measurement.by_rule[tag], top=saddle.by_rule[tag], change={};
    require(floor.fixed_section_positive && top.fixed_section_positive && floor.k_N_per_mm>0 && top.k_N_per_mm<0 &&
      top.index===saddleFields['saddle-M11-03'][tag].index && top.state_sha256===saddleFields['saddle-M11-03'][tag].state,
      'Different radial sign or source at an endpoint');
    for(const k of ['energy_J','membrane_J','bending_J']){
      change[k]=top.source_observables[k]-floor.source_observables[k];
      require(change[k]===row.M11_saddle_minus_minimum[k],'Changed signed energy decomposition');
    }
    const family=oldRow.normalized.whole_family.reference_J, angle=oldRow.normalized.same_angle.reference_J,
      net=change.energy_J, relative=Math.abs(net-oldRow.delta_U_J)/Math.abs(net);
    require(oldRow.delta_U_J===row.M9_net_barrier_J && relative===row.relative_to_M11 &&
      (relative<=.02)===row.passes_2pct && row.reference_whole_family_bending_J===family &&
      row.R===net/family && row.envelope_dR_dlnh===-2*change.membrane_J/family,'Changed normalized barrier');
    const counts={};
    for(const [role,source,oldRole] of [['minimum',floor,'well'],['saddle',top,'saddle']]){
      const all=row.endpoint_responses[role], failed=[];
      for(const k of ['C_mm','k_N_per_mm','energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs']){
        const fine=['C_mm','k_N_per_mm'].includes(k)?source[k]:source.source_observables[k];
        const coarse=k==='C_mm'?original[oldRole+'_C_mm']:k==='k_N_per_mm'?oldRow[oldRole+'_k_N_per_mm']:oldRow[oldRole][k];
        const delta=Math.abs(fine-coarse), err=delta/Math.abs(fine), comp=all[k];
        require(comp.M11===fine && comp.M9===coarse && comp.absolute_difference===delta && comp.relative_to_M11===err &&
          comp.passes_2pct===(err<=.02),'Different endpoint comparison '+tag+'/'+role+'/'+k);
        if(!comp.passes_2pct)failed.push(k);
      }
      counts[role]={assessed:8,passed:8-failed.length,outside_2pct:failed};
    }
    paired[tag]={M11_saddle_minus_minimum:change,M9_net_barrier_J:oldRow.delta_U_J,barrier_relative_to_M11:relative,
      barrier_within_2pct:row.passes_2pct,endpoint_responses:row.endpoint_responses,endpoint_2pct_counts:counts,
      normalized:{whole_family_reference_J:family,same_angle_reference_J:angle,R_family:net/family,R_angle:net/angle,
        local_dR_family_dlnh:-2*change.membrane_J/family,local_dR_angle_dlnh:-2*change.membrane_J/angle},
      decomposition_roundoff_J:net-(change.membrane_J+change.bending_J)};
  }
  const net3=paired.G3.M11_saddle_minus_minimum.energy_J,net5=paired.G5.M11_saddle_minus_minimum.energy_J;
  return {degree:30,h_mm:r.h_mm,K:81,M:11,physical:r.physical,fixed_section:r.fixed_C_S,natural:r.natural_reference,
    measured_branch:{original_M9_middle:common.parent,common_M11_middle:common.G5_state,minimum_steps:wellSteps,
      saddle_steps:sb.steps,saddle_material_sources:saddleFields},
    minimum:{C_mm:well.measurement.C_mm,G5_state:well.source_state,accuracy:well.accuracy,by_rule:well.measurement.by_rule},
    saddle,by_rule:paired,source_barrier_absolute_J:Math.abs(net3-net5),
    source_barrier_relative_to_G5:Math.abs(net3-net5)/Math.abs(net5),original_stop:r.incomplete,
    producer_comparison_available:r.producer_comparison_available,original_saved_root:a.recorded_report,
    physical_archive:r.resumed_archive,reader:plan.reader};
}
function main() {
  const [planPath,destination]=process.argv.slice(2);
  const base=process.cwd(), plan=JSON.parse(fs.readFileSync(planPath,'utf8')), docs={};
  for(const [key,item] of Object.entries(plan.sources)) {
    let raw;
    if(fs.existsSync(path.join(base,item.path))) raw=fs.readFileSync(path.join(base,item.path));
    else raw=execFileSync('git',['-C',base,'show',item.ref+':./'+item.path],{maxBuffer:100000});
    require(raw.length===item.bytes && sha(raw)===item.sha256,'Different original document '+key);
    docs[key]=JSON.parse(raw);
  }
  fs.writeFileSync(destination,JSON.stringify(receive(plan,docs),null,2)+'\n');
}
if(process.argv[1] && pathToFileURL(path.resolve(process.argv[1])).href===import.meta.url) main();
