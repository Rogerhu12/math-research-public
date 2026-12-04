import fs from 'node:fs'
import path from 'node:path'
import crypto from 'node:crypto'
import {fileURLToPath} from 'node:url'

const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..')
const [registration,output,csvOutput]=process.argv.slice(2)
if(!registration||!output||!csvOutput)throw Error('Expected registration, JSON output and CSV output')
const reg=JSON.parse(fs.readFileSync(registration,'utf8'))
const hash=b=>crypto.createHash('sha256').update(b).digest('hex')
const check=(ok,message)=>{if(!ok)throw Error(message)}
function load(relative,sha) {
  const file=path.resolve(base,path.dirname(reg.receipt_path),relative)
  const bytes=fs.readFileSync(file)
  check(hash(bytes)===sha,'Different source bytes '+relative)
  return JSON.parse(bytes.toString('utf8'))
}
const run=load('run.json',reg.receipt_sha256)
check(run.run_id===String(reg.run)&&run.attempt==='1'&&run.case===reg.case&&
      run.source_sha===reg.source_sha&&run.script_sha256===reg.producer_sha256,
      'Different original measured nine-field producer')
const member=name=>load('output/'+name,run.outputs[name].sha256)
const summary=member('phase_source_summary.json'),frames=member('frames.json')
check(run.outputs['phase_source_summary.json'].sha256===reg.summary_sha256&&
      run.outputs['frames.json'].sha256===reg.frame_sha256&&
      run.outputs['source_material_tiles.npz'].sha256===reg.gradient_bank_sha256&&
      summary.plan_sha256===reg.original_plan_sha256&&summary.producer_sha256===reg.producer_sha256&&
      summary.thickness_mm===.2&&frames.owner.plan===summary.plan_sha256&&
      summary.normalized_source_check.passed&&frames.source_check.passed&&
      summary.common_source.fields===9&&summary.common_source.rule==='g5t512'&&
      frames.native.physical_coordinates===639&&summary.phase_source.added.length===12,
      'Different natural coordinates, shared source quadrature or actual material columns')
