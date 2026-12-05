import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function collect(p, read) {
  function check(test, message) { if (!test) throw Error(message); }
  const f = p.files;
  const manifest = read(f.manifest), registration = read(f.original_registration);
  const chord = read(f.chord), low = read(f.low), half = read(f.half);
  const previous = read(f.earlier_half), previousInputs = read(f.earlier_parameters);
  check(Number(manifest.run_id) === p.readback_run && manifest.solver_step === 'success' &&
    manifest.job.args.includes(p.inputs[f.original_registration]), 'Readback source or registration mismatch');
  for (const file of [f.chord, f.low, f.half]) {
    const member = file.slice(file.lastIndexOf('/output/') + 8);
    const registered = manifest.outputs[member];
    check(registered?.sha256 === p.inputs[file] && registered.bytes === p.input_bytes[file], 'Readback member mismatch: ' + member);
  }
  const metrics = ['C_mm','torque_Nm','membrane_J','bending_J','total_J','quadrature_mid_abs',
    'quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  function chordTable(table) {
    return Object.fromEntries(metrics.map(k => {
      const v = table[k];
      return [k, { previous: v.first, current: v.second, absolute_difference: v.abs_difference,
        relative_to_current_percent: v.relative_to_second === null ? null : 100 * v.relative_to_second,
        passes_2pct: v.passes_2pct }];
    }));
  }
  check(chord.h_mm === .1 && chord.degree === 5 && chord.field.iteration === 225 &&
    chord.allowed === 3003 && chord.both_sources_stationary &&
    chord.source.G3.stationarity_pass && chord.source.G5_256.stationarity_pass &&
    chord.field_iterations_added === 0 && chord.material_source_blocks_integrated === 0, 'Chord field mismatch');
  check(low.h_mm === .1 && low.degree === 30 && low.state.iteration === 95 &&
    low.numeric_checkpoint.same_as_current_field && low.numeric_checkpoint.has_BFGS_inverse &&
    low.G3.projected_inf > low.G3.stationarity_gate && low.G3_valid === false &&
    Object.keys(low.sources).length === 0, 'Low-field current checkpoint mismatch');
  check(half.previous_actual_receipt[0] === f.earlier_parameters &&
    half.previous_actual_receipt[1] === p.inputs[f.earlier_parameters] &&
    half.physical_plan_sha256 === previousInputs.physical_plan_sha256 &&
    half.contract === previous.physical_contract && half.contract === previousInputs.contract &&
    half.all_five_stationary && Object.keys(half.pending_fields).length === 0 && !half.full_deformed_spectrum &&
    half.additional_source_integrations === 0, 'Half-field physical contract mismatch');
  const fields = [];
  function add(degree, target, x, norms, src, mat) {
    check(norms.G3 <= 2e-5 && norms.G5 <= 2e-5 && target === 4.488711102974449 &&
      Object.keys(src).length === 12 && Object.keys(mat).length === 12, 'Incomplete half field at ' + degree);
    const compared = {};
    for (const k of Object.keys(src)) {
      const s = src[k], m = mat[k];
      check(s.second === m.second && s.passes_2pct === true &&
        m.abs_difference === Math.abs(m.first - m.second), 'Split physical response at ' + degree + '/' + k);
      compared[k] = { measured_G5: m.second, source_absolute_difference: s.abs_difference,
        source_relative_to_G5_percent: s.relative_to_second === null ? null : 100 * s.relative_to_second,
        earlier_material_G5: m.first, material_absolute_difference: m.abs_difference,
        material_relative_to_G5_percent: m.relative_to_second === null ? null : 100 * m.relative_to_second,
        material_passes_2pct: m.passes_2pct };
    }
    fields.push({ degree, target_C_mm: target, x_sha256: x, projected_inf: norms, responses: compared });
  }
  for (const v of previous.fields) {
    const name = 'H150_h020-a' + v.degree + '-i12';
    check(half.inherited[name] === previousInputs.files['fields/a' + v.degree + '/result.json'].sha256,
      'Inherited original field mismatch at ' + v.degree);
    add(v.degree, v.target_mm, v.x_sha256, {G3:v.sources.G3.projected_inf,G5:v.sources.G5.projected_inf},
      v.source_pair, v.original_to_current_G5);
  }
  for (const v of Object.values(half.new_fields)) {
    check(v.source_stationarity === true && v.source.G3.allowed && v.source.G5.allowed, 'New field was not accepted');
    add(v.target.degree, v.target.target_mm, v.field.x_sha256,
      {G3:v.source.G3.projections.projected_inf,G5:v.source.G5.projections.projected_inf},
      v.source_comparison, v.material_comparison);
  }
  fields.sort((x,y) => x.degree - y.degree);
  check(fields.map(v => v.degree).join(',') === '0,30,45,60,90','Angular states mismatch');
  return {
    schema: 'Q151 measured H150 readbacks at 0.1 and 0.2 mm',
    publication: p.publication, source_run: p.readback_run,
    H010_first5: { physical_coordinates: chord.physical_dimension, allowed: chord.allowed,
      original_construction: chord.original_producer, archived_readback: registration.completed_readback,
      field: chord.field, independent_W2: chord.original_W2, old_canonical: chord.parent,
      C_control: chord.C_control, S_control_mm: chord.S_control_mm,
      projected_inf:{G3:chord.source.G3.projected_inf,G5:chord.source.G5_256.projected_inf},
      G5:fieldObservables(chord.source.G5_256),
      source_G3_vs_G5:chordTable(chord.source_G3_128_to_G5_256),
      independent_W2_to_added_chord:chordTable(chord.independent_W2_to_corrected_common_G5),
      old_canonical_to_added_chord:chordTable(chord.old_canonical_to_corrected_common_G5),
      full_union_of_endpoint_spaces_assessed:chord.complete_join_of_both_endpoint_bases_assessed,
      deformed_stability_assessed:chord.deformed_stability_assessed },
    H010_low30: { archive_id:low.archive_id, archive_sha256:low.archive_sha256, state:low.state,
      allowed:low.allowed_C_free_S_fixed, physical_coordinates:low.finite_coordinates,
      G3_trial:fieldObservables(low.G3), projected_inf:low.G3.projected_inf, threshold:low.G3.stationarity_gate,
      accepted_G3:low.G3_valid, original_final_source_comparison:low.status, final_G5:null,
      numeric_checkpoint:{sha256:low.numeric_checkpoint.sha256,gradient:low.numeric_checkpoint.gradient_sha256,
        inverse:low.numeric_checkpoint.inverse_sha256},deformed_stability_assessed:low.deformed_stability_spectrum_computed },
    H020_half: { archive_id:half.archive_id, archive_sha256:half.archive_sha256,
      physical_plan_sha256:half.physical_plan_sha256, physical_contract:half.contract,
      physical_coordinates:previous.physical_dimension, fixed_C_S_directions:previous.fixed_amplitude_directions,
      measured_fields:fields, full_deformed_spectrum:half.full_deformed_spectrum,
      scope:'G3/G5 compare the same stationary field. Material-space changes compare two separately relaxed fields at each control. Absolute differences are retained for near-zero signed reactions, transverse control, and torque.' }
  };
  function fieldObservables(field) {
    return Object.fromEntries([...metrics,'C_over_C0','S_mm','S_constraint_reaction_N'].map(k => [k,field[k]]));
  }
}

const [base, planPath, out] = process.argv.slice(2);
const registration = JSON.parse(fs.readFileSync(path.join(base, planPath),'utf8'));
const result = collect(registration, member => {
  const bytes = fs.readFileSync(path.join(base, member));
  if (bytes.length !== registration.input_bytes[member] || createHash('sha256').update(bytes).digest('hex') !== registration.inputs[member]) {
    throw Error('Original source mismatch: ' + member);
  }
  return JSON.parse(bytes);
});
fs.writeFileSync(out, JSON.stringify(result,null,2)+'\n');
