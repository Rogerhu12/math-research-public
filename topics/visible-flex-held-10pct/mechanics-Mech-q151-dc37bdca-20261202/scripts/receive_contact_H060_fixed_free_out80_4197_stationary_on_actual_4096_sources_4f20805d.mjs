import { createHash } from 'node:crypto'
import { execFileSync } from 'node:child_process'
import { readFileSync } from 'node:fs'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { dirname, resolve } from 'node:path'

export function receive(plan, documents) {
  const {run, terminal, progress, failure, comparison, frame, initial, time, prior} = documents
  function require(value, reason) { if (!value) throw new Error(reason) }
  function same(a, b) {
    if (a === b) return true
    if (!a || !b || typeof a !== 'object' || typeof b !== 'object') return false
    const keys = Object.keys(a)
    return keys.length === Object.keys(b).length && keys.every(k => Object.hasOwn(b,k) && same(a[k],b[k]))
  }
  const c = progress.model_contract
  const final = terminal.final
  const first = comparison.previous
  const axis = terminal.source_axes.g3t4096
  const caseName = 'contact-H060-fixed-free80-4197-actual-4096-source-cursor-before-any-continuation'
  require(run.case === caseName && Number(run.run_id) === plan.archive.run && run.solver_step === 'failure' &&
    plan.archive.name === 'q151-extension-'+run.run_id+'-1-'+caseName && run.request_sha256 &&
    run.job.args.includes(c.plan_sha256) && comparison.plan_sha256 === c.plan_sha256,'Different physical request')
  for (const [key,s] of Object.entries(plan.originals)) {
    if (key === 'run' || key === 'prior') continue
    const member = s.path.split('/output/')[1]
    require(run.outputs[member].sha256 === s.sha256 && run.outputs[member].bytes === s.bytes,'Different '+member)
  }
  require(c.history_index===16 && c.h===.6 && same(c.contact,[96,3072,256]) &&
    same(c.coordinates,[4191,4203]) && same(c.allowed,[4185,4197]) && same(initial.contract,c) &&
    same(comparison.frame.criteria,frame.checks) && frame.checks.joint_W_sha256===c.shell_allowed_sha256 &&
    frame.checks.joint_A_sha256===c.pose_rows_sha256 && frame.checks.added_coordinate_indices.length===12 &&
    plan.originals.frame.sha256===c.reference && terminal.full_allowed===4197,'Different pressure, material or control frame')
  require(same(first,prior.field) && c.original_operator===first.operator_identity &&
    comparison.origin.x_sha256===first.x_sha256 && comparison.origin.index===16 && comparison.origin.theta_deg===80 &&
    comparison.origin.direction==='increasing' && terminal.origin.x===first.x_sha256 &&
    initial.added_allowed_residual>2e-5,'Different retained equilibrium or allowed phase work')
  require(terminal.stage==='real source field' && progress.rule===final.source_rule && final.source_rule==='g5t4096' &&
    progress.x_sha256===plan.physical_x && final.x_sha256===progress.x_sha256 && same(progress.observed,final) &&
    progress.state_sha256===plan.endpoint && terminal.endpoint_sha256===plan.endpoint && terminal.endpoint===progress.file &&
    same(progress.origin,terminal.origin) && same(final.finger_travel_mm,[0,0]) && final.lower_drive_torque_Nm===0 &&
    same(Object.keys(terminal.source_axes),['g3t4096']) && axis.stationary && terminal.operator===final.operator_identity,
    'Different source or endpoint')
  const checked = [final,axis.actual]
  require(checked.every(v=>v.x_sha256===plan.physical_x && v.d_sha256===progress.d_sha256 && v.proper_pose &&
    v.projected_inf<=2e-5 && v.constraint_residual<1e-7 && v.operator_identity===terminal.operator),
    'Different stationary physical readback')
  for (const [prefix,rec] of [['field/',terminal.gradient_arrays.shell_gradient],['field/independent/g3t4096/',axis.shell_gradient]]) {
    const m=run.outputs[prefix+rec.path]
    require(same(rec.shape,[4203]) && m.sha256===rec.npz_sha256 && m.npy_raw_payload_sha256['values.npy']===rec.raw_sha256,
      'Different complete shell gradient')
  }
  require(run.outputs['field/'+terminal.endpoint].sha256===plan.endpoint && !('g5t8192' in terminal.source_axes) &&
    !('face' in terminal) && !('spectrum_head' in terminal) && failure.error==='TimeoutError' &&
    failure.trace.includes('obs=ctrl.read(other,x,d)[2]') && failure.trace.includes('in evaluate') &&
    !Object.keys(run.outputs).some(k=>k.startsWith('field/independent/g5t8192/')),
    'Different stopping stage or available independent cursor')
  function quantity(v) {
    const o = {membrane_J:v.membrane_J,bending_J:v.bending_J,shell_J:v.shell_J,total_potential_J:v.total_potential_J,
      plus_open_N:v.finger_N[0],minus_open_N:v.finger_N[1],upper_Nm:v.upper_drive_torque_Nm,lower_Nm:v.lower_drive_torque_Nm,
      total_Nm:v.drive_torque_Nm,amplitude_ratio:v.amplitude_ratio}
    for (const side of ['middle','exterior','interior']) {
      const t=v.quadrature_strain_extrema
      o[side+'_max_abs_strain']=Math.max(Math.abs(t[side+'_min']),Math.abs(t[side+'_max']))
    }
    return o
  }
  const a=quantity(first), b=quantity(final), adjacent={}
  for(const key of Object.keys(a)) {
    const absolute=Math.abs(a[key]-b[key]),relative=b[key] ? absolute/Math.abs(b[key]) : null
    adjacent[key]={retained:a[key],expanded:b[key],absolute,relative_to_expanded:relative,
      within_two_percent:relative===null ? null : relative<=.02}
  }
  return {fixture:'H150, h=0.6 mm, fixed gap, free lower pole, outgoing 80 degrees',archive:plan.archive,
    publication:plan.originals.run.publication,endpoint:plan.endpoint,physical_x:plan.physical_x,travel:progress.d_sha256,
    physical_owner:terminal.operator,physical_frame:{coordinates:c.coordinates,allowed:c.allowed,A:c.pose_rows_sha256,
      W:c.shell_allowed_sha256,H0:frame.checks.joint_H0_sha256},initial_added_work_inf_Nmm:initial.added_allowed_residual,
    final,hand:terminal.hand,finger_vectors:terminal.finger_vectors,source_G3_4096:axis,
    common_source_4185_to_4197:adjacent,current_gradient_arrays:terminal.gradient_arrays,
    source_timing:time,stopped:{error:failure.error,stage:'G5 x 8192 independent source',source_partial_present:false,
      independent_face_grid:null,spectrum:null},
    scope:'Adjacent displacement-space changes use the common G5 x 4096 nodes. This independent 80 degree field is outside the chronological first-return prefix.'}
}

if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  const base=resolve(dirname(fileURLToPath(import.meta.url)),'..')
  const p=JSON.parse(readFileSync(process.argv[2] || resolve(base,'parameters/contact_H060_fixed_free_out80_4197_stationary_on_actual_4096_sources_4f20805d.json')))
  const docs={}
  for(const [name,s] of Object.entries(p.originals)) {
    const matches=b=>b?.length===s.bytes && createHash('sha256').update(b).digest('hex')===s.sha256
    let b
    try { b=readFileSync(resolve(base,s.path)) } catch (e) { if(e.code!=='ENOENT') throw e }
    if(!matches(b)) b=execFileSync('git',['-C',base,'show',s.publication+':./'+s.path],{maxBuffer:100000})
    if(!matches(b)) throw new Error('Different original '+s.path)
    docs[name]=JSON.parse(b)
  }
  process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n')
}