const stationary=v=>v.proper_pose===true&&v.constraint_residual<1e-7&&v.projected_inf<=2e-5
const physical=v=>({
  source_rule:v.source_rule,operator_identity:v.operator_identity,
  x_sha256:v.x_sha256,finger_position_sha256:v.d_sha256,
  opening_reactions_N:v.finger_N,finger_travel_mm:v.finger_travel_mm,
  signed_cosine_ratio:v.C_over_C0,harmonic_amplitude_ratio:v.amplitude_ratio,
  projected_C_mm:v.projected_C_mm,projected_S_mm:v.projected_S_mm,
  upper_drive_torque_Nm:v.upper_drive_torque_Nm,lower_drive_torque_Nm:v.lower_drive_torque_Nm,
  total_drive_torque_Nm:v.drive_torque_Nm,
  membrane_J:v.membrane_J,bending_J:v.bending_J,shell_J:v.shell_J,
  contact_J:v.contact_J,spring_J:v.finger_J,total_potential_J:v.total_potential_J,
  quadrature_strain_extrema:v.quadrature_strain_extrema,
  full_projected_inf:v.projected_inf,full_projected_l2:v.projected_l2,
  proper_pose:v.proper_pose,constraint_residual:v.constraint_residual,
  stationary_in_this_source_and_coordinate_space:stationary(v)
})
const rows=[]
for(const [name,s] of Object.entries(summary.fields).sort(([a],[b])=>a.localeCompare(b))) {
  const initialName='fields/'+name+'/initial.json',a=member(initialName)
  const o=a.native_original,r=a.source_same_original_chart,e=a.source_enriched
  const added=Math.max(...a.added_orthogonalized_coordinates.map(Math.abs))
  check(s.initial_sha256===run.outputs[initialName].sha256&&s.origin_sha256===o.control_sha256&&
        s.x===o.x_sha256&&s.d===o.d_sha256&&r.x_sha256===s.x&&r.d_sha256===s.d&&e.d_sha256===s.d&&
        a.original_full_allowed+12===a.expanded_full_allowed&&
        a.added_orthogonalized_coordinates.length===12&&
        added===a.added_orthogonalized_phase_inf&&added===s.added_phase_inf&&
        r.projected_inf===s.original_source_inf&&e.projected_inf===s.complete_expanded_source_inf&&
        a.original_source_stationary===stationary(r)&&a.expanded_source_stationary===stationary(e)&&
        JSON.stringify(a.physical_phase_sources)===JSON.stringify(summary.phase_source.added)&&
        [1,2].includes(o.turn)&&r.source_rule==='g5t512'&&e.source_rule==='g5t512',
        'Different actual original or expanded field '+name)
  for(const v of [r,e]) {
    check(Math.abs(v.shell_J-v.membrane_J-v.bending_J)<1e-12&&
          Math.abs(v.total_potential_J-v.shell_J-v.contact_J-v.finger_J)<1e-12,
          'Different energy accounting '+name)
  }
  const row={field:name,fixture:o.fixture,turn:o.turn,index:o.index,direction:o.direction,
    theta_deg:o.theta_deg,roles:o.roles,original_signed_state:o,
    initial_document:initialName,initial_sha256:run.outputs[initialName].sha256,
    retained_allowed_dimension:a.original_full_allowed,expanded_allowed_dimension:a.expanded_full_allowed,
    added_component_basis:a.added_coordinates_basis,
    added_material_components:a.added_orthogonalized_coordinates,max_added_material_work:added,
    retained_source:physical(r),expanded_source:physical(e)}
  const progressName='fields/'+name+'/progress.json'
  if(run.outputs[progressName]) {
    const p=member(progressName),v=p.observed,stateName='fields/'+name+'/'+p.file
    check(p.origin.control_sha256===o.control_sha256&&p.model_contract.turn===o.turn&&
          p.model_contract.index===o.index&&p.model_contract.source_x===o.x_sha256&&
          p.model_contract.source_d===o.d_sha256&&p.model_contract.producer===reg.producer_sha256&&
          v.x_sha256===p.x_sha256&&v.d_sha256===p.d_sha256&&
          run.outputs[stateName].sha256===p.state_sha256&&
          run.outputs[stateName].npy_raw_payload_sha256['x.npy']===p.x_sha256&&
          run.outputs[stateName].npy_raw_payload_sha256['d.npy']===p.d_sha256,
          'Different latest actual accepted iterate '+name)
    row.latest_actual_iterate={progress_document:progressName,progress_sha256:run.outputs[progressName].sha256,
      state_member:stateName,state_sha256:p.state_sha256,previous_state_sha256:p.previous,
      original_control_contract:p.model_contract,observed:physical(v),
      equilibrium_classification:stationary(v)?'stationary_in_current_source_only':'not_stationary'}
  }
  rows.push(row)
}
check(rows.length===9,'Nine actual fields were not all received')
const pairs=[]
for(const [fixture,s] of Object.entries(summary.two_turn_same_control)) {
  const first=rows.find(r=>r.fixture===fixture&&r.turn===1&&r.index===s.index)
  const second=rows.find(r=>r.fixture===fixture&&r.turn===2&&r.index===s.index)
  check(first&&second&&first.original_signed_state.x_sha256===s.first_x&&
        second.original_signed_state.x_sha256===s.second_x&&
        first.original_signed_state.d_sha256===s.first_d&&second.original_signed_state.d_sha256===s.second_d&&
        first.theta_deg===second.theta_deg&&first.direction===second.direction&&
        second.original_signed_state.same_index_world_material_RMS_mm===s.measured_world_position_RMS_mm,
        'Different first and second turns or hand control')
  const deltaE=second.expanded_source.total_potential_J-first.expanded_source.total_potential_J
  const deltaT=second.expanded_source.total_drive_torque_Nm-first.expanded_source.total_drive_torque_Nm
  check(Math.abs(deltaE-s.second_minus_first_energy_J)<1e-12&&
        Math.abs(deltaT-s.second_minus_first_torque_Nm)<1e-12&&
        s.two_g5_projected_inf[0]===first.expanded_source.full_projected_inf&&
        s.two_g5_projected_inf[1]===second.expanded_source.full_projected_inf,
        'Different measured same-control turn comparison')
  pairs.push({fixture,...s,actual_enriched_second_minus_first_energy_J:deltaE,
    actual_enriched_second_minus_first_total_torque_Nm:deltaT,
    first_stationary:first.expanded_source.stationary_in_this_source_and_coordinate_space,
    second_stationary:second.expanded_source.stationary_in_this_source_and_coordinate_space,
    converged_hysteresis_or_repeatability_established:false})
}
const result={schema:'q151-H020-nine-actual-two-turn-sync-source-fields-v1',
  source:{...reg,solver_step:run.solver_step},common_source:summary.common_source,
  natural_source_frame:{physical_coefficients:frames.native.physical_coordinates,
    natural_H0_sha256:frames.files.H0.raw_sha256,A_sha256:frames.files.A_sync.raw_sha256,
    W_sha256:frames.files.W_sync.raw_sha256,normalized_source_check:summary.normalized_source_check},
  fields:rows,same_control_turn_comparisons:pairs,
  next_actual_parents:Object.fromEntries(['h020-fixed-sync-54','h020-compliant-sync-13'].map(name=>{
    const r=rows.find(v=>v.field===name)
    return [name,r.latest_actual_iterate??{initial_document:r.initial_document,initial_sha256:r.initial_sha256,
      original_control:r.original_signed_state,expanded_source:r.expanded_source,
      shared_gradient_bank_sha256:reg.gradient_bank_sha256,shared_gradient_field_name:name}]
  })),
  numerical_stop:run.outputs['failure_small.json']?{sha256:run.outputs['failure_small.json'].sha256,
    error:member('failure_small.json').error,message:member('failure_small.json').message}:null,
  retained_stationary_count:rows.filter(r=>r.retained_source.stationary_in_this_source_and_coordinate_space).length,
  expanded_stationary_count:rows.filter(r=>r.expanded_source.stationary_in_this_source_and_coordinate_space).length,
  added_material_direction_count:12,stationarity_gate:2e-5,adjacent_quantity_relative_gate:.02,
  new_equilibria_or_tangents_computed_by_this_receiver:0,
  converged_complete_hand_cycle:false,converged_two_turn_hysteresis:false,
  scope:'Original and expanded residuals are measurements on each same stored shell and finger state. The two-turn shape and energy differences do not establish hysteresis because neither of their source equilibria is stationary. The stored fixed-hand descent iterate is a continuation input, not an equilibrium.'}
