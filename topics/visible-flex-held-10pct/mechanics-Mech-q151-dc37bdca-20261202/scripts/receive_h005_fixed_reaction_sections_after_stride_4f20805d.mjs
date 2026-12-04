import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve } from 'node:path';

const [root, planPath, destination] = process.argv.slice(2);
if (!destination) throw new Error('Supply the project root, source plan and output file.');
const plan = JSON.parse(readFileSync(planPath, 'utf8'));
const runPath = resolve(root, plan.run_directory);

function check(condition, message) {
  if (!condition) throw new Error(message);
}

function readSigned(path, record) {
  const bytes = readFileSync(resolve(runPath, path));
  const digest = createHash('sha256').update(bytes).digest('hex');
  check(bytes.length === record.bytes && digest === record.sha256, 'Changed signed input ' + path);
  return JSON.parse(bytes);
}

const manifest = readSigned('run.json', plan.manifest);
const source = name => readSigned('output/' + name, manifest.outputs[name]);
const own = [manifest.run_id, manifest.attempt, manifest.case].join('/');
check(own === plan.producer.split('/').slice(0, 3).join('/') &&
      manifest.source_sha === plan.producer_commit && manifest.solver_step === 'success' &&
      manifest.script_sha256 === plan.script_sha256 &&
      manifest.job.args.includes(plan.execution_plan_sha256), 'Unexpected root search producer');
const identity = source('identity.json');
const result = source('wall_results.json');
check(result.contract === identity.contract && identity.request_sha256 === plan.request_sha256 &&
      result.h_mm === 0.005 && result.K === 65 && result.M === 9 &&
      result.angle_deg === 90 && result.original_grid[0] === 64 &&
      result.physical_directions === 3744 && result.all_fixed_section_directions === 3736,
      'Different problem or material space');
check(result.common_wall_barrier.real_pair_both_rules === false &&
      result.same_absolute_h_M7_F15_to_augmented_M9 === null, 'Expected an unfinished branch pair');

const starts = {};
for (const role of ['minimum', 'saddle']) {
  const directory = 'points/' + role + '/G3/';
  const recorded = result.points[role];
  const state = source(directory + 'progress.json');
  const budget = source(directory + 'numeric_budget.json');
  const blocks = source(directory + 'source_block_receipts.json').indexes.full_section;
  const checkpoint = manifest.outputs[recorded.G3.state];
  check(Object.keys(recorded).join(',') === 'G3' && state.status === 'pre_relaxing_source_section' &&
        state.wall_contract === identity.contract && budget.kind === 'time_budget' &&
        state.x_sha256 === recorded.G3.x_sha256 && state.x_sha256 === state.latest_observation.x_sha256 &&
        checkpoint.npy_raw_payload_sha256['x.npy'] === state.x_sha256 &&
        checkpoint.sha256 === state.checkpoint_sha256 && blocks.completed === 328 && blocks.total === 328 &&
        manifest.outputs[directory + blocks.path].sha256 === blocks.sha256, 'Different restart record for ' + role);
  const trace = state.trace.map((point, index) => {
    check(point.outer === index && point.h_mm === result.h_mm && point.source_blocks === 328 &&
          point.physical_coefficients === 3744 && point.all_fixed_coefficients === 3736,
          'Incomplete source section');
    return {outer:index, x_sha256:point.x_sha256, C_mm:point.C_mm, energy_J:point.energy_J,
      membrane_J:point.membrane_J, bending_J:point.bending_J, force_N:point.force_N,
      relaxed_force_N:point.relaxed_radial_force_N, schur_N_per_mm:point.k_N_per_mm,
      fixed_gradient_inf:point.projected_inf, lowest_fixed_eigenvalue:point.fixed_section_lambda_min,
      negative:point.negative, near_zero:point.near_zero};
  });
  starts[role] = {original_M7_x_sha256:state.parent.original_M7_x, completed_G3_sections:trace,
    fixed_section_operator_blocks:blocks, latest_checkpoint:{C_mm:state.C_mm, x_sha256:state.x_sha256,
      member:recorded.G3.state, sha256:checkpoint.sha256,
      progress_sha256:manifest.outputs[directory + 'progress.json'].sha256,
      projected_inf:state.latest_observation.projected_inf, status:state.status,
      current_force_N:null, current_schur_N_per_mm:null},
    original_tolerances:state.solver_tolerances, stop:budget};
}

const completed = Object.values(starts).flatMap(s => s.completed_G3_sections);
check(completed.length === 5 && completed.every(s => s.fixed_gradient_inf <= 2e-5 &&
      s.lowest_fixed_eigenvalue > 0 && s.negative === 0 && s.near_zero === 0 &&
      s.relaxed_force_N > 0 && s.schur_N_per_mm > 0),'Unexpected measured section or force sign');
const closest = [...completed].sort((a,b) => a.C_mm-b.C_mm).slice(0,2);
const dk = (closest[1].schur_N_per_mm-closest[0].schur_N_per_mm)/(closest[1].C_mm-closest[0].C_mm);
const step = -closest[0].schur_N_per_mm/dk;
const errors = result.actual_sampled_common_label_sixjet_error_upper;
check(errors.length === 11 && errors.every(row => row.length === 6 && row.every(Number.isFinite)),
      'Incomplete common-label material registration');
const maximum = errors[0].map((_,j) => Math.max(...errors.map(row => row[j])));
writeFileSync(destination, JSON.stringify({
  source:plan, original_grid:result.original_grid, angle_deg:90, h_mm:0.005, K:65, M:9,
  physical_directions:3744, fixed_section_directions:3736, branch_seeds:starts,
  record_scope:'Five completed G3 fixed-amplitude sections. The two later fields were saved during inner correction. The role names denote the originating M7/F15 seeds.',
  common_material_registration:{added_degrees:result.added_independent_labels,
    original_label_maximum_by_sampled_jet:maximum,
    original_label_cardinality:errors.length, jet_tolerance:1e-7,
    all_35_reproduced:result.all_35_reproduce_on_measured_samples,
    source_node_bound:result.registration_scope},
  local_minimum_predictor:{based_on_two_actual_sections_C_mm:closest.map(x => x.C_mm),
    measured_secant_dk_dC_N_per_mm2:dk, predicted_C_mm:closest[0].C_mm+step,
    local_force_estimate_N:closest[0].relaxed_force_N+0.5*step*closest[0].schur_N_per_mm,
    scope:'Numerical predictor only. A reaction minimum and both physical flanks at fixed positive thickness remain to be measured.'},
  G5_started:false, accepted_reaction_root_count:0, same_h_barrier_J:null,
  ratio_to_prescribed_bending:null, adjacent_material_space_verified:false
}, null, 2) + '\n');
