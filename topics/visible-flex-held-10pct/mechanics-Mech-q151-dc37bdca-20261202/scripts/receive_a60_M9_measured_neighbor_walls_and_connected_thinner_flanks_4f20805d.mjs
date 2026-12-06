export function receive(plan, read) {
  function require(value, message) {
    if (!value) throw Error(message);
  }
  function same(a, b) { return JSON.stringify(a) === JSON.stringify(b); }
  const {thin, manifest, registration, center: original, thick} =
    Object.fromEntries(Object.entries(plan.sources).map(([key, source]) => [key, read(source)]));
  const c = original.a60;
  const center = thin.original_center;
  const base = c.by_rule.G5;
  const resultName = plan.sources.thin.path.split('/').at(-1);
  const source = manifest.outputs[resultName];
  require(source.bytes === plan.sources.thin.bytes && source.sha256 === plan.sources.thin.sha256 &&
    manifest.solver_step === 'success' && manifest.source_sha === plan.sources.registration.ref &&
    manifest.job.args[3] === plan.sources.registration.sha256 &&
    registration.operators['scripts/' + manifest.job.script] === manifest.script_sha256 &&
    Number(manifest.run_id) === plan.reader_archive.run && manifest.source_sha === plan.reader_archive.head,
    'The measured report differs from its producer manifest or reader registration');
  for (const [key, val] of Object.entries(thin.actual_archive)) {
    require(registration[key] === val && thin.producer[key] === val, 'Original archive identity: ' + key);
  }
  require(c.angle_deg === 60 && c.K === 65 && c.M === 9 && c.physical === 3745 && c.fixed_CS === 3736 &&
    thin.controls.degree === c.angle_deg && thin.controls.physical_columns === c.physical &&
    thin.controls.fixed_C_and_S_directions === c.fixed_CS && center.h_mm === c.h_mm && center.C_mm === c.C_mm &&
    center.x_sha256 === base.x_sha256 && center.state_sha256 === base.npz_sha256 &&
    thin.original_chord === c.original_affine_chord && thin.controls.ratio === 0.99 &&
    thin.controls.h_mm === c.h_mm * thin.controls.ratio, 'Different starting fold or affine controls');
  const replay = thin.affine_center_replay;
  require(replay.original_D === base.fixed_section_D_sha256 && replay.current_D === replay.original_D &&
    replay.original_L === base.radial_lift_sha256 && replay.current_L === replay.original_L &&
    replay.original_field.physical_witness.x_sha256 === center.x_sha256 &&
    replay.raw_chord_offset === c.original_affine_chord && replay.new_source_integrals_at_center === 0,
    'The original chord, control frame or center was not reproduced');
  require(thick.degree === 60 && thick.K === c.K && thick.M === c.M &&
    thick.reference_fold_h_mm === c.h_mm && thick.fixed_original_chord === thin.original_chord &&
    thick.relative_wall === 1.01 && thick.h_mm === c.h_mm * thick.relative_wall &&
    thick.source_passes === 6 && thick.source_comparison_count === 6 &&
    thick.measured_reaction_interval_N.every(x => x > 0),
    'Different thicker-wall fold or force minimum');
  const middle = thin.local_sections.at(-1), lower = thin.flanks.lower_C, upper = thin.flanks.upper_C;
  require(thin.status === 'connected_negative_minimum_and_two_measured_positive_flanks' &&
    middle.C_mm === thin.measured_minimum.C_mm &&
    same(middle.measured_force_interval_N, thin.measured_minimum.measured_force_interval_N) &&
    lower.C_mm < middle.C_mm && middle.C_mm < upper.C_mm,
    'Missing measured minimum or connected flanks');
  const sections = {};
  const quantities = ['energy_J', 'membrane_J', 'bending_J', 'mid_abs', 'exterior_abs', 'interior_abs'];
  function progress(section, rule) { return thin.actual_source_progress['points/' + section + '/' + rule + '/progress.json']; }
  for (const [label, row, section, forceSign] of [
    ['lower_C', lower, 'section-002', 1], ['minimum', middle, 'force-minimum-1', -1],
    ['upper_C', upper, 'section-022', 1]
  ]) {
    require(row.h_mm === thin.controls.h_mm && row.measured_reaction_sign === forceSign &&
      row.measured_force_interval_N.length === 2 && row.measured_force_interval_N.every(n => n * forceSign > 0),
      'Reaction sign or thickness differs: ' + label);
    if (label !== 'minimum') {
      const slopeSign = label === 'lower_C' ? -1 : 1;
      require(row.measured_slope_sign === slopeSign && row.measured_slope_interval_N_per_mm.every(n => n * slopeSign > 0),
        'Slope sign differs: ' + label);
    }
    const byRule = {};
    for (const [rule, count] of [['G3',328],['G5',556]]) {
      const z = row.by_rule[rule], g = progress(section, rule);
      const index = thin.actual_source_progress['points/' + section + '/' + rule + '/states/blocks/full_section/index.json'];
      require(g.status === 'solved' && g.h_mm === row.h_mm && g.C_mm === row.C_mm &&
        g.x_sha256 === z.x_sha256 && g.checkpoint_sha256 === z.state_sha256 &&
        z.state.endsWith('/'+z.state_sha256+'.npz') && index.sha256 === z.source_index_sha256 &&
        index.completed === count && index.total === count && z.source_blocks === count &&
        z.original_F15_plus_24_source && z.fixed_section_positive && z.minimum_fixed_eigenvalue > 0,
        'The section state or full source does not match: ' + label + ' ' + rule);
      require(row.measured_force_interval_N[0] <= z.relaxed_force_N &&
        z.relaxed_force_N <= row.measured_force_interval_N[1] &&
        row.measured_force_interval_N[0] <= z.force_N && z.force_N <= row.measured_force_interval_N[1],
        'Force interval excludes measured value');
      byRule[rule] = z;
    }
    let passes = 0;
    const comparison = {};
    for (const q of quantities) {
      const a = byRule.G3.source_observables[q], b = byRule.G5.source_observables[q];
      const abs = Math.abs(a-b), relative = abs / Math.abs(b), prior = row.physical_response[q];
      require(Number.isFinite(relative) && a === prior.G3 && b === prior.G5 &&
        prior.absolute_difference === abs && Math.abs(prior.relative_to_G5-relative) <= 1e-15 &&
        prior.passes_2pct === (relative <= 0.02), 'Source comparison differs: ' + label + ' ' + q);
      comparison[q] = prior;
      passes += Number(prior.passes_2pct);
    }
    sections[label] = {C_mm:row.C_mm,h_mm:row.h_mm,force_interval_N:row.measured_force_interval_N,
      slope_interval_N_per_mm:row.measured_slope_interval_N_per_mm,by_rule:byRule,source_comparison:comparison,
      passed:passes,assessed:quantities.length};
  }
  require(progress('force-minimum-1','G3').parent.state_sha256 === center.state_sha256,
    'Minimum did not start from the reference fold');
  for (const [label, ids] of [['lower_C',['section-001','section-002']],['upper_C',['section-021','section-022']]]) {
    let parent = middle.by_rule.G5.state_sha256;
    const steps = thin.remaining_or_measured_flank_steps[label];
    require(steps.length === ids.length,'Flank length differs');
    for (const [i,id] of ids.entries()) {
      const a=progress(id,'G3'), b=progress(id,'G5'), step=steps[i];
      require(step.accepted && step.status === 'measured' && step.parent === parent &&
        a.parent.state_sha256 === parent && b.parent.state_sha256 === a.checkpoint_sha256 &&
        a.C_mm === step.C_mm && b.C_mm === step.C_mm && a.status === 'solved' && b.status === 'solved',
        'The flank does not follow the original accepted predecessor');
      parent=b.checkpoint_sha256;
    }
    require(parent === sections[label].by_rule.G5.state_sha256,'Different terminal flank state');
  }
  return {session:plan.session,degree:c.angle_deg,K:c.K,M:c.M,physical_columns:c.physical,
    fixed_section_directions:c.fixed_CS,original_affine_chord:c.original_affine_chord,reference_center:center,
    thinner:{ratio:thin.controls.ratio,h_mm:thin.controls.h_mm,sections,connected_steps:thin.remaining_or_measured_flank_steps,
      source_passes:Object.values(sections).reduce((n,s)=>n+s.passed,0),source_assessed:18},
    thicker:{ratio:thick.relative_wall,h_mm:thick.h_mm,C_mm:thick.C_mm,force_interval_N:thick.measured_reaction_interval_N,
      slope_interval_N_per_mm:thick.measured_slope_interval_N_per_mm,by_rule:thick.by_rule,
      source_passes:thick.source_passes,source_assessed:thick.source_comparison_count},
    thin_wall_reaction_root_brackets_mm:[[lower.C_mm,middle.C_mm],[middle.C_mm,upper.C_mm]],
    measured_zero_reaction_fields_on_this_wall:0,reported_approximation:'Intervals bounded by measured neighboring sections on the original K65/M9 affine branch.',
    new_equilibria:0,new_source_integrations:0,original_sources:plan.sources,reader_archive:plan.reader_archive,
    numerical_archive:thin.actual_archive};
}
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/a60_M9_measured_neighbor_walls_and_connected_thinner_flanks_4f20805d.json'),'utf8'));
  const read=s=>{
    if(!/^[0-9a-f]{40}$/.test(s.ref)||s.path.startsWith('/')||s.path.split('/').includes('..'))throw Error('Invalid source');
    let raw;const local=path.join(root,s.path);
    if(fs.existsSync(local)){const b=fs.readFileSync(local);if(b.length===s.bytes&&createHash('sha256').update(b).digest('hex')===s.sha256)raw=b;}
    if(!raw)raw=execFileSync('git',['show',s.ref+':./'+s.path],{cwd:root,maxBuffer:100000});
    if(raw.length!==s.bytes||createHash('sha256').update(raw).digest('hex')!==s.sha256)throw Error('Changed original source '+s.path);
    return JSON.parse(raw);
  };
  process.stdout.write(JSON.stringify(receive(plan,read),null,2)+'\n');
}
