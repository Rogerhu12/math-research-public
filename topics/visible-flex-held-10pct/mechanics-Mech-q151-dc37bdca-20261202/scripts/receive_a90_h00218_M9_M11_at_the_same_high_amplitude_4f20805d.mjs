import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function collect(p, read) {
  function check(value, message) {
    if (!value) throw Error(message);
  }
  const files = p.files;
  const old = read(files.m9), fine = read(files.m11);
  const manifest = read(files.manifest), registration = read(files.original_archive_registration);
  const output = files.m11.split('/').pop();
  check(manifest.solver_step === 'success' && manifest.outputs[output].sha256 === p.inputs[files.m11] &&
    manifest.outputs[output].bytes === p.input_bytes[files.m11] &&
    manifest.job.args.includes(p.inputs[files.original_archive_registration]), 'M11 reader registration');
  check(fine.original_M9_pair[0] === files.m9 && fine.original_M9_pair[1] === p.inputs[files.m9],
    'M9 root pair bound to the M11 source');
  check(fine.artifact_id === registration.archive_id && fine.archive_bytes === registration.archive_bytes &&
    fine.archive_sha256 === registration.archive_sha256 && fine.source_commit === registration.source_commit &&
    fine.job_id === registration.job_id && fine.run_id === registration.run_id, 'M11 calculation archive');
  check(old.angle_deg === p.angle_deg && fine.degree === p.angle_deg && old.h_mm === p.h_mm &&
    fine.h_mm === p.h_mm && old.material.fixed_section_coordinates === fine.native_source.old_fixed_rank &&
    fine.fixed_C_S_columns === fine.native_source.new_fixed_rank && registration.added_columns === fine.native_source.added_rank,
    'Geometry, wall and fixed-section dimensions');
  const middle = fine.shared_middle, step = fine.branches.minimum.steps[0], oldWell = old.roots.minimum;
  check(middle.status === 'measured' && step.status === 'measured' && step.continuation_accepted &&
    step.parent === middle.G5_state && step.C_mm === oldWell.C_mm && middle.force_interval_N[1] < 0 &&
    step.force_interval_N[0] > 0, 'Connected sections at equal high control');
  const rules = ['G3','G5'];
  const addedWork = {}, comparison = {};
  const measuredSections = [middle, step].map(s => {
    const view = {C_mm:s.C_mm, parent_checkpoint:s.parent, G5_checkpoint:s.G5_state,
      relaxed_reaction_interval_N:s.force_interval_N, relaxed_slope_interval_N_per_mm:s.slope_interval_N_per_mm,
      source_levels:{}};
    for (const rule of rules) {
      const observed = s.by_rule[rule];
      const progress = fine.latest_states.find(x => x.order === Number(rule.slice(1)) &&
        x.C_mm === s.C_mm && x.checkpoint_sha256 === observed.state_sha256);
      check(observed.fixed_section_positive && observed.minimum_fixed_eigenvalue > 0 && progress?.status === 'solved' &&
        progress.x_sha256 === observed.x_sha256 && progress.h_mm === p.h_mm, 'Measured section state');
      view.source_levels[rule] = {x_sha256:observed.x_sha256, checkpoint_sha256:observed.state_sha256,
        fixed_gradient_inf:observed.section_g_inf, fixed_minimum_eigenvalue:observed.minimum_fixed_eigenvalue,
        relaxed_reaction_N:observed.relaxed_force_N, relaxed_k_N_per_mm:observed.k_N_per_mm};
    }
    return view;
  });
  for (const rule of rules) {
    const expanded = fine.embedded_M9_work[rule];
    check(expanded.source.completed_blocks === registration.source_blocks[rule], 'Embedded force coverage');
    addedWork[rule] = {};
    for (const role of ['saddle','middle','minimum']) {
      const field = expanded.fields[role], parent = field.parent;
      check(field.new_virtual_works === fine.native_source.added_rank &&
        field.reused_gradient_count === old.material.physical_coordinates && parent.h_mm === p.h_mm, 'Embedded M9 field');
      if (old.roots[role]) {
        const original = old.roots[role].source_levels[rule];
        check(parent.state === original.state_sha256 && parent.old_x === original.field &&
          parent.index === original.full_tangent.index_sha256, 'Embedded root identity');
      }
      addedWork[rule][role] = {C_mm:parent.C_mm, original_x:parent.old_x, embedded_x:parent.M11_x,
        source_gradient_sha256:field.gradient_sha256, retained_fixed_inf:field.retained_fixed_inf,
        added_fixed_inf:field.added_fixed_inf, complete_fixed_inf:field.full_fixed_inf};
    }
    const a = oldWell.source_levels[rule], b = step.by_rule[rule], values = {};
    const add = (key, coarse, refined) => {
      check(Number.isFinite(coarse) && Number.isFinite(refined) && refined !== 0, 'Undefined comparison ' + key);
      values[key] = {M9:coarse, M11:refined, absolute_difference:Math.abs(coarse-refined),
        relative_difference_percent:100*Math.abs(coarse-refined)/Math.abs(refined)};
    };
    for (const key of ['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs']) {
      add(key, a.observables[key], b.source_observables[key]);
    }
    add('k_N_per_mm', a.k_N_per_mm, b.k_N_per_mm);
    comparison[rule] = {M9_field:a.field, M11_field:b.x_sha256, values};
  }
  const incomplete = fine.latest_states.find(x => x.order === 5 && x.status === 'assembling_source_section');
  check(incomplete && fine.stopping_record.status === 'time_budget', 'Missing partial G5 section');
  const folder = incomplete.member.slice(0, incomplete.member.lastIndexOf('/'));
  const cursor = fine.section_cursors.find(x => x.member === folder+'/states/blocks/full_section/index.json');
  const solved = fine.latest_states.find(x => x.C_mm === incomplete.C_mm && x.order === 3);
  check(cursor && cursor.total === registration.source_blocks.G5 && cursor.completed < cursor.total &&
    solved?.status === 'solved' && solved.x_sha256 === incomplete.x_sha256, 'Partial/complete source counts');
  check(fine.branches.minimum.qualified_root === null && fine.measured_pair_comparison === null &&
    fine.critical_thickness === null && !fine.branches.saddle?.qualified_root, 'Unexpected newer classified root');
  return {angle_deg:p.angle_deg,h_mm:p.h_mm,source_commits:p.source_commits,
    original_M11_archive:{run_id:fine.run_id,job_id:fine.job_id,artifact_id:fine.artifact_id,
      bytes:fine.archive_bytes,sha256:fine.archive_sha256,physical_contract:fine.physical_contract},
    fixed_sections:{M9:old.material.fixed_section_coordinates,M11:fine.fixed_C_S_columns,added:registration.added_columns},
    embedded_M9_sections:addedWork, connected_M11_sections:measuredSections,
    matched_control:{C_mm:step.C_mm,S_mm:0, comparison_basis:'Absolute M9−M11 difference divided by |M11|; strain peaks are dimensionless.',by_rule:comparison},
    next_M11_section:{C_mm:incomplete.C_mm,x_sha256:incomplete.x_sha256,G3_checkpoint:solved.checkpoint_sha256,
      G3_status:solved.status,G5_checkpoint:incomplete.checkpoint_sha256,G5_status:incomplete.status,
      completed_G5_blocks:cursor.completed,total_G5_blocks:cursor.total,full_section_index_sha256:cursor.sha256},
    M11_measured_well:null,M11_measured_saddle:null,M11_barrier_J:null,M11_fold_h_mm:null,
    scope:'The comparison uses two stationary fixed-C,S sections at identical controls. The M9 high-amplitude well is a positive-force fixed section after M11 relaxation. Two connected M11 sections bracket a radial-force zero on the high-amplitude side.'};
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
