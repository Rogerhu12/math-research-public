import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {existsSync,readFileSync,writeFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';

const base = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const digest = value => createHash('sha256').update(value).digest('hex');

export function receive(plan,raw,hash) {
  const check=(ok,message)=>{if(!ok)throw Error(message)};
  const doc=id=>{
    const spec=plan.sources[id],value=raw[id];
    check(typeof value==='string' && value.length===spec.bytes && hash(value)===spec.sha256,'Different original '+id);
    return JSON.parse(value);
  };
  const ordered=x=>JSON.stringify(x,(k,v)=>v&&typeof v==='object'&&!Array.isArray(v)
    ? Object.fromEntries(Object.keys(v).sort().map(k=>[k,v[k]])):v);
  const equal=(a,b)=>ordered(a)===ordered(b);
  const manifest=doc('manifest'),job=doc('job'),resume=doc('resume'),incoming=doc('incoming'),prior=doc('prior'),
        parent=doc('parent'),held=doc('held'),faces=doc('faces'),selection=doc('selection'),status=doc('status'),summary=doc('summary');
  check(equal(manifest.job,job)&&manifest.run_id===String(plan.archive.run_id)&&manifest.solver_step==='success'&&
    manifest.source_sha===plan.archive.source_commit && job.args[job.args.indexOf('--release-hand')+1]==='polar' &&
    job.args[job.args.indexOf('--release-progress-sha256')+1]===plan.sources.resume.sha256&&
    resume.source_receipt.sha256===plan.sources.prior.sha256,'Different numerical release or registered source');
  for(const id of ['incoming','parent','held','faces','selection','status','summary']) {
    const spec=plan.sources[id],member=spec.path.split('/output/')[1];
    check(manifest.outputs[member].sha256===spec.sha256&&manifest.outputs[member].bytes===spec.bytes,'Different original '+member);
  }
  const p=resume.actual_stage,q=parent.source,H=held.actual,r=summary.states[0];
  check(equal(resume.source_archive,prior.polar.archive)&&equal(resume.source_archive,incoming.original_archive)&&
    equal(incoming.held_parent,q)&&equal(parent,prior.polar.actual_parent)&&
    equal(prior.waist.actual_parent.source,q)&&prior.waist.complete&&prior.waist.spectrum==='resolved_positive'&&
    !prior.polar.complete&&prior.polar.spectrum===null&&p.h_mm===.6&&p.history_index===9&&
    p.theta_deg===45&&p.source==='g5t512'&&p.release==='polar','Different original held parent or release case');
  check(held.index===9&&held.theta_deg===45&&held.endpoint===q.endpoint&&held.operator_identity===parent.held_operator&&
    held.stationary_on_fine_rule&&H.proper_pose&&H.source_rule==='g5t512'&&
    H.x_sha256===p.held_field&&H.x_sha256===q.x_sha256&&H.d_sha256===q.d_sha256&&
    faces.x_sha256===q.x_sha256&&faces.d_sha256===q.d_sha256&&parent.new_parent_shell_traversals===0&&
    selection.parents['9'].endpoint===held.endpoint&&selection.physical_model===parent.model,
    'Different source field, controls or loaded observations');
  const attempt=incoming.attempts.from_loaded,stage=p.contact_columns;
  check(incoming.origin.operator===p.operator&&incoming.origin.physical===p.physical&&
    attempt.final&&attempt.x===p.current_x&&attempt.extra===p.current_pose&&attempt.spectrum===null&&
    stage.length===2&&stage[0].total===4131&&stage[0].complete===4131&&stage[1].total===4131&&stage[1].complete===480&&
    p.remaining_half_step_columns===3651,'Different released stationary field or source columns');
  const terminal='release_source/009-polar/'+r.state;
  const progress='release_source/009-polar/progress.json';
  check(summary.states.length===1&&status.complete===1&&r.complete&&r.stage==='complete'&&r.hand==='polar'&&r.index===9&&
    r.state===p.release_state&&r.projected_inf===attempt.projected_inf&&r.projected_inf<2e-5&&
    r.stationary_axes.radial_probe&&r.stationary_axes.angular_probe&&r.spectrum==='neutral_or_unresolved'&&
    manifest.outputs[terminal].sha256+'.npz'===r.state&&manifest.outputs[terminal].npy_raw_payload_sha256['x.npy']===attempt.x&&
    manifest.outputs[terminal].npy_raw_payload_sha256['extra.npy']===attempt.extra&&r.signed_finger_N.length===2&&
    [r.C_over_C0,r.amplitude_ratio,r.potential_J,...r.signed_finger_N].every(Number.isFinite),
    'Different terminal release or independent read');
  return {schema:'q151-actual-45-degree-polar-release-from-held-H060-v1',archive:plan.archive,
    thickness_mm:p.h_mm,fixture:'fixed/free',loading_index:held.index,loading_angle_deg:held.theta_deg,
    held_parent:{endpoint:held.endpoint,x_sha256:q.x_sha256,d_sha256:q.d_sha256,operator:parent.held_operator,
      material_gradient_sha256:q.raw_material_g,projected_inf:H.projected_inf,finger_N:H.finger_N,
      upper_drive_torque_Nm:H.upper_drive_torque_Nm,lower_drive_torque_Nm:H.lower_drive_torque_Nm,
      drive_torque_Nm:H.drive_torque_Nm},
    waist_release:{source_receipt:resume.source_receipt,selected:prior.waist.chosen,
      measurement:prior.waist.selected_measurement,spectrum:prior.waist.spectrum},
    polar_release:{operator:p.operator,physical:p.physical,allowed_coordinates:4131,
      original_x_sha256:attempt.x,original_pose_sha256:attempt.extra,source_member:terminal,source_state:manifest.outputs[terminal],
      C_over_C0:r.C_over_C0,amplitude_ratio:r.amplitude_ratio,potential_J:r.potential_J,projected_inf:r.projected_inf,
      finger_N:r.signed_finger_N,stationary_axes:r.stationary_axes,spectrum:r.spectrum,
      detailed_progress:{member:progress,...manifest.outputs[progress]}},
    new_equilibria:0,new_source_integrals:0};
}
if(process.argv[1] && pathToFileURL(resolve(process.argv[1])).href===import.meta.url) {
  const [, , registration,out]=process.argv, plan=JSON.parse(readFileSync(registration,'utf8')),raw={};
  for(const [k,m] of Object.entries(plan.sources)) {
    const p=resolve(base,m.path);
    raw[k]=existsSync(p)?readFileSync(p,'utf8'):execFileSync('git',['show',m.publication+':./'+m.path],
      {cwd:base,maxBuffer:100000,encoding:'utf8'});
  }
  writeFileSync(out,JSON.stringify(receive(plan,raw,digest),null,2)+'\n');
}
