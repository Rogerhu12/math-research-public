import {createHash} from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

function receive(plan, read) {
  const require = (condition, message) => { if (!condition) throw new Error(message); };
  const docs = Object.fromEntries(Object.entries(plan.inputs).map(([key, spec]) => [key, read(spec)]));
  const {run, comparison, event, identity, origin, execution, progress, coarse, incoming} = docs;
  const sameField = (a, b) => a.x_sha256 === b.x_sha256 && a.npz_sha256 === b.npz_sha256 && a.iteration === b.iteration;
  const producer = plan.producer;
  require(Number(run.run_id) === producer.run_id && Number(run.attempt) === producer.attempt &&
    run.case === producer.case && run.source_sha === producer.source_revision &&
    run.script_sha256 === producer.script_sha256 && run.solver_step === 'success', 'Producer');
  for (const key of ['comparison','event','identity','origin','execution','progress']) {
    const spec = plan.inputs[key];
    const member = spec.path.split('/output/')[1];
    require(run.outputs[member].sha256 === spec.sha256 && run.outputs[member].bytes === spec.bytes, member);
  }
  const prior = event.source_ancestry;
  const fixed = event.corrected_field;
  require(event.body_size === 'D150' && event.h_mm === 0.6 && event.degree === 45 &&
    coarse.body_size === event.body_size && coarse.h_mm === event.h_mm && coarse.degree === event.degree, 'Control');
  require(incoming.accepted_42p5.source_stationarity_both && !incoming.stopped_45.source_stationarity_both &&
    sameField(incoming.accepted_42p5.actual_previous_parent.field, prior.registered_40.field) &&
    incoming.accepted_42p5.actual_previous_parent.node_contract === prior.registered_40.node_contract &&
    sameField(incoming.accepted_42p5.field, comparison.accepted_42p5.field) &&
    comparison.accepted_42p5.node_contract === incoming.accepted_42p5.node_contract &&
    sameField(comparison.accepted_42p5.field, prior.accepted_previous.field) &&
    sameField(prior.accepted_previous.field, identity.actual_parent.field) &&
    sameField(incoming.stopped_45.field, event.incoming_stopped_field) &&
    sameField(incoming.stopped_45.field, comparison.fine_45_stopped_input) &&
    sameField(incoming.stopped_45.field, identity.fine_stopped_field), 'Actual D150 parent sequence');
  require(sameField(fixed, comparison.fine_field) && sameField(fixed, progress.field) &&
    sameField(coarse.corrected_field, comparison.coarse_field) && fixed.x_sha256 !== coarse.corrected_field.x_sha256 &&
    comparison.reference.document_sha256 === plan.inputs.coarse.sha256 &&
    comparison.reference.event_contract === coarse.event_contract &&
    identity.entry_sha256 === run.script_sha256 && identity.window === incoming.accepted_42p5.contract &&
    identity.target_reference_contract === execution.same_target_reference &&
    origin.identity.target_reference_contract === identity.target_reference_contract, 'Field and model identity');
  const archive = run.outputs[fixed.member];
  require(archive.sha256 === fixed.npz_sha256 && archive.npy_raw_payload_sha256['x.npy'] === fixed.x_sha256 &&
    run.outputs[event.corrected_witness.file].sha256 === event.corrected_witness.sha256 &&
    event.corrected_witness.x_sha256 === fixed.x_sha256, 'Accepted field and witness');
  require(event.prior_iterate_used_without_seed_projection && !comparison.reference_field_used_as_seed &&
    comparison.additional_local_spectrum_computed === false && comparison.coarse_spectrum_assigned_to_new_field === false &&
    event.local_phase_stability_spectrum_computed === false && !Object.keys(event.tangents).length &&
    execution.deformed_hessians_used_for_complete_spectra === 0 && event.complete_history_advanced === false, 'Local scope');
  const keys = ['C_mm','S_constraint_reaction_N','bending_J','maximum_surface_abs','membrane_J',
    'quadrature_exterior_abs','quadrature_interior_abs','quadrature_mid_abs','torque_Nm','total_J'];
  function compare(left, right, source) {
    require(Object.keys(source).length === keys.length, 'Original observable set');
    return Object.fromEntries(keys.map(key => {
      const row = source[key], a = left[key], b = right[key];
      const delta = b - a, absolute = Math.abs(delta), relative = b === 0 ? null : absolute / Math.abs(b);
      require(Number.isFinite(a) && Number.isFinite(b) && row.coarse === a && row.fine === b &&
        row.absolute_difference === absolute && row.relative_to_abs_fine === relative &&
        row.passes_fine_2pct === (relative === null ? absolute === 0 : relative <= 0.02), key);
      return [key, {coarse:a, fine:b, signed_difference:delta, absolute_difference:absolute,
        relative_to_abs_fine:relative, passes_fine_2pct:row.passes_fine_2pct}];
    }));
  }
  const gradients = {};
  const step = {};
  for (const label of ['G3','G5']) {
    const s = event.source[label], g = s.gradient, z = run.outputs[g.member];
    require(s.face_pass && s.one_sided_KKT_pass && s.fixed.stationarity_pass && s.phase_only.stationarity_pass &&
      s.radial.phase_projected_KKT_inf === s.phase_only.projected_inf &&
      s.phase_only.projected_inf <= s.phase_only.stationarity_gate && s.phase_only.constraint_pose_pass &&
      g.x_sha256 === fixed.x_sha256 && z.sha256 === g.npz_sha256 &&
      z.npy_raw_payload_sha256['g.npy'] === g.g_payload_sha256, label + ' gradient');
    gradients[label] = {gradient:g, fixed_projected_inf:s.fixed.projected_inf, phase_projected_inf:s.phase_only.projected_inf,
      stationarity_gate:s.phase_only.stationarity_gate, inward_unit_radial_work:s.radial.normalized_radial_derivative,
      active_C_nonnegative:s.phase_only.active_C_nonnegative, phase_reaction_N:s.phase_only.S_constraint_reaction_N};
    step[label] = compare(coarse.source[label].phase_only, s.phase_only,
      comparison.original_increment_comparison[label].all_observables);
  }
  const quadrature = compare(event.source.G3.phase_only, event.source.G5.phase_only, comparison.fine_source_quadrature.all_observables);
  const dimensions = Object.fromEntries(['G3','G5'].map(label => [label,{
    dimension:coarse.tangents[label].dimension, lambda_min:coarse.tangents[label].lambda_min,
    classification:coarse.tangents[label].classification}]));
  return {producer, input_registry:plan.inputs, shell:event.body_size, h_mm:event.h_mm, angle_deg:event.degree,
    steps_deg:{coarse:5, fine:2.5}, physical_model:identity.physical_coarse_contract, target_reference:identity.target_reference_contract,
    parents:{outgoing_40:prior.registered_40.field, accepted_42p5:comparison.accepted_42p5, stopped_fine_45:event.incoming_stopped_field,
      fine_producer:prior.stopped_point.producer, coarse_producer:comparison.reference.producer}, fine_field:fixed,
    coarse_field:coarse.corrected_field, correction_steps:event.correction_steps, coefficients_and_retained:event.full_and_retained_dimensions,
    gradients, material_area_weighted_rms_mm:comparison.native_material_area_weighted_rms_mm,
    registered_rms_mm:comparison.native_rigid_registered_rms_mm, proper_alignment_determinant:comparison.proper_alignment_determinant,
    fine_G3_vs_G5:quadrature, coarse_vs_fine_step:step, coarse_spectrum_only:dimensions,
    fine_spectrum_computed:false, coarse_spectrum_assigned_to_fine:false, local_comparison_advanced_tail:false};
}

const project = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const plan = JSON.parse(fs.readFileSync(path.join(project, 'parameters/receive_D150_measured_fine45_vs_coarse45_4f20805d.json'), 'utf8'));
const result = receive(plan, (spec) => {
  const buffer = fs.readFileSync(path.join(project, spec.path));
  if (buffer.length !== spec.bytes || createHash('sha256').update(buffer).digest('hex') !== spec.sha256) {
    throw new Error('Input changed: ' + spec.path);
  }
  return JSON.parse(buffer.toString('utf8'));
});
const output = process.argv[2] || path.join(project, plan.output);
fs.writeFileSync(output, JSON.stringify(result, null, 2) + '\n');