fs.writeFileSync(output,JSON.stringify(result,null,2)+'\n')
const columns=['field','fixture','turn','index','theta_deg','old_allowed','expanded_allowed','retained_G5_inf',
  'expanded_G5_inf','added_material_inf','opening_finger_1_N','opening_finger_2_N','upper_torque_Nm',
  'lower_torque_Nm','total_torque_Nm','membrane_J','bending_J','total_potential_J','harmonic_amplitude_ratio',
  'retained_stationary','expanded_stationary','source_sha256']
const csv=[columns.join(',')]
for(const r of rows) {
  const a=r.expanded_source
  csv.push([r.field,r.fixture,r.turn,r.index,r.theta_deg,r.retained_allowed_dimension,r.expanded_allowed_dimension,
    r.retained_source.full_projected_inf,a.full_projected_inf,r.max_added_material_work,...a.opening_reactions_N,
    a.upper_drive_torque_Nm,a.lower_drive_torque_Nm,a.total_drive_torque_Nm,a.membrane_J,a.bending_J,
    a.total_potential_J,a.harmonic_amplitude_ratio,r.retained_source.stationary_in_this_source_and_coordinate_space,
    a.stationary_in_this_source_and_coordinate_space,r.initial_sha256].join(','))
}
fs.writeFileSync(csvOutput,csv.join('\n')+'\n')
