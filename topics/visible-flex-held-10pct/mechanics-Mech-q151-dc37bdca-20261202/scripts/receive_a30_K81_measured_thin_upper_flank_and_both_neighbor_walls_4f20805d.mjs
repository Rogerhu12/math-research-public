import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function receive(plan, d) {
  const {run, actual, readerPlan, previous} = d;
  function check(condition, message) { if (!condition) throw Error(message); }
  function same(a, b) { return JSON.stringify(a) === JSON.stringify(b); }
  const key = 'actual_a30_K81_continued_thin_upper_flank.json';
  check(run.run_id === String(plan.reader_archive.run_id) && run.source_sha === plan.reader_archive.source_commit &&
    run.solver_step === 'success' && run.source_recovery === 'success' &&
    run.job.args.includes(plan.sources.readerPlan.sha256) && run.outputs[key].bytes === plan.sources.actual.bytes &&
    run.outputs[key].sha256 === plan.sources.actual.sha256, 'Different reader or produced member');
  for (const [owner, value] of Object.entries(actual.producer))
    check(readerPlan[owner] === value, 'Different completed upper-flank archive ' + owner);
  const c = actual.controls, center = previous.local_center, thin = previous.by_side.thinner, thick = previous.by_side.thicker;
  const low = actual.lower_flank, min = actual.measured_minimum, high = actual.upper_flank, saved = thin.upper_flank;
  check(previous.K === 81 && previous.M === 9 && previous.degree === c.degree && c.degree === 30 &&
    c.physical_columns === 4656 && c.fixed_C_and_S_directions === 4648 && c.ratio === .99 &&
    c.h_mm === center.h_mm * .99 && thick.minimum.h_mm === center.h_mm * 1.01 &&
    thick.minimum.force_interval_N.every(v => v > 0), 'Different fold space or thickness');
  check(same(min.measured_force_interval_N, thin.minimum.force_interval_N) &&
    min.measured_force_interval_N.every(v => v < 0) && min.C_mm === thin.minimum.C_mm && min.h_mm === c.h_mm &&
    same(low.measured_force_interval_N, thin.lower_flank.force_interval_N) &&
    low.by_rule.G5.state_sha256 === thin.lower_flank.by_rule.G5.state_sha256 && low.C_mm < min.C_mm &&
    high.C_mm > min.C_mm && high.C_mm === saved.trial_C_mm && high.h_mm === c.h_mm &&
    low.measured_slope_interval_N_per_mm.every(v => v < 0) && high.measured_slope_interval_N_per_mm.every(v => v > 0) &&
    [low, high].every(row => row.measured_force_interval_N.every(v => v > 0)), 'Different neighboring stationary sections');
  check(actual.status === 'connected_negative_minimum_and_two_measured_positive_flanks' &&
    same(saved.G3_operator, actual.seed.original_index) && saved.G3_operator.completed === 95 && saved.G3_operator.total === 328 &&
    saved.checkpoint_sha256 === actual.seed.original_partial_state && same(saved.parent, actual.seed.parent),
    'Different G3 continuation');
  const steps = actual.upper_steps;
  check(steps.length === 2 && steps[0].source_path === 'section-021' && steps[1].source_path === 'section-022' &&
    steps[0].parent === thin.minimum.by_rule.G5.state_sha256 &&
    steps[1].parent === steps[0].measurement.by_rule.G5.state_sha256 && steps[1].parent === saved.parent.state_sha256 &&
    steps[0].measurement.by_rule.G5.x_sha256 === saved.parent.x_sha256 && same(steps[1].measurement, high),
    'Broken upper-branch parent chain');
  function compare(row) {
    check(row.h_mm === c.h_mm, 'Different wall thickness');
    for (const [rule, count] of [['G3',328],['G5',556]]) {
      const s = row.by_rule[rule];
      check(s.source_blocks === count && s.original_F15_plus_24_source && s.fixed_section_positive &&
        s.minimum_fixed_eigenvalue > 0 && s.section_g_inf < 2e-5, 'Incomplete equilibrium ' + rule);
    }
    let passed = 0;
    for (const quantity of ['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs']) {
      const v = row.physical_response[quantity], a = row.by_rule.G3.source_observables[quantity],
        b = row.by_rule.G5.source_observables[quantity], diff = Math.abs(a-b), rel = diff/Math.abs(b);
      check(v.G3 === a && v.G5 === b && v.absolute_difference === diff && v.relative_to_G5 === rel &&
        v.passes_2pct === (rel <= .02), 'Different cross-source quantity ' + quantity);
      passed += Number(v.passes_2pct);
    }
    return {C_mm:row.C_mm,h_mm:row.h_mm,force_interval_N:row.measured_force_interval_N,
      slope_interval_N_per_mm:row.measured_slope_interval_N_per_mm,source_comparisons_passing:passed,
      source_comparisons:row.physical_response,G3:row.by_rule.G3,G5:row.by_rule.G5};
  }
  const sections = steps.map(s => ({source_path:s.source_path,parent:s.parent,section:compare(s.measurement)}));
  return {degree:30,K:81,M:9,local_center:center,thicker_minimum:thick.minimum,
    thinner_minimum:thin.minimum,lower_flank:compare(low),upper_branch:sections,
    thinner_upper_flank_C_mm:high.C_mm,original_upper_checkpoint:actual.seed,
    neighboring_walls_measured_in_this_space:true,neighboring_spaces_verified:false,converged_critical_h_mm:null,
    original_numeric_archive:actual.producer,new_equilibria:0,new_source_integrations:0};
}

const base = process.argv[2] || '.';
const plan = JSON.parse(fs.readFileSync(path.join(base,'parameters/a30_K81_measured_thin_upper_flank_and_both_neighbor_walls_4f20805d.json'),'utf8'));
const data = Object.fromEntries(Object.entries(plan.sources).map(([key, source]) => {
  const bytes = fs.readFileSync(path.join(base,source.path));
  if (bytes.length !== source.bytes || createHash('sha256').update(bytes).digest('hex') !== source.sha256)
    throw Error('Changed original source '+source.path);
  return [key,JSON.parse(bytes)];
}));
process.stdout.write(JSON.stringify(receive(plan,data),null,2)+'\n');
