#!/usr/bin/env node
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';

function calculate(caseName, manifestText, runText, wrapperText, traceText, hash) {
  const manifest=JSON.parse(manifestText), parent=manifest.parents[caseName];
  const run=JSON.parse(runText), wrapper=JSON.parse(wrapperText);
  function check(ok,message) { if (!ok) throw Error(message); }
  check(parent && run.case===caseName && run.source_sha===manifest.source_commit &&
    String(run.run_id)===String(manifest.run_id) && String(run.attempt)===String(manifest.attempt) &&
    hash(runText)===parent.run_receipt_sha256,'Original run identity differs');
  for (const [name,text] of [['contact_run.json',wrapperText],['trace.csv',traceText]]) {
    check(hash(text)===run.outputs[name].sha256 &&
      encodeURIComponent(text).replace(/%[0-9A-F]{2}/g,'_').length===run.outputs[name].bytes,'Source text differs: '+name);
  }
  check(wrapper.status==='time budget exhausted' && wrapper.stage==='cycle' &&
    wrapper.state_archive_sha256===run.outputs['states.npz'].sha256 && wrapper.cycle_sha256===run.outputs['cycle.json'].sha256 &&
    wrapper.releases_saved===0 && wrapper.github_source===run.source_sha && wrapper.loaded_count===parent.loaded_count &&
    !Object.keys(run.outputs).some(k=>k.includes('readback')),'Original timeout/return differs');
  function splitRecord(line) {
    const fields=[];let value='',quoted=false;
    for (let i=0;i<line.length;i++) {
      const c=line[i];
      if (c==='"') {
        if (quoted && line[i+1]==='"') {value+='"';i++;}
        else quoted=!quoted;
      } else if (c===',' && !quoted) {fields.push(value);value='';}
      else value+=c;
    }
    check(!quoted,'Unterminated CSV quote');fields.push(value);return fields;
  }
  const lines=traceText.trimEnd().split(/\r?\n/),names=splitRecord(lines.shift());
  const rows=lines.map(line=>{
    const values=splitRecord(line);
    check(values.length===names.length,'CSV shape differs');
    return Object.fromEntries(names.map((key,i)=>[key,values[i]]));
  });
  check(rows.length===parent.loaded_count && parent.planned_loaded_count===145,'Prefix length differs');
  function number(row,k) {
    check(row[k]!=='' && Number.isFinite(Number(row[k])),'Invalid row field '+k);
    return Number(row[k]);
  }
  const labels={},otherLabels=[],nonstationary=[],otherPose=[];
  let worstGradient=0,energyError=0,torqueError=0,springError=0;
  const fingerEuler=parent.parameters.gap==='compliant'?[0,0]:null;
  let fingerAboveJoint=0;
  for (const [i,row] of rows.entries()) {
    const theta=i<=72?5*i:5*(144-i);
    check(row.group==='states' && number(row,'index')===i && number(row,'index_in_group')===i &&
      Math.abs(number(row,'theta_deg')-theta)<1e-9 && row.direction===(i<=72?'increasing':'decreasing'),
      'Noncontiguous original loading/return prefix at '+i);
    const g=number(row,'grad_inf_scaled'),label=row.stability_status;
    worstGradient=Math.max(worstGradient,g);
    if (g>parent.parameters.gtol || row.stationary!=='True') nonstationary.push(i);
    if (row.proper_pose!=='True') otherPose.push(i);
    labels[label]=(labels[label]||0)+1;
    if(label!=='no_resolved_negative') otherLabels.push({index:i,theta_deg:theta,label});
    const total=number(row,'total_potential_J'),spring=number(row,'finger_J');
    const dx=[number(row,'plus_center_travel_mm'),number(row,'minus_center_travel_mm')];
    const exact=parent.parameters.gap==='compliant'?.5*parent.parameters.finger_stiffness*(dx[0]**2+dx[1]**2)/1000:0;
    if(parent.parameters.gap==='fixed') check(dx.every(v=>v===0),'Fixed fingertips traveled');
    if(fingerEuler) {
      for(const [j,side] of ['plus','minus'].entries()) {
        const residual=Math.abs(parent.parameters.finger_stiffness*dx[j]-number(row,side+'_outward_center_force_N'));
        fingerEuler[j]=Math.max(fingerEuler[j],residual);
        fingerAboveJoint=Math.max(fingerAboveJoint,residual-g);
      }
    }
    springError=Math.max(springError,Math.abs(spring-exact));
    energyError=Math.max(energyError,Math.abs(total-number(row,'membrane_J')-number(row,'bending_J')-number(row,'contact_J')-spring));
    torqueError=Math.max(torqueError,Math.abs(number(row,'drive_torque_Nm')-number(row,'upper_drive_torque_Nm')-number(row,'lower_drive_torque_Nm')));
  }
  const last=rows.at(-1),state={};
  for(const k of ['index','theta_deg','total_potential_J','membrane_J','bending_J','contact_J','finger_J',
    'drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','grad_inf_scaled',
    'plus_outward_center_force_N','minus_outward_center_force_N','plus_center_travel_mm','minus_center_travel_mm']) state[k]=number(last,k);
  check(state.index===parent.last_index && Math.abs(state.theta_deg-parent.last_theta_deg)<1e-9 &&
    parent.next_index===rows.length && parent.next_theta_deg===5*(144-rows.length) &&
    145-rows.length===parent.remaining_loaded_count,'Continuation ordinal differs');
  return {schema:'q151-original-h020-text-timeout-prefix-v1',case:caseName,source_commit:run.source_sha,run_id:run.run_id,
    run_receipt_sha256:hash(runText),wrapper_sha256:hash(wrapperText),trace_sha256:hash(traceText),
    artifact_id:parent.artifact_id,artifact_advertised_zip_sha256:parent.zip_sha256,artifact_bytes:parent.artifact_bytes,
    cycle_sha256:wrapper.cycle_sha256,states_npz_sha256:wrapper.state_archive_sha256,states_bytes:run.outputs['states.npz'].bytes,
    native_raw_x_sha256_from_manifest:run.outputs['states.npz'].npy_raw_payload_sha256['x.npy'],
    native_raw_d_sha256_from_manifest:run.outputs['states.npz'].npy_raw_payload_sha256['d.npy'],
    all_original_trace_rows_examined:rows.length,native_stationary_count:rows.length-nonstationary.length,
    native_nonstationary_indices:nonstationary,native_improper_indices:otherPose,native_max_grad_inf_scaled:worstGradient,
    producer_spectral_labels:labels,other_producer_spectral_rows:otherLabels,
    max_abs_total_energy_decomposition_J:energyError,max_abs_upper_plus_lower_minus_total_Nm:torqueError,
    max_abs_spring_energy_formula_J:springError,max_abs_compliant_finger_Euler_N:fingerEuler,
    max_compliant_finger_Euler_excess_over_native_joint_residual:fingerEuler?fingerAboveJoint:null,last_state:{...state,direction:last.direction,
      producer_stationary:last.stationary==='True',producer_proper:last.proper_pose==='True',producer_spectral_label:last.stability_status},
    next_index:parent.next_index,next_theta_deg:parent.next_theta_deg,remaining_loaded_count:parent.remaining_loaded_count,
    releases_returned:wrapper.releases_saved,independent_readback_returned:false,original_binary_opened_in_this_check:false,new_equilibrium_solves:0};
}
const [caseName,manifest,run,wrapper,trace,output]=process.argv.slice(2);
if (!output) throw Error('Expected CASE PARENT_MANIFEST RUN_JSON WRAPPER_JSON TRACE_CSV OUTPUT_JSON');
const read=path=>readFileSync(path,'utf8');
const hash=text=>createHash('sha256').update(text,'utf8').digest('hex');
const result=calculate(caseName,read(manifest),read(run),read(wrapper),read(trace),hash);
writeFileSync(output,JSON.stringify(result,null,2)+'\n');
