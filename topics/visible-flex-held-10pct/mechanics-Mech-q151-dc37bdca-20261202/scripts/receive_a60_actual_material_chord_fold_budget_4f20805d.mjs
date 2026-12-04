import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';

function receipt(config, read) {
  const doc = name => JSON.parse(read(config.output_prefix + name, config.signed_output[name]));
  const identity = doc('continuation_identity.json');
  const registered = doc('registered_chord_field.json');
  const end = doc('incomplete.json');
  const g3 = doc('G3/progress.json');
  const first = doc('G3/initial_linearization.json');
  function requireEvidence(condition, message) {
    if (!condition) throw new Error(message);
  }
  requireEvidence(identity.contract === config.contract && g3.chord_center_contract === identity.contract &&
    identity.plan_sha256 === config.plan_sha256 && g3.plan_sha256 === config.plan_sha256, 'Different solve contract');
  requireEvidence(identity.registered_field.x_sha256 === config.registered_field_sha256 &&
    registered.state.x_sha256 === config.registered_field_sha256 &&
    first.actual_same_x === config.registered_field_sha256, 'Different registered field');
  requireEvidence(g3.x_sha256 === config.checkpoint_x_sha256 &&
    g3.checkpoint_sha256 === config.checkpoint_sha256 &&
    g3.checkpoint_file === 'states/' + config.checkpoint_sha256 + '.npz' &&
    g3.latest_observation.x_sha256 === g3.x_sha256, 'Different restart state');
  requireEvidence(end.status === 'recoverable_budget' && g3.status === 'pre_relaxing_source_section' &&
    g3.order === 3 && g3.K === 65 && g3.M === 9 && g3.angle_deg === 60 &&
    !g3.complete_physical_fold_certificate && !config.g5_published, 'Unexpected stage');
  const trace = g3.trace.map((p, i) => {
    requireEvidence(p.outer === i && p.physical_coefficients === 3721 && p.all_fixed_coefficients === 3713 &&
      p.source_blocks === 328, 'Unexpected completed G3 section');
    return {outer:i, x_sha256:p.x_sha256, h_mm:p.h_mm, C_mm:p.C_mm, energy_J:p.energy_J,
      force_N:p.force_N, k_N_per_mm:p.k_N_per_mm, gradient_inf:p.projected_inf,
      negative:p.negative, near_zero:p.near_zero, smallest_fixed_eigenvalue:p.fixed_section_lambda_min};
  });
  const firstPoint = trace[0];
  const lastPoint = trace[trace.length - 1];
  const gates = g3.solver_tolerances;
  return {schema:'actual-single-material-chord-fold-budget-v1', source:config,
    qualification:'Near-full local branch search in K65/M9/F15 plus the registered material chord; pending G3 center and G5.',
    registered_parent:identity.registered_field, ring_samples:48, physical_coefficients:3721, fixed_section_dimension:3713,
    first_full_G3:{h_mm:firstPoint.h_mm, C_mm:firstPoint.C_mm, x_sha256:first.actual_same_x,
      force_N:firstPoint.force_N, k_N_per_mm:firstPoint.k_N_per_mm, smallest_fixed_eigenvalue:firstPoint.smallest_fixed_eigenvalue,
      full_gradient_replay_error:first.new_gradient_max_abs_error, source_section_resolved:first.original_section_resolved},
    actual_completed_G3_sections:trace, original_tolerances:gates,
    last_assessed_G3_force_pass:Math.abs(lastPoint.force_N) <= gates.force,
    last_assessed_G3_curvature_pass:Math.abs(lastPoint.k_N_per_mm) <= gates.curvature,
    last_assessed_G3_gradient_pass:lastPoint.gradient_inf <= gates.inner,
    next_checkpoint:{status:g3.status,h_mm:g3.h_mm,C_mm:g3.C_mm,gradient_inf:g3.latest_observation.projected_inf,
      x_sha256:g3.x_sha256,member:'G3/'+g3.checkpoint_file,npz_sha256:g3.checkpoint_sha256,
      center_force_and_curvature_at_this_x:null},
    representation:{source_calibration_bytes_identical:registered.same_physical_coordinate_bytes,
      native_extra_HVP_relative:registered.native_added_border_HVP_relative,six_jet_relative:registered.six_jet_relative,
      previous_deformed_block_reused:registered.original_deformed_block_reused},
    end, critical_thickness_mm:null, new_bracket:null, G5_center:null};
}

const [base, sourcePlan, destination] = process.argv.slice(2);
if (!base || !sourcePlan || !destination) throw new Error('Usage: node reducer.mjs <project-root> <source-plan> <destination>');
const config = JSON.parse(readFileSync(resolve(base, sourcePlan), 'utf8'));
const actual = receipt(config, (relative, signature) => {
  const bytes = readFileSync(resolve(base, relative));
  if (bytes.length !== signature.bytes || createHash('sha256').update(bytes).digest('hex') !== signature.sha256)
    throw new Error('Changed signed file ' + relative);
  return bytes.toString('utf8');
});
writeFileSync(destination, JSON.stringify(actual, null, 2) + '\n');
