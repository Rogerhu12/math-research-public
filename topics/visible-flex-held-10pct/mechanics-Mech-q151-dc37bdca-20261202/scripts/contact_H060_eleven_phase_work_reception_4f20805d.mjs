import fs from 'node:fs'
import path from 'node:path'
import crypto from 'node:crypto'
import {fileURLToPath} from 'node:url'
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..')
function summarize(reg, load) {
  const run=load(reg,'run.json',reg.receipt_sha256)
  if(run.run_id!==String(reg.run)||run.source_sha!==reg.source_sha||run.script_sha256!==reg.producer_sha256||run.case!==reg.case) throw Error('Different mechanics source')
  const member=name=>load(reg,'output/'+name,run.outputs[name].sha256)
  const summary=member('phase_work_summary.json')
  const frame=member('frame.json')
  if(summary.plan!==reg.original_plan_sha256||summary.producer!==reg.producer_sha256||
     run.outputs['phase_work_summary.json'].sha256!==reg.summary_sha256||run.outputs['frame.json'].sha256!==reg.frame_sha256||
     run.outputs['material_derivatives.npz'].sha256!==reg.bank_sha256||!frame.normalized_phase_source.passed) throw Error('Changed shared phase frame')
  const rows=[]
  for(const [name,s] of Object.entries(summary.fields).sort(([a],[b])=>a.localeCompare(b))) {
    const root='fields/'+name+'/'
    const key=root+'source_at_same_state.json'
    const a=member(key),o=a.origin
    const r=a.retained,e=a.expanded
    const gnew=Math.max(...a.new_material_coordinates.map(Math.abs))
    if(s.same_state_sha256!==run.outputs[key].sha256||a.expanded_dimension!==a.retained_dimension+12||
       r.projected_inf!==s.old_ginf||e.projected_inf!==s.new_ginf||gnew!==s.added_ginf||
       e.d_sha256!==r.d_sha256||a.new_material_coordinates.length!==12) throw Error('Different field embedding '+name)
    const row={field:name,fixture:a.registered.fixture??name.slice(0,name.lastIndexOf('-')),index:o.index,theta_deg:o.theta_deg,direction:o.direction,
      roles:o.roles,source_field:o,source_measurement:key,source_sha256:run.outputs[key].sha256,
      retained_x:r.x_sha256,expanded_x:e.x_sha256,d:e.d_sha256,old_allowed:a.retained_dimension,expanded_allowed:a.expanded_dimension,
      previous_status:a.prior_status,added_material_allowed_components:a.new_material_coordinates,
      max_new_material_work:gnew,retained_G5_inf:r.projected_inf,expanded_G5_inf:e.projected_inf,
      retained_stationary:stationary(r),expanded_stationary:stationary(e),at_signed_seed:fields(e)}
    if(run.outputs[root+'progress.json']) {
      const ptr=member(root+'progress.json'),v=ptr.observed
      if(ptr.origin.index!==o.index||ptr.model_contract.source_x!==r.x_sha256||v.operator_identity!==e.operator_identity||
         v.x_sha256!==ptr.x_sha256||v.d_sha256!==ptr.d_sha256||ptr.state_sha256!==run.outputs[root+ptr.file].sha256)throw Error('Different accepted G5 iterate '+name)
      row.last={progress_sha256:run.outputs[root+'progress.json'].sha256,endpoint_member:root+ptr.file,
        endpoint_sha256:ptr.state_sha256,x:ptr.x_sha256,d:ptr.d_sha256,projected_inf:v.projected_inf,projected_l2:v.projected_l2,
        pose_error:v.constraint_residual,proper_pose:v.proper_pose,stationary_in_current_chart:stationary(v),...fields(v)}
    }
    if(run.outputs[root+'terminal.json']) {
      const t=member(root+'terminal.json')
      if((s.terminal_sha256&&s.terminal_sha256!==run.outputs[root+'terminal.json'].sha256)||
         t.endpoint_sha256!==row.last.endpoint_sha256||t.final.x_sha256!==row.last.x||t.final.d_sha256!==row.last.d)throw Error('Different terminal hand or shell '+name)
      row.terminal={sha256:run.outputs[root+'terminal.json'].sha256,stage:t.stage,dimension:t.full_allowed,spectrum:t.spectrum_head??null,
        source_axes:Object.fromEntries(Object.entries(t.source_axes).map(([rule,v])=>[rule,{stationary:v.stationary,projected_inf:v.actual.projected_inf}])),
        common_peak_grid:t.face?.grid??null,peak_sampling_radial:t.face?.radial?.passes??null,peak_sampling_angular:t.face?.angular?.passes??null,
        changes_from_same_source_parent:t.initial_to_final??null,final:fields(t.final),projected_inf:t.final.projected_inf}
    }
    rows.push(row)
  }
  if(rows.length!==11) throw Error('The source receipt must cover all eleven actual parents')
  return {schema:'q151-h060-eleven-stationary-source-parents-with-twelve-actual-material-directions-v1',run:reg.run,source_sha:reg.source_sha,
    receipt:reg.receipt_path,receipt_sha256:reg.receipt_sha256,artifact:{id:reg.artifact_id,zip_bytes:reg.zip_bytes,zip_sha256:reg.zip_sha256},
    original_plan_sha256:reg.original_plan_sha256,reference_frame_sha256:reg.frame_sha256,material_gradient_bank_sha256:reg.bank_sha256,
    stage:summary.stage,solver_step:run.solver_step,failure:run.outputs['failure_small.json']?member('failure_small.json'):null,
    fixed_source_rule:'G5 with 512 angular nodes',held_contact:'48 by 1536, unilateral frictionless contact, kp=128 N/mm^3',
    natural_metric:frame.normalized_phase_source,shared_material_diagnostic:summary.shared_source_work,fields:rows,
    scope:'The retained and enlarged residuals refer to the same measured shape and finger positions. Each subsequent accepted field belongs to its own historical fixture. A terminal classification and an independently converged force or peak each require their own evidence.'}
}
function stationary(v) {return v.proper_pose===true&&v.constraint_residual<1e-7&&v.projected_inf<=2e-5}
function fields(v) {
  return {opening_reactions_N:v.finger_N,independent_spring_travel_mm:v.finger_travel_mm,projected_cosine_ratio:v.C_over_C0,
    harmonic_amplitude_ratio:v.amplitude_ratio,upper_drive_torque_Nm:v.upper_drive_torque_Nm,lower_drive_torque_Nm:v.lower_drive_torque_Nm,
    total_drive_torque_Nm:v.drive_torque_Nm,membrane_J:v.membrane_J,bending_J:v.bending_J,
    shell_J:v.shell_J,contact_J:v.contact_J,spring_J:v.finger_J,total_potential_J:v.total_potential_J}
}
const [registration,output]=process.argv.slice(2)
if(!registration||!output)throw Error('Expected the receipt registration and output file')
const reg=JSON.parse(fs.readFileSync(registration,'utf8'))
const res=summarize(reg,(q,relative,sha)=>{
  const file=relative==='run.json'?path.resolve(base,q.receipt_path):path.resolve(base,path.dirname(q.receipt_path),relative)
  const bytes=fs.readFileSync(file)
  if(crypto.createHash('sha256').update(bytes).digest('hex')!==sha)throw Error('Different official member '+file)
  return JSON.parse(bytes.toString('utf8'))
})
fs.writeFileSync(output,JSON.stringify(res,null,2)+'\n')
