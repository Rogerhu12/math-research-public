import fs from 'node:fs'
import path from 'node:path'
import crypto from 'node:crypto'
import {fileURLToPath} from 'node:url'
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..')
function reduce(registrations, load) {
  const results = []
  const sources = [...new Map(registrations.map(r => [r.actual_source.case, r.actual_source])).values()]
  for (const q of sources) {
    const run = load(q, 'run.json', q.receipt_sha256)
    const member = name => load(q, 'output/' + name, run.outputs[name].sha256)
    const summary = member('phase_source_summary.json')
    const fail = member('failure_small.json')
    if (run.solver_step !== 'failure' || fail.error !== 'TimeoutError' || summary.stage !== 'all source and phase directions measured') throw Error('Unexpected producer stage')
    const rows = []
    for (const name of Object.keys(summary.fields).sort()) {
      const key = 'fields/' + name + '/'
      const original = member(key + 'initial.json')
      const prior = original.source_same_original_chart
      const enriched = original.source_enriched
      const selector = original.native_original
      if (summary.fields[name].initial_sha256 !== run.outputs[key + 'initial.json'].sha256 ||
          selector.x_sha256 !== summary.fields[name].x || enriched.operator_identity == null) throw Error('Different measured field')
      const row = {name, index: selector.index, theta_deg: selector.theta_deg, direction: selector.direction, roles: selector.roles,
        native_x_sha256: selector.x_sha256, native_d_sha256: selector.d_sha256,
        direct_chart_x_sha256: enriched.x_sha256, control_signature: selector.control_sha256,
        old_allowed: original.original_full_allowed, expanded_allowed: original.expanded_full_allowed,
        original_G5_inf: prior.projected_inf, added_twelve_inf: original.added_orthogonalized_phase_inf,
        expanded_G5_inf: enriched.projected_inf, original_G5_stationary: original.original_source_stationary,
        expanded_G5_stationary: original.expanded_source_stationary, measured_at_original_x: fields(enriched), initial_source: key + 'initial.json',
        initial_sha256: run.outputs[key + 'initial.json'].sha256}
      if (run.outputs[key + 'progress.json']) {
        const p = member(key + 'progress.json')
        if (p.origin.control_sha256 !== selector.control_sha256 || p.observed.operator_identity !== enriched.operator_identity ||
            p.state_sha256 !== run.outputs[key + p.file].sha256 || p.x_sha256 !== p.observed.x_sha256 || p.d_sha256 !== p.observed.d_sha256) throw Error('Changed accepted iterate')
        row.last_actual = {progress_sha256: run.outputs[key + 'progress.json'].sha256, member: key+p.file, state_sha256:p.state_sha256,
          x_sha256:p.x_sha256,d_sha256:p.d_sha256,projected_inf:p.observed.projected_inf,projected_l2:p.observed.projected_l2,
          constrained_pose:p.observed.proper_pose,normalized_control_error:p.observed.constraint_residual,
          stationary:p.observed.proper_pose && p.observed.constraint_residual<1e-7 && p.observed.projected_inf<=2e-5, ...fields(p.observed)}
      }
      rows.push(row)
    }
    results.push({run:q.run,case:q.case,source_sha:q.source_sha,job_id:q.job_id,receipt:q.receipt_path,receipt_sha256:q.receipt_sha256,
       registered_artifact:{id:q.artifact_id,bytes:q.zip_bytes,sha256:q.zip_sha256},signed_shared_material_sha256:q.tiles_sha256,
       signed_frames_sha256:q.frames_sha256,shared_source:summary.common_source,normalized_direct_source_check:summary.normalized_source_check.passed,
       elapsed_budget:fail.message,fields:rows})
  }
  return {schema:'q151-received-nine-actual-first-cycle-extended-material-source-fields-v1',
    source_rule:'G5 on the 855 original shoulder intervals and the registered cap panels with 512 angular nodes',
    held_model:'Original K12/M8/F15 plus twelve registered direct material phase directions; retain each true fixed or compliant, free or synchronous hand.',
    source_stationarity:2e-5, cases:results,
    scope:'Official small text members and parent manifests are verified here. The source jobs retained nine direct-chart reads and two accepted G5 intermediate fields. A nonstationary intermediate field supplies a continuation seed. Independent mesh, peak, stability and entire-cycle conclusions require their own actual returned physical results.'}
}
function fields(v) {
  return {opening_reactions_N:v.finger_N,independent_spring_travel_mm:v.finger_travel_mm,projected_cosine_ratio:v.C_over_C0,
    harmonic_amplitude_ratio:v.amplitude_ratio,upper_drive_torque_Nm:v.upper_drive_torque_Nm,lower_drive_torque_Nm:v.lower_drive_torque_Nm,
    total_drive_torque_Nm:v.drive_torque_Nm,membrane_J:v.membrane_J,bending_J:v.bending_J,
    shell_J:v.shell_J,contact_J:v.contact_J,spring_J:v.finger_J,total_potential_J:v.total_potential_J}
}
const [output,...plans]=process.argv.slice(2)
if (!output || plans.length!==3) throw Error('Expected destination and all three registered continuation plans')
const obj=reduce(plans.map(p=>JSON.parse(fs.readFileSync(p,'utf8'))),(q,rel,want)=>{
  const file=rel==='run.json'?path.resolve(base,q.receipt_path):path.resolve(base,path.dirname(q.receipt_path),rel)
  const bytes=fs.readFileSync(file)
  if(crypto.createHash('sha256').update(bytes).digest('hex')!==want) throw Error('Different official member '+file)
  return JSON.parse(bytes.toString('utf8'))
})
fs.writeFileSync(output,JSON.stringify(obj,null,2)+'\n')
