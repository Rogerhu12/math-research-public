import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,join} from 'node:path';
import {createHash} from 'node:crypto';

function receive(p, files) {
  const check = (ok, message) => { if (!ok) throw new Error(message); };
  const run = files['run.json'];
  const event = files['output/boundary_event.json'];
  const id = files['output/boundary_identity.json'];
  const eventSource = files['output/event_source.json'];
  const coords = event.corrected_field;
  function member(path, sha) {
    const recorded = run.outputs[path];
    check(recorded && recorded.sha256 === sha && recorded.bytes > 0, 'Different event member '+path);
    return {path, ...recorded};
  }
  check(Number(run.run_id) === p.run_id && Number(run.attempt) === p.attempt && run.case === p.case &&
    run.source_sha === p.source_commit && run.solver_step === 'success' &&
    run.script_sha256 === p.execution.entry_sha256 && run.job.script === p.execution.entry &&
    run.job.args[run.job.args.indexOf('--plan')+1] === p.execution.parameter &&
    run.job.args[run.job.args.indexOf('--plan-sha')+1] === p.execution.parameter_sha256,
    'Different original producer');
  for (const [path, m] of Object.entries(p.input_files)) {
    if (path !== 'run.json') check(member(path.slice(7),m.sha256).bytes === m.bytes, 'Changed member size');
  }
  check(event.h_mm === 0.1 && event.degree === 45 && event.body_size === 'H150' &&
    event.processing_complete && event.both_source_sections_positive &&
    event.constraint.target_mm === 0 && event.released_phase_constraint.target_mm === null &&
    event.full_and_retained_dimensions.join('/') === '3009/2985' &&
    event.event_contract === p.event_contract && event.old_path_contract === p.history_contract &&
    id.history_contract === p.history_contract && id.entry_sha256 === p.execution.entry_sha256 &&
    id.parameter_sha256 === p.execution.parameter_sha256 && id.h_mm === 0.1 &&
    coords.iteration === event.correction_steps && coords.x_sha256 === p.corrected_x_sha256 &&
    !event.exact_location_at_boundary_certified && !event.complete_history_advanced &&
    eventSource.source_field_from_same_thickness === true, 'Different measured boundary event');
  const parent = event.source_ancestry.accepted_previous;
  const stop = event.source_ancestry.stopped_point;
  check(parent.index === 8 && parent.degree === 40 && stop.x_sha256 === event.incoming_stopped_field.x_sha256 &&
    stop.signed_inputs[stop.prior] === parent.document_sha256, 'Missing measured incoming history parent');
  const levels = {};
  for (const [index, tag] of ['G3','G5'].entries()) {
    const src = event.source[tag], td = files['output/tangents/'+tag+'/tangent.json'];
    const blockCount = [328,556][index];
    check(src.face_pass && src.one_sided_KKT_pass && src.fixed.constraint_pose_pass &&
      src.phase_only.stationarity_pass && src.radial.phase_projected_KKT_inf <= src.phase_only.stationarity_gate &&
      Math.abs(src.radial.normalized_radial_derivative) <= src.phase_only.stationarity_gate &&
      src.gradient.x_sha256 === coords.x_sha256 && src.gradient.contract === event.event_contract &&
      td.x_sha256 === coords.x_sha256 && td.spectrum.binding.x_sha256 === coords.x_sha256 &&
      td.complete && td.spectrum.all_modes && td.dimension === 3002 && td.inertia_class === 'positive' &&
      td.negative_count === 0 && td.unresolved_count === 0 && td.lowest_specific.margin_resolved &&
      td.section === 'fixed_S_free_C_linear_span' && td.assembly.source_blocks === blockCount &&
      td.source_blocks.full_section.completed_blocks === blockCount && td.rule.nt === 128 &&
      td.rule.order === Number(tag[1]) && td.lambda_min === event.tangents[tag].lambda_min &&
      JSON.stringify(td.rule) === JSON.stringify(id.rules[index]), 'Different gradient, control or tangent '+tag);
    const f = src.fixed;
    levels[tag] = {C_mm:f.C_mm,S_mm:f.S_mm,minimum_area_ratio:f.min_area_ratio,pose_error:f.pose_error,
      total_J:f.total_J,membrane_J:f.membrane_J,bending_J:f.bending_J,mid_peak:f.quadrature_mid_abs,
      exterior_peak:f.quadrature_exterior_abs,interior_peak:f.quadrature_interior_abs,
      surface_peak:f.maximum_surface_abs,torque_Nm:f.torque_Nm,phase_S_reaction_N:src.phase_only.S_constraint_reaction_N,
      fixed_pose_and_CS_projected_inf:f.projected_inf,fixed_pose_and_CS_projected_l2:f.projected_l2,
      radial:src.radial,gradient:{...member(src.gradient.member,src.gradient.npz_sha256),
        payload_sha256:src.gradient.g_payload_sha256},tangent:{source:member(event.tangents[tag].document,event.tangents[tag].sha256),
        fixed_S_dimension:td.dimension,source_blocks:blockCount,lambda_min:td.lambda_min,
        lowest_eigenpair_relative_residual:td.lowest_specific.lowest_eigenpair_relative_residual,
        HVP_relative:td.assembly.local_HVP_relative_max,unresolved_count:td.unresolved_count,
        negative_count:td.negative_count,measured_released_C:td.released_C}};
  }
  const checks = {};
  for (const [key, table] of Object.entries({fixed:event.source_quadrature_fixed,phase:event.source_quadrature_phase})) {
    check(table.each_physical_face_2pct.quadrature_exterior_abs && table.each_physical_face_2pct.quadrature_interior_abs &&
      table.energy_force_amplitude_2pct && table.membrane_and_cross_surface_peak_2pct &&
      Object.values(table.all_observables).every(v=>v.passes_fine_2pct), 'Source rules disagree on a registered observable');
    checks[key] = Object.fromEntries(Object.entries(table.all_observables).map(([k,v])=>[k,v.relative_to_abs_fine]));
  }
  return {schema:'q151-H010-outgoing45-measured-boundary-receipt-v1',source:{run:p.run_id,job:p.job_id,case:p.case,
    source_commit:p.source_commit,public_results_commit:p.public_results_commit,artifact:p.artifact,
    run_document:p.input_files['run.json'],event_document:p.input_files['output/boundary_event.json']},
    thickness_mm:0.1,angle_deg:45,body:'H150',original_material_dictionary:'canonical_F5',original_ring_q:event.material_ring_q,
    accepted_40_degree_parent:parent,incoming_stopped_45_degree_field:event.incoming_stopped_field,
    corrected_field:{...member(coords.member,coords.npz_sha256),x_sha256:coords.x_sha256,iteration:coords.iteration},
    original_witness:member(event.corrected_witness.file,event.corrected_witness.sha256),
    history_contract:p.history_contract,event_contract:p.event_contract,source_levels:levels,
    phase_and_fixed_CS_G3_to_G5_relative_to_G5:checks,
    interpretation:'A stable near-zero neighborhood at the original finite angular and displacement resolution. The fitted radial force after relaxing the face is smaller than the numerical force allowance.',
    exact_zero_amplitude_certified:false,later_history_points_inferred:0,new_shell_integrations:0};
}

const [baseArg, planArg, outputArg] = process.argv.slice(2);
if (!baseArg || !planArg) throw new Error('Usage: node receiver.mjs TOPIC_ROOT REGISTERED_PLAN [OUTPUT]');
const base=resolve(baseArg), plan=JSON.parse(readFileSync(resolve(base,planArg),'utf8')), docs={};
for (const [path, row] of Object.entries(plan.input_files)) {
  const raw=readFileSync(join(base,plan.input_root,path));
  if(raw.length!==row.bytes || createHash('sha256').update(raw).digest('hex')!==row.sha256)
    throw new Error('Changed hash-registered input '+path);
  docs[path]=JSON.parse(raw);
}
writeFileSync(resolve(base,outputArg||plan.output),JSON.stringify(receive(plan,docs),null,2)+'\n');
