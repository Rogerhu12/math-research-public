import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';

function receive(p, read) {
  const checked = (ok, message) => { if (!ok) throw Error(message); };
  const table = read('wall_and_sections.json');
  const id = read('identity.json');
  const frame = read('registered_chord_field.json');
  checked(id.contract === table.contract && id.request_sha256 === p.physical_request[1] &&
    table.angle_deg === 60 && table.K === 65 && table.M === 9 &&
    table.registration.independent_directions === 3736 && frame.same_physical_coordinate_bytes,
    'Different actual 60-degree material state or source');
  const sections = {};
  for (const [label, m] of Object.entries(table.measured)) {
    const states = {};
    for (const [rule, v] of Object.entries(m.by_rule)) {
      const pointer = table.sources[label + '-' + rule];
      const state = read('points/' + label + '/' + rule + '/progress.json');
      const coverage = pointer.coverage.full_section;
      checked(state.status === 'solved' && state.profile_contract === id.contract &&
        state.checkpoint_sha256 === pointer.sha256 && state.x_sha256 === v.x_sha256 &&
        v.state_sha256 === pointer.sha256 && v.h_mm === m.h_mm && v.C_mm === m.C_mm &&
        state.latest_observation.energy_J === v.source_observables.energy_J &&
        state.latest_observation.force_N === v.force_N && state.latest_observation.k_N_per_mm === v.k_N_per_mm &&
        coverage.completed_blocks === (rule === 'G3' ? 328 : 556) && v.fixed_section_positive,
        'Different measured fixed section ' + label + '/' + rule);
      states[rule] = {x_sha256:v.x_sha256, state:v.state, state_sha256:v.state_sha256, source_index:coverage,
        controls_mm:v.source_observables.actual_C_S_mm, fixed_section_min_eigen:v.minimum_fixed_eigenvalue,
        fixed_section_gradient_inf:v.section_g_inf, direct_force_N:v.force_N, relaxed_force_N:v.relaxed_force_N,
        linearized_force_uncertainty_N:v.linear_force_uncertainty_N, stiffness_N_per_mm:v.k_N_per_mm,
        observables:v.source_observables};
    }
    checked(m.same_x && m.actual_parent === table.predictions[label].actual_parent &&
      Math.sign(m.measured_force_interval_N[0]) === m.measured_reaction_sign &&
      Math.sign(m.measured_force_interval_N[1]) === m.measured_reaction_sign,
      'Different measured sign or parent');
    sections[label] = {C_mm:m.C_mm, h_mm:m.h_mm, parent:m.actual_parent, parent_C_mm:table.predictions[label].actual_parent_C_mm,
      parent_h_mm:table.predictions[label].actual_parent_h_mm, field_and_force:states, force_interval_N:m.measured_force_interval_N,
      force_sign:m.measured_reaction_sign, stiffness_interval_N_per_mm:m.measured_slope_interval_N_per_mm,
      response:m.G5_response, source_comparisons:m.physical_response,
      displacement_distances:[m.predictor_increment_norm,m.actual_increment_norm,m.predictor_correction_norm]};
  }
  const center = sections.same_amplitude.field_and_force.G5;
  checked(sections.adaptive_flank.parent === center.state_sha256 && sections.force_flank.parent === center.state_sha256 &&
    table.measured_barrier_J === null && table.critical_h_mm === null, 'Unregistered branch link or barrier');
  const old = {};
  for (const [key, value] of Object.entries(table.anchor))
    old[key] = {field:value.x_sha256, force_N:value.observation.relaxed_radial_force_N,
      response_N_per_mm:value.response.dr_dh_N_per_mm, measured_state:value.source_state_sha256};
  return {source:p.producer, source_commit:p.source_commit, manifest:p.manifest, artifact_bytes:p.artifact_bytes,
    producer_document_sha256:p.outputs['wall_and_sections.json'], physical_request:p.physical_request,
    h_mm:table.wall_selection.next_relaxed_h_mm, angle_deg:60, original_h_mm:table.original_h_mm,
    original_C_mm:table.original_C_mm, original_wall_response:old, coordinates:table.registration,
    physical_coefficients:3745, fixed_section_coordinates:3736, sections,
    directly_connected_opposite_sign_intervals_mm:table.opposite_sign_intervals_mm,
    lower_saddle_bracket_established:false, qualified_free_amplitude_root:null,
    measured_barrier_J:null, measured_fold_h_mm:null,
    scope:'At this positive wall each flank has the same measured negative-force parent. The increasing-amplitude flank has positive force. The lower sampled flank remains negative. The unresolved extra chord offset and target-phase accuracy remain registered separately.'};
}

const [base, plan, output] = process.argv.slice(2);
const p = JSON.parse(fs.readFileSync(path.join(base,plan)));
const result = receive(p, name => {
  const data = fs.readFileSync(path.join(base,p.case_path,'output',name));
  if (createHash('sha256').update(data).digest('hex') !== p.outputs[name]) throw Error('Changed source '+name);
  return JSON.parse(data);
});
fs.writeFileSync(output,JSON.stringify(result,null,2)+'\n');
