import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function collect(p, r, read, hash) {
  function check(value, detail) {
    if (!value) throw Error(detail);
  }

  const manifest = read(r + '/run.json');
  check(hash(manifest) === p.first_manifest.sha256, 'physical run');
  const m = JSON.parse(manifest);
  function readMember(name) {
    const raw = read(r + '/output/' + name);
    check(hash(raw) === m.outputs[name].sha256 && p.first_members[name] === m.outputs[name].sha256, name);
    return JSON.parse(raw);
  }

  const joint = readMember('joint_results.json');
  const trial = readMember('source_trial_energy_read.json');
  const geo = readMember('geometry_cache.json');
  const execution = readMember('mapped_execution.json');
  check(execution.execution_plan_sha256 === p.previous_execution_plan_sha256 &&
        m.source_sha === p.first_source_commit, 'mapped material parent');
  check(joint.pending.length === 5 && Object.keys(joint.assessed).length === 0 &&
        !joint.all_five_stationary, 'correction scope');

  const fields = p.measured_fields.map(({degree, field, witness, numeric_payloads}) => {
    const folder = 'fields/a' + degree + '/';
    const state = readMember(folder + 'progress.json');
    const cache = readMember(folder + 'corrector_resume_cache.json');
    const npz = m.outputs[folder + cache.array.name];
    const last = state.history.filter(step => step.accepted_step > 0).at(-1);
    check(state.field.x_sha256 === field.x_sha256 && state.field.npz_sha256 === m.outputs[field.member].sha256 &&
          witness.x_sha256 === field.x_sha256 && m.outputs[witness.file].sha256 === witness.sha256, 'actual field');
    check(cache.owner.physical_state_sha256 === field.x_sha256 && cache.iteration === field.iteration &&
          cache.has_BFGS_inverse && npz.sha256 === cache.array.sha256, 'saved numerical state');
    const keys = Object.keys(numeric_payloads);
    check(keys.length === 3 && keys.every(key => npz.npy_raw_payload_sha256[key] === numeric_payloads[key]),
          'energy, gradient and inverse payloads');
    const g = state.G3;
    check(!g.stationarity_pass && g.constraint_pose_pass && g.projected_inf > g.stationarity_gate,
          'actual G3 constraints and force');
    return {
      degree, iteration: field.iteration, field_sha256: field.x_sha256, source_degree: 3,
      C_mm: g.C_mm, S_mm: g.S_mm, energy_J: g.total_J, full_projected_inf: g.projected_inf,
      full_projected_l2: g.projected_l2, full_stationarity_gate: g.stationarity_gate,
      retained_projected_inf: g.old_L1_reference_projected_inf, latest_accepted_step: last.accepted_step,
      numerical_cache_npz_sha256: npz.sha256, numerical_payloads: numeric_payloads, final_G5_available: false
    };
  });
  return {
    run_id: m.run_id, case: m.case, archive: p.first_parent, manifest: p.first_manifest,
    physical_family: p.physical_family, wall_mm: geo.material_h_mm, scale: geo.scale,
    measured_source_trials: {
      energy_only_sweeps: trial.energy_only_sweeps, rejected_full_gradients_avoided: trial.omitted_rejected_gradients,
      evaluated_trial_gradients: trial.ordinary_trial_gradients, scalar_seconds: trial.energy_only_seconds,
      evaluated_trial_seconds: trial.ordinary_trial_seconds, matching_scalar_reads: trial.exact_energy_comparisons
    },
    geometry_cache: {
      calls: geo.stats.calls, hits: geo.stats.cache_hits,
      actual_samples: geo.stats.original_sample_calls, read_seconds: geo.stats.read_seconds
    },
    measured_field_count: fields.length, stationary_fields: 0, comparison_with_prior_space_available: false,
    deformed_stability_assessed: joint.deformed_stability_assessed, fields
  };
}

const base = process.argv[2] || '.';
const read = n => fs.readFileSync(path.join(base, n), 'utf8');
const hash = t => createHash('sha256').update(t).digest('hex');
const plan = JSON.parse(read(process.argv[3]));
const [run, attempt, caseName] = plan.first_parent.split('/');
const root = 'results/runs/' + run + '/extension-' + attempt + '-' + caseName;
process.stdout.write(JSON.stringify(collect(plan, root, read, hash), null, 2) + '\n');
