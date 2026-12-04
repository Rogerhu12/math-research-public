import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {pathToFileURL} from 'node:url';

function need(condition, message) {
  if (!condition) throw new Error(message);
}

export function receive(plan, load, hash) {
  const manifest = load('run.json');
  const m = JSON.parse(manifest);
  need(hash(manifest) === plan.manifest_sha256 && Number(m.run_id) === plan.run_id &&
    m.attempt === '1' && m.case === plan.case && m.source_sha === plan.source_sha &&
    m.script_sha256 === plan.entry_sha256 && m.solver_step === 'success', 'Different measured run');
  const args = m.job.args;
  need(args[args.indexOf('--plan-sha') + 1] === plan.original_request_sha256, 'Different physics request');
  const read = name => {
    const raw = load('output/' + name);
    need(hash(raw) === m.outputs[name].sha256, 'Changed source ' + name);
    return JSON.parse(raw);
  };
  const summary = read('half_amplitude_phase_work_summary.json');
  const identity = read('survey_identity.json');
  need(summary.contract === identity.contract && summary.original_legacy_field_unchanged &&
    summary.new_equilibrium_solves === 0 && !summary.complete_joint_metric_or_spectrum &&
    [summary.legacy_total, summary.legacy_fixed_tangent, summary.canonical_total, summary.canonical_fixed_tangent].join() === '2985,2977,3009,3001', 'Trial space or source scope');
  const docs = {}, sources = {}, fields = {};
  const labels = ['G3','G5'];
  for (const label of labels) {
    const src = summary.source_rules[label];
    const count = label === 'G3' ? 328 : 556;
    const name = label + '_five_field_work.json';
    docs[label] = read(name);
    need(src.total_blocks === count && src.rule.nt === 128 && src.rule.order === Number(label[1]) &&
      src.sha256 === m.outputs[src.path].sha256 &&
      Object.keys(docs[label].fields).map(Number).sort((a,b)=>a-b).join() === '0,30,45,60,90', 'Incomplete sampled source');
    sources[label] = {order:src.rule.order, angles:128, blocks:count, member:src.path,
      sha256:src.sha256, direct_document_sha256:m.outputs[name].sha256};
  }
  for (const degree of [0,30,45,60,90]) {
    const g3 = docs.G3.fields[degree], g5 = docs.G5.fields[degree], r = summary.fields[degree];
    need(JSON.stringify(g3.legacy_field) === JSON.stringify(g5.legacy_field) &&
      JSON.stringify(g3.control) === JSON.stringify(g5.control) && g3.control.degree === degree &&
      g3.new_feasible_candidate_sha256 === g5.tested_probe_sha256 && r.same_normalized_source_direction,
      'Different original physical field, control or G3-selected direction');
    const rules = {};
    for (const label of labels) {
      const f = docs[label].fields[degree], a = f.old_assessment;
      const steps = summary.source_rules[label].trial_steps, diffs = f.tested_changes_J;
      need(a.stationarity_pass && a.constraint_pose_pass && Math.abs(a.C_mm-f.control.target_mm) < 1e-8 &&
        Math.abs(a.S_mm) < 1e-8 && f.tested_feasible && f.maximum_directional_constraint < 1e-8 &&
        steps.length === 4 && diffs.length === 4 && Math.min(...f.minimum_registrations_mm2) > 0 &&
        Math.min(...f.tested_step_areas) > 0, 'Unqualified original field or probe');
      const delta = Math.min(...diffs);
      rules[label] = {legacy_residual_inf:a.projected_inf, legacy_dual:f.old_dual_norm,
        full_canonical_projection_inf:f.canonical_fixed_projection_inf,
        strongest_canonical_work:f.strongest_normalized_virtual_work,
        directly_tested_probe:f.tested_probe_sha256, direct_work:f.tested_work_direct,
        adjoint_work:f.tested_work_adjoint, full_and_half_FD:f.centered_halfstep_work,
        derivative_error:f.tested_work_error_estimate, excess_over_legacy_dual:f.tested_excess_over_old_dual,
        tested_step:steps[diffs.indexOf(delta)], sampled_minimum_delta_J:delta, measured_decrease:delta<0,
        legacy_gradient:f.old_gradient_sha256, canonical_gradient_at_same_field:f.canonical_gradient_at_original_field_sha256,
        legacy_membrane_J:f.membrane_J, legacy_bending_J:f.bending_J};
    }
    const reject = g5.tested_direction_rejects_joint_stationarity &&
      Math.sign(g5.tested_work_direct) === Math.sign(g3.strongest_normalized_virtual_work) &&
      Math.abs(g3.strongest_normalized_virtual_work) - g3.old_dual_norm > g3.old_assessment.stationarity_gate;
    need(g3.strongest_normalized_virtual_work === r.G3_work && g5.tested_work_direct === r.G5_work &&
      reject === r.two_rule_rejection && rules.G5.sampled_minimum_delta_J === r.G5_minimum_measured_trial_delta_J &&
      rules.G5.measured_decrease === r.feasible_finite_step_measured_decrease, 'Summary and physical source disagree');
    fields[degree] = {legacy_field:g3.legacy_field, control:g3.control,
      shared_direction:g5.tested_probe_sha256, shared_direction_G3_work:r.G3_work,
      shared_direction_G5_direct_work:r.G5_work, rules, two_rule_rejection:r.two_rule_rejection,
      feasible_finite_step_decrease:r.feasible_finite_step_measured_decrease};
  }
  const records = Object.values(fields);
  return {producer:plan, source:sources, control:'H150, h=0.6 mm, C=C0/2, S=0, original 48 material-ring controls',
    legacy_dim:2985, second_trial_dimension:3009, fields,
    old_fields_rejected:records.filter(r=>r.two_rule_rejection).length,
    measured_decreases:records.filter(r=>r.feasible_finite_step_decrease).length,
    new_equilibrium_solves:0, complete_joint_tangent_or_metric:false, reequilibrated_energy_difference_measured:false};
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [base, planFile, output] = process.argv.slice(2);
  if (!base || !planFile || !output) throw new Error('Usage: node RECEIVE.mjs PROJECT_ROOT PLAN.json OUTPUT.json');
  const plan = JSON.parse(fs.readFileSync(planFile,'utf8'));
  const root = path.join(base,'results','runs',String(plan.run_id),'extension-1-'+plan.case);
  const result = receive(plan,n=>fs.readFileSync(path.join(root,n),'utf8'),
    s=>crypto.createHash('sha256').update(s).digest('hex'));
  fs.mkdirSync(path.dirname(output),{recursive:true});
  fs.writeFileSync(output,JSON.stringify(result,null,2)+'\n');
}
