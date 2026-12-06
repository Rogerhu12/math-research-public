import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function receive(p,d) {
  function check(ok, message) { if (!ok) throw Error(message); }
  const mf=d.manifest, prior=d.fold.cases[0], center=prior.by_rule.G5;
  check(String(p.reader_zip.run_id)===mf.run_id && mf.source_sha===p.reader_zip.source_commit &&
    mf.source_recovery==='success' && mf.solver_step==='success' &&
    mf.job.args.includes(p.sources.readerPlan.sha256), 'Different immutable reader');
  check(prior.K===81 && prior.M===9 && prior.degree===30 && prior.physical===4656 && prior.fixed===4648,
    'Different local fold space');
  for (const src of Object.values(p.sources)){
    if(src.member)check(mf.outputs[src.member]?.bytes===src.bytes && mf.outputs[src.member]?.sha256===src.sha256,'Changed original member '+src.member);
  }
  const by_side={};
  function paired(row,c,h) {
    check(row.h_mm===h && row.C_mm===c,'Different measured section');
    const keys=['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'];
    const sources={};
    for(const [rule,blocks] of Object.entries({G3:328,G5:556})){
      const s=row.by_rule[rule];
      check(s.source_blocks===blocks && s.original_F15_plus_24_source && s.fixed_section_positive &&
        s.minimum_fixed_eigenvalue>0 && s.section_g_inf<2e-5,'Incomplete constrained equilibrium '+rule);
      sources[rule]={state_sha256:s.state_sha256,x_sha256:s.x_sha256,index_sha256:s.source_index_sha256,
        source_blocks:s.source_blocks,g_inf:s.section_g_inf,lambda_min:s.minimum_fixed_eigenvalue,
        reaction_N:s.relaxed_force_N,k_N_per_mm:s.k_N_per_mm,observables:s.source_observables};
    }
    for(const key of keys){
      const r=row.physical_response[key], g3=sources.G3.observables[key], g5=sources.G5.observables[key];
      const relative=Math.abs(g3-g5)/Math.abs(g5);
      check(r.G3===g3 && r.G5===g5 && Number.isFinite(relative) && relative===r.relative_to_G5 &&
        r.passes_2pct===(relative<=.02),'Different source comparison '+key);
    }
    return {C_mm:c,h_mm:h,force_interval_N:row.measured_force_interval_N,
      slope_interval_N_per_mm:row.measured_slope_interval_N_per_mm,by_rule:sources,
      source_comparisons:row.physical_response};
  }
  for(const [side,key,ratio,sign] of [['thicker','positive',1.01,1],['thinner','negative',.99,-1]]) {
    const owner='a30_'+side, registered=d['reg_'+side], value=d[key], src=p.sources[key], original=value.producer;
    check(d.readerPlan[owner].registration[1]===p.sources['reg_'+side].sha256 &&
      d.status[owner].sha256===src.sha256 && d.status[owner].archive_sha256===original.archive_sha256,
      'Different registered archive '+side);
    for(const label of ['run_id','job_id','source_commit','archive_id','archive_bytes','archive_sha256'])
      check(original[label]===registered[label],'Different source owner '+label);
    check(value.controls.ratio===ratio && value.controls.degree===30 && value.controls.physical_columns===prior.physical &&
      value.controls.fixed_C_and_S_directions===prior.fixed && value.controls.h_mm===center.h_mm*ratio &&
      value.original_center.C_mm===center.C_mm && value.original_center.h_mm===center.h_mm &&
      value.original_center.x_sha256===center.x_sha256 && value.original_center.state_sha256===center.state &&
      value.original_H_sha256===center.H_sha256, 'Different fold predecessor '+side);
    const min=value.measured_minimum, row=value.local_sections.find(s=>s.C_mm===min.C_mm);
    check(row.parent_state_sha256===center.state && min.measured_reaction_sign===sign &&
      row.measured_reaction_sign===sign && min.measured_force_interval_N.every(n=>n*sign>0) &&
      JSON.stringify(row.measured_force_interval_N)===JSON.stringify(min.measured_force_interval_N),'Different minimum');
    by_side[side]={producer:original,h_over_local_center:ratio,minimum:paired(row,min.C_mm,value.controls.h_mm),
      linear_position_and_quadratic_force_offsets:min.linear_position_and_quadratic_force_offsets};
  }
  const thin=d.negative, low=thin.flanks.lower_C, cursors=thin.original_physical_cursors;
  check(low.C_mm<thin.measured_minimum.C_mm && low.measured_force_interval_N.every(v=>v>0) &&
    low.measured_slope_interval_N_per_mm.every(v=>v<0) && !thin.flanks.upper_C,'Different thin-side lower flank');
  by_side.thinner.lower_flank=paired(low,low.C_mm,thin.controls.h_mm);
  const prefix='points/section-022/G3/', top=cursors[prefix+'progress.json'], full=cursors[prefix+'states/blocks/full_section/index.json'];
  const last='points/section-021/', predecessor=cursors[last+'G5/progress.json'];
  check(top.status==='assembling_source_section' && full.completed<full.total && full.total===328 &&
    top.parent.x_sha256===predecessor.x_sha256 && top.parent.C_mm===predecessor.C_mm &&
    cursors[last+'G3/states/blocks/full_section/index.json'].completed===328 &&
    cursors[last+'G5/states/blocks/full_section/index.json'].completed===556,'Different upper-flank continuation');
  by_side.thinner.upper_flank={accepted:false,trial_C_mm:top.C_mm,parent:top.parent,x_sha256:top.x_sha256,
    checkpoint_sha256:top.checkpoint_sha256,G3_operator:full,G5_operator:null,force_interval_N:null};
  return {degree:30,K:81,M:9,local_center:{h_mm:center.h_mm,C_mm:center.C_mm,x_sha256:center.x_sha256,
    state_sha256:center.state,linear_resolution_h_mm:prior.linear_h_envelope_mm},by_side,
    neighboring_spaces_verified:false,converged_critical_h_mm:null,new_equilibria:0,new_source_integrations:0};
}

const base = process.argv[2] || '.';
const plan = JSON.parse(fs.readFileSync(path.join(base,'parameters/a30_K81_measured_neighboring_wall_reactions_and_thin_lower_flank_4f20805d.json'),'utf8'));
const data = Object.fromEntries(Object.entries(plan.sources).map(([key, source]) => {
  const bytes = fs.readFileSync(path.join(base,source.path));
  if (bytes.length !== source.bytes || createHash('sha256').update(bytes).digest('hex') !== source.sha256)
    throw Error('Changed original source '+source.path);
  return [key,JSON.parse(bytes)];
}));
process.stdout.write(JSON.stringify(receive(plan,data),null,2)+'\n');
