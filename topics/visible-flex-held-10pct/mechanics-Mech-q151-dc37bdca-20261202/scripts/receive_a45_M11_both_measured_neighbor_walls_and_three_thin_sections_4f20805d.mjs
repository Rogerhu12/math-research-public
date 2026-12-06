import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function receive(plan, d) {
  const {actual, run, reader, previous} = d;
  const check = (ok, message) => { if (!ok) throw Error(message); };
  const identical = (a,b) => JSON.stringify(a) === JSON.stringify(b);
  const report = run.outputs['a45_M11_thin_wall_after_continued_upper_flank.json'];
  check(run.source_recovery === 'success' && run.solver_step === 'success' &&
    run.run_id === String(plan.reader_archive.run_id) && run.source_sha === plan.reader_archive.source_commit &&
    run.job.args.includes(plan.sources.reader.sha256) && report.bytes === plan.sources.actual.bytes &&
    report.sha256 === plan.sources.actual.sha256, 'Different original reader');
  for (const [key,value] of Object.entries(actual.producer)) check(reader[key] === value,'Different numerical archive '+key);
  const thick = d.thick.cases.find(x=>x.degree===45 && x.K===65 && x.M===11), c=actual.controls;
  const thin=previous.thinner_wall, center=actual.original_center;
  check(c.degree===45 && c.physical_columns===4524 && c.fixed_C_and_S_directions===4516 && c.ratio===.99 &&
    c.h_mm===center.h_mm*.99 && thick.test_wall_h_mm===center.h_mm*1.01 && thick.local_fold_h_mm===center.h_mm &&
    previous.finite_space_fold_h_mm===center.h_mm && previous.fold_C_mm===center.C_mm &&
    thick.local_minimum.C_mm===previous.thicker_wall.C_mm &&
    identical(thick.local_minimum.measured_force_interval_N,previous.thicker_wall.measured_force_interval_N) &&
    thick.local_minimum.measured_force_interval_N.every(v=>v>0), 'Different fold or upper thickness');
  const low=actual.flanks.lower_C, mid=actual.local_sections[0], high=actual.flanks.upper_C, seed=thin.upper_C;
  const restored=actual.restored_upper_source, step=actual.upper_continuation[0];
  check(actual.status==='connected_negative_minimum_and_two_measured_positive_flanks' &&
    low.C_mm<mid.C_mm && mid.C_mm<high.C_mm && high.C_mm===seed.C_mm &&
    identical(thin.lower_C.force_interval_N,low.measured_force_interval_N) &&
    identical(thin.minimum.force_interval_N,mid.measured_force_interval_N) &&
    mid.C_mm===actual.measured_minimum.C_mm && mid.measured_force_interval_N.every(v=>v<0) &&
    [low,high].every(r=>r.measured_force_interval_N.every(v=>v>0)) &&
    low.measured_slope_interval_N_per_mm.every(v=>v<0) && high.measured_slope_interval_N_per_mm.every(v=>v>0),
    'Different connected sections or reaction signs');
  check(seed.parent===restored.original_middle && restored.original_middle===mid.by_rule.G5.state_sha256 &&
    seed.checkpoint===restored.restored_upper && seed.x===high.by_rule.G5.x_sha256 &&
    seed.G3.sha256===restored.upper_G3_source && seed.G3.completed===restored.source_completed &&
    restored.source_completed===230 && restored.source_total===328 && step.source_path==='section-021' &&
    step.parent===seed.parent && step.x===seed.x && step.G3===high.by_rule.G3.state_sha256 &&
    step.G5===high.by_rule.G5.state_sha256,'Different source or continuation geometry');
  const qs=['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'];
  function section(row) {
    check(row.h_mm===c.h_mm,'Different wall thickness');
    for (const [rule,n] of [['G3',328],['G5',556]]) {
      const s=row.by_rule[rule];
      check(s.source_blocks===n && s.original_M11_F15_plus_24_source && s.section_g_inf<2e-5 &&
        s.fixed_section_positive && s.minimum_fixed_eigenvalue>0,'Incomplete stationary section '+rule);
    }
    for (const q of qs) {
      const r=row.physical_response[q], a=row.by_rule.G3.source_observables[q], b=row.by_rule.G5.source_observables[q];
      const delta=Math.abs(a-b), rel=delta/Math.abs(b);
      check(r.G3===a && r.G5===b && r.absolute_difference===delta && r.relative_to_G5===rel &&
        r.passes_2pct===(rel<=.02),'Changed measured source comparison '+q);
    }
    return {C_mm:row.C_mm,force_interval_N:row.measured_force_interval_N,slope_interval_N_per_mm:row.measured_slope_interval_N_per_mm,
      physical_response:row.physical_response,passing:qs.filter(q=>row.physical_response[q].passes_2pct).length,
      by_rule:row.by_rule};
  }
  const thick_comparisons={};
  for (const [i,q] of qs.entries()) {
    const name=['U_J','Um_J','Ub_J','mid_abs','exterior_abs','interior_abs'][i];
    const a=thick.by_rule.G3[name],b=thick.by_rule.G5[name],abs=Math.abs(a-b),rel=abs/Math.abs(b);
    check([a,b,rel].every(Number.isFinite),'Missing thick-wall measurement '+q);
    thick_comparisons[q]={G3:a,G5:b,absolute_difference:abs,relative_to_G5:rel,passes_2pct:rel<=.02};
  }
  return {schema:plan.schema,degree:45,K:65,M:11,physical_columns:c.physical_columns,fixed_C_and_S_directions:c.fixed_C_and_S_directions,
    fold:center,neighboring_space_h:previous.adjacent_M9_M11_h,neighboring_space_C:previous.adjacent_M9_M11_C,
    thick_wall:{minimum:thick.local_minimum,physical_response:thick_comparisons,by_rule:thick.by_rule},
    thin_wall:{h_mm:c.h_mm,lower:section(low),minimum:section(mid),upper:section(high),restored_upper:restored,
      continuation:step},neighboring_walls_measured_in_this_space:true,reader_archive:plan.reader_archive,
    source_archive:actual.producer,new_source_integrations:0,new_equilibria:0};
}

const base = process.argv[2] || '.';
const plan = JSON.parse(fs.readFileSync(path.join(base,'parameters/a45_M11_both_measured_neighbor_walls_and_three_thin_sections_4f20805d.json'),'utf8'));
const data = Object.fromEntries(Object.entries(plan.sources).map(([key, source]) => {
  const bytes = fs.readFileSync(path.join(base,source.path));
  if (bytes.length !== source.bytes || createHash('sha256').update(bytes).digest('hex') !== source.sha256)
    throw Error('Changed original source '+source.path);
  return [key,JSON.parse(bytes)];
}));
process.stdout.write(JSON.stringify(receive(plan,data),null,2)+'\n');
