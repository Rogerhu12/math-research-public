import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';

function receive(p,d) {
  const check=(ok,msg)=>{if(!ok)throw Error(msg)};
  const quantities=['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'];
  function ordered(x,initial) {
    let prior=initial;
    return x.trials.map(row=>{
      check(row.parent.length===4 && row.parent.every((v,i)=>v===prior[i]) &&
            row.state.endsWith('/'+row.npz_sha256+'.npz') && row.source_blocks===({3:328,5:556})[row.order] &&
            row.fixed_lambda_min>0 && row.minimum_fixed_section_resolved && row.physical_observables.min_area_ratio>0,
            'Different recorded source or continuation parent');
      prior=[row.npz_sha256,row.x_sha256,row.h_mm,row.C_mm];
      return {order:row.order,state:row.npz_sha256,x:row.x_sha256,h_mm:row.h_mm,C_mm:row.C_mm,
        relaxed_r_N:row.relaxed_r_N,k_N_per_mm:row.k_N_per_mm,source_blocks:row.source_blocks};
    });
  }
  for (const [i,item] of [d.thirty,d.fortyfive].entries()) {
    const rec=d.registration.cases[i], sig=p.sources[i===0?'thirty':'fortyfive'], file=sig.path.split('/').pop();
    check(d.manifest.outputs[file].sha256===sig.sha256 && rec.output===file && item.degree===[30,45][i] &&
      item.K===rec.K && item.M===rec.M && item.physical_dimension===rec.model_size && item.fixed_section_dimension===rec.fixed_dimension &&
      Object.entries(item.archive).every(([k,v])=>rec[k]===v) && item.converged_critical_h_mm===null,'Different archive receipt');
  }
  const t=d.thirty,m=d.fortyfive,base=d.old,first=t.trials[0].parent;
  check(first[2]===t.original_input.starting_h_mm && first[3]===t.original_input.starting_C_mm &&
    t.status==='partial_source' && t.trials.length===3 && t.local_fold_h_mm===null && Object.keys(t.centers).length===0 &&
    t['incomplete.json'].contents.status==='time_budget','Different 30 degree starting section or stop');
  const stages=ordered(t,first), partial=t.source_cursors.filter(s=>s.completed<s.total);
  check(partial.length===1 && partial[0].path==='points/center-G3-04/G3/states/blocks/full_section/index.json' &&
    partial[0].completed===50 && partial[0].total===328,'Different partial 30 degree tangent');
  const start=m.original_input.fields.G5, chain=ordered(m,[start.npz_sha256,start.x_sha256,start.h_mm,start.C_mm]);
  check(m.status==='two_source_local_fold_candidates' && !m.side_validation_complete &&
    !m.displacement_space_convergence_verified && chain.length===3 &&
    m.centers.G3.npz_sha256===chain[1].state && m.centers.G5.npz_sha256===chain[2].state &&
    m.centers.G5.parent[0]===m.centers.G3.npz_sha256 && m.local_fold_h_mm===m.centers.G5.h_mm &&
    m.local_fold_h_mm===m.centers.G3.h_mm,'Different 45 degree coupled-center chain');
  function compare(a,b) {
    const delta=Math.abs(b-a),rel=delta/Math.abs(b);
    return {M9:a,M11:b,absolute_difference:delta,relative_to_M11:rel,within_2pct:rel<=.02};
  }
  const measured={}, adjacent={};
  for (const rule of ['G3','G5']) {
    const hi=m.centers[rule],lo=base.centers[rule],origin=m.original_input.fields[rule];
    check(origin.original_state===lo.npz_sha256 && origin.original_x===lo.x_sha256 && hi.physical_rank.fold_rank_resolved &&
      hi.physical_rank.transverse_dr_dh && hi.physical_rank.transverse_dk_dC && hi.actual_derivative_tests.richardson.length===2 &&
      m.local_source_linear_h_envelope_mm[0]<=hi.h_mm && hi.h_mm<=m.local_source_linear_h_envelope_mm[1],
      'Different center field, source Jacobian or uncertainty');
    measured[rule]={state:hi.npz_sha256,member:hi.state,x:hi.x_sha256,h_mm:hi.h_mm,C_mm:hi.C_mm,
      relaxed_r_N:hi.relaxed_r_N,k_N_per_mm:hi.k_N_per_mm,dr_dh_N_per_mm:hi.dr_dh_N_per_mm,
      dk_dC_N_per_mm2:hi.dk_dC_N_per_mm2,dk_dh_N_per_mm2:hi.dk_dh_N_per_mm2,
      linear_h_C_resolution_mm:hi.linear_h_C_resolution_mm,source_force_error_N:hi.source_force_error_N,
      source_blocks:hi.source_blocks,fixed_lambda_min:hi.fixed_lambda_min,section_g_inf:hi.section_g_inf,
      physical_observables:hi.physical_observables,resolved_physical_rank:hi.physical_rank};
    adjacent[rule]={};
    for(const key of ['h_mm','C_mm',...quantities]) {
      const observed=m.adjacent_M9_M11_fold[rule][key], phys=quantities.includes(key);
      const v=compare(phys?lo.physical_observables[key]:lo[key],phys?hi.physical_observables[key]:hi[key]);
      check(Object.entries(v).every(([k,z])=>observed[k]===z),'Different adjacent fold comparison for '+key);
      adjacent[rule][key]=v;
    }
  }
  return {alpha45:{degree:45,K:65,M:11,physical:4524,fixed_C_S:4516,producer:m.archive,contract:m.contract,
    local_fold_h_mm:m.local_fold_h_mm,linear_h_envelope_mm:m.local_source_linear_h_envelope_mm,center:measured,
    source_continuation:chain,adjacent_M9_M11_centers:adjacent,embedded_M9_center_at_same_h_C:m.original_input.comparisons,
    side_validation_complete:false,all_adjacent_engineering_responses_pass:false,converged_critical_h_mm:null},
    alpha30:{degree:30,K:81,M:9,physical:4656,fixed_C_S:4648,producer:t.archive,contract:t.contract,
      original_middle:first,source_continuation:stages,partial_section:partial[0],remaining_H_blocks:partial[0].total-partial[0].completed,
      local_fold_h_mm:null,converged_critical_h_mm:null},new_material_integrals:0};
}

const base = process.argv[2] || '.';
const p = JSON.parse(fs.readFileSync(path.join(base,'parameters/a45_M11_actual_fold_and_a30_three_K81_trials_before_fourth_source_4f20805d.json'),'utf8'));
const d = Object.fromEntries(Object.entries(p.sources).map(([key,source])=>{
  const file = path.join(base,source.path);
  const raw = fs.existsSync(file) ? fs.readFileSync(file) :
    execFileSync('git',['-C',base,'show',source.ref+':./'+source.path],{maxBuffer:100000});
  if (raw.length !== source.bytes || createHash('sha256').update(raw).digest('hex') !== source.sha256) throw Error('Changed '+source.path);
  return [key,JSON.parse(raw)];
}));
process.stdout.write(JSON.stringify(receive(p,d),null,2)+'\n');
