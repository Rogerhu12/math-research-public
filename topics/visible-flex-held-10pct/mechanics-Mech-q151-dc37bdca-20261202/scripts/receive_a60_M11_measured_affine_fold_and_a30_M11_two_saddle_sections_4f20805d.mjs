import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function receive(plan, d) {
  const {run, reader, fold, prior60, saddle, prior30well} = d;
  const check = (truth,message) => { if (!truth) throw Error(message); };
  check(run.source_recovery==='success' && run.solver_step==='success' &&
    run.job.args.includes(plan.sources.reader.sha256) && run.source_sha===plan.sources.reader.ref &&
    run.run_id==='47639361083','Different source reader');
  for (const k of ['fold','saddle','centerG3','centerG5','same_middle_M11','saddle-M11-01','saddle-M11-02','saddle-M11-03']) {
    const src=plan.sources[k], rel=src.path.split('/output/')[1], meta=run.outputs[rel];
    check(meta.bytes===src.bytes && meta.sha256===src.sha256,'Changed originally published member '+k);
  }
  for (const [key,producer] of [['a60',fold.producer],['a30',saddle]]) {
    const p=reader[key], a=plan.archives[key];
    check(producer.archive_id===a.id && producer.archive_sha256===a.sha256 && producer.archive_bytes===a.bytes &&
      p.archive_name===a.name && p.archive_id===a.id && p.run_id===producer.run_id && p.job_id===producer.job_id &&
      p.archive_bytes===a.bytes && p.archive_sha256===a.sha256,'Different original solver archive '+key);
  }
  const prior=prior60.a60, six=['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'];
  check(fold.K===65 && fold.M===11 && fold.degree===60 && fold.physical===4525 && fold.fixed_C_S===4516 &&
    prior.K===65 && prior.M===9 && prior.angle_deg===60 && prior.physical===3745 && prior.fixed_CS===3736 &&
    fold.affine_chord===prior.original_affine_chord && fold.old_fold_h_mm===prior.h_mm && fold.old_fold_C_mm===prior.C_mm &&
    fold.status==='two_source_local_fold_candidates' && fold.source_G3_G5_at_same_h_C, 'Changed affine fold space');
  function comparison(a,b) {
    check(Number.isFinite(a)&&Number.isFinite(b)&&b!==0,'Undefined comparison');
    const delta=Math.abs(a-b), rel=delta/Math.abs(b);
    return {absolute_difference:delta,relative_to_fine:rel,passes_2pct:rel<=.02};
  }
  const centers={},source={};
  for (const [rule,n] of [['G3',328],['G5',556]]) {
    const row=d['center'+rule], old=prior.by_rule[rule], witness=fold.measured_centers[rule];
    check(plan.sources['center'+rule].sha256===witness.sha256 && plan.sources['center'+rule].bytes===witness.bytes &&
      row.state.endsWith(row.npz_sha256+'.npz') && row.h_mm===fold.local_fold_h_mm && row.order===Number(rule.slice(1)) &&
      row.directional_blocks.directional_derivatives.completed_blocks===n && row.physical_rank.fold_rank_resolved &&
      row.fixed_lambda_min>0 && row.section_g_inf<=2e-5 && row.physical_rank.transverse_dr_dh &&
      row.physical_rank.transverse_dk_dC && row.full_tangent.H_sha256.length===64 &&
      Number.isFinite(row.relaxed_r_N) && Number.isFinite(row.k_N_per_mm) && row.source_force_error_N>=0 &&
      row.full_tangent.replay.projected_inf===row.section_g_inf,'Incomplete measured fold '+rule);
    for (const q of ['h_mm','C_mm',...six]) {
      const a=old.physical_observables[q]??old[q], b=row.physical_observables[q]??row[q], measured=fold.adjacent_M9_M11[rule][q],
        checked=comparison(a,b);
      check(a===measured.original_M9 && b===measured.measured_M11 &&
        checked.absolute_difference===measured.absolute_difference && checked.relative_to_fine===measured.relative_to_M11 &&
        checked.passes_2pct===measured.passes_2pct,'Changed adjacent-space comparison '+rule+'/'+q);
    }
    centers[rule]=row;
  }
  check(centers.G3.h_mm===centers.G5.h_mm && centers.G3.C_mm===centers.G5.C_mm &&
    fold.local_source_linear_h_envelope_mm[0]<=fold.local_fold_h_mm &&
    fold.local_source_linear_h_envelope_mm[1]>=fold.local_fold_h_mm,'Different numerical fold controls');
  for (const q of six) source[q]=comparison(centers.G3.physical_observables[q],centers.G5.physical_observables[q]);
  const branch=saddle.branches.saddle, well=prior30well.branches.minimum.accepted_root;
  check(saddle.physical===5628 && saddle.fixed_C_S===5620 && saddle.h_mm===.00365 &&
    prior30well.h_mm===saddle.h_mm && prior30well.K===81 && prior30well.M===11 && prior30well.angle_deg===30 &&
    plan.sources.prior30well.path===saddle.registered_minimum[0] && plan.sources.prior30well.sha256===saddle.registered_minimum[1] &&
    branch.common_middle===well.from_same_M11_middle && branch.common_middle===saddle.interior[0].G5_state &&
    branch.common_middle===prior30well.shared_middle.measurement.by_rule.G5.state_sha256 &&
    well.radial_sign===1 && well.source_state===well.measurement.by_rule.G5.state_sha256 &&
    saddle.accepted_pair===null && saddle.two_measured_endpoints===null && branch.root===null &&
    saddle.incomplete.status==='time_budget' && branch.steps.length===2,'Different common-parent saddle continuation');
  const measurements=[];
  let incoming=branch.common_middle;
  for (const [i,point] of ['saddle-M11-01','saddle-M11-02','saddle-M11-03'].entries()) {
    const saved=d[point], getState=(rule)=>saved.latest_states['points/'+point+'/'+rule+'/progress.json'],
      getCursor=(rule)=>saved.source_cursors['points/'+point+'/'+rule+'/states/blocks/full_section/index.json'];
    const g3=getState('G3'),g5=getState('G5'),c3=getCursor('G3'),c5=getCursor('G5');
    check(saddle.source_records[point].sha256===plan.sources[point].sha256 &&
      g3.h_mm===saddle.h_mm && g5.h_mm===saddle.h_mm && g3.C_mm===g5.C_mm &&
      g3.parent.state_sha256===incoming && g5.parent.state_sha256===g3.checkpoint_sha256 &&
      c3.completed===328 && c3.total===328 && c5.total===556,'Different saved branch section '+point);
    if(i<2){
      const step=branch.steps[i];
      check(step.accepted && step.C_mm===g5.C_mm && step.parent===incoming && step.state===g5.checkpoint_sha256 &&
        c5.completed===556 && step.slope_interval_N_per_mm.every(v=>v<0) &&
        step.force_interval_N.every(v=>i===0?v<0:v>0),'Different accepted section '+point);
    } else check(c5.completed===552 && g5.status==='assembling_source_section','Different pending source cursor');
    measurements.push({point,C_mm:g5.C_mm,parent:incoming,G3:g3,G5:g5,source_G3:c3,source_G5:c5,
      measured_section:i<2?branch.steps[i]:null});
    incoming=g5.checkpoint_sha256;
  }
  check(saddle.source_records.same_middle_M11.sha256===plan.sources.same_middle_M11.sha256 &&
    d.same_middle_M11.latest_states['points/same_middle_M11/G5/progress.json'].checkpoint_sha256===branch.common_middle,
    'Different retained middle checkpoint');
  return {schema:plan.schema,a60:{K:fold.K,M:fold.M,physical:fold.physical,fixed_C_S:fold.fixed_C_S,
    affine_chord:fold.affine_chord,h_mm:fold.local_fold_h_mm,C_mm:centers.G5.C_mm,
    local_linear_source_h_interval_mm:fold.local_source_linear_h_envelope_mm,centers,
    adjacent_M9_M11:fold.adjacent_M9_M11,source_comparisons:source,neighboring_M11_walls_measured_in_this_receipt:false},
    a30:{K:81,M:11,h_mm:saddle.h_mm,fixed_C_S:saddle.fixed_C_S,common_middle:branch.common_middle,
    accepted_well:{C_mm:well.measurement.C_mm,state:well.source_state,physical_response:well.measurement.physical_response},
    saddle_sections:measurements,remaining_G5_blocks:4,accepted_saddle:null,measured_M11_barrier_J:null},
    original_archives:plan.archives,new_equilibria:0,new_source_integrations:0};
}

const base = process.argv[2] || '.';
const plan = JSON.parse(fs.readFileSync(path.join(base,'parameters/a60_M11_measured_affine_fold_and_a30_M11_two_saddle_sections_4f20805d.json'),'utf8'));
const data = Object.fromEntries(Object.entries(plan.sources).map(([key, source]) => {
  const bytes = fs.readFileSync(path.join(base,source.path));
  if (bytes.length !== source.bytes || createHash('sha256').update(bytes).digest('hex') !== source.sha256)
    throw Error('Changed original source '+source.path);
  return [key,JSON.parse(bytes)];
}));
process.stdout.write(JSON.stringify(receive(plan,data),null,2)+'\n');
