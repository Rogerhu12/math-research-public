import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

function receive(plan,data) {
  function check(ok,what){if(!ok) throw Error('Source mismatch: '+what);}
  const manifest=data['run.json'], readout=data['output/measured_fold_and_two_thickness_sources.json'];
  const fold=data['output/a30/actual_M11_fold_and_retained_material_sections.json'];
  const wall=data['output/a90/actual_M13_second_positive_wall_and_connected_sources.json'];
  const oldFold=data.prior_30.cases.find(x=>x.degree===30),oldPair=data.prior_90;
  check(manifest.solver_step==='success' && Number(manifest.run_id)===plan.official_archives[0].run_id,'reader');
  for(const [role,doc] of Object.entries({a30:fold,a90:wall})){
    const registration=data.reader_registration[role], arch=plan.official_archives.find(a=>a.id===doc.producer.archive_id);
    check(arch&&arch.sha256===registration.archive_sha256&&arch.bytes===registration.archive_bytes&&
      arch.name===registration.archive_name&&arch.head===registration.source_commit&&arch.run_id===registration.run_id&&
      doc.producer.archive_sha256===arch.sha256&&doc.producer.archive_bytes===arch.bytes&&doc.producer.job_id===registration.job_id&&
      readout[role].archive_id===arch.id&&readout[role].success,'official archive '+role);
    for(const member of readout[role].source_files){
      const name=role+'/'+member, source=plan.sources['output/'+name];
      check(source&&manifest.outputs[name].bytes===source.bytes&&manifest.outputs[name].sha256===source.sha256,'original file '+name);
    }
  }
  function fragment(role,record) {
    const key='output/'+role+'/'+record.member,source=plan.sources[key];
    check(source&&source.bytes===record.bytes&&source.sha256===record.sha256,'member '+key);
    return data[key];
  }
  check(fold.K===oldFold.K&&fold.M===11&&oldFold.M===9&&fold.fixed_C_S===5620&&fold.physical===5628&&
    fold.affine_chord===null&&oldFold.local_fold_h_mm===fold.old_fold_h_mm&&fold.source_G3_G5_at_same_h_C,'fold space');
  const centers={},comparisons={},initial={},trials={};
  for(const [label,record] of Object.entries(fold.trials)) trials[label]=fragment('a30',record).npz_sha256;
  for(const rule of ['G3','G5']){
    const center=fragment('a30',fold.measured_centers[rule]), parent=oldFold.by_rule[rule];
    initial[rule]=fragment('a30',fold.initial_sections[rule]);
    const grid=Object.values(fold.source_cursors).map(item=>fragment('a30',item)).find(v=>v.state.checkpoint_sha256===center.npz_sha256);
    const count=rule==='G5'?556:328;
    check(grid&&grid.state.x_sha256===center.x_sha256&&grid.full_section.total===count&&grid.full_section.completed===count&&
      center.h_mm===fold.local_fold_h_mm&&center.section_g_inf<=2e-5&&center.fixed_lambda_min>0&&center.physical_rank.fold_rank_resolved&&
      Object.values(trials).includes(center.npz_sha256),'fold source '+rule);
    centers[rule]={...center,source_blocks:grid.full_section,source_derivative_blocks:grid.directional_derivatives};
    comparisons[rule]={};
    for(const [key,oldKey] of Object.entries({h_mm:'h_mm',C_mm:'C_mm',energy_J:'U_J',membrane_J:'Um_J',bending_J:'Ub_J',mid_abs:'mid_abs',exterior_abs:'exterior_abs',interior_abs:'interior_abs'})){
      const first=parent[oldKey], second=center[key]??center.physical_observables[key], absolute=Math.abs(first-second),rel=absolute/Math.abs(second);
      const measured=fold.adjacent_M9_M11[rule][key];
      check(measured.original_M9===first&&measured.measured_M11===second&&measured.absolute_difference===absolute&&
        measured.relative_to_M11===rel&&measured.passes_2pct===(rel<=.02),'M9 to M11 '+rule+' '+key);
      comparisons[rule][key]=measured;
    }
  }
  check(centers.G3.C_mm===centers.G5.C_mm&&centers.G3.h_mm===centers.G5.h_mm,'same fold controls');
  const well=wall.branches.minimum, target=wall.target, thinner=target.target_h_mm;
  check(oldPair.h_mm===target.original_h_mm&&thinner<oldPair.h_mm&&wall.original_middle===oldPair.common_middle_G5&&
    wall.original_pair[1]===plan.sources.prior_90.sha256&&wall.physical===oldPair.physical_coefficients&&
    wall.fixed_C_S===oldPair.fixed_C_S_dimensions&&wall.original_source.minimum.source_state_sha256===oldPair.roots.well.by_rule.G5.state_sha256&&
    wall.original_source.saddle.source_state_sha256===oldPair.roots.saddle.by_rule.G5.state_sha256,'second thickness parent');
  check(wall.interior[0].parent===wall.original_middle&&wall.interior[0].G5_state===well.common_middle&&
    well.status==='measured_connected_root'&&well.steps.length===2&&wall.two_wall_comparison===null&&!wall.branches.saddle,'second wall status');
  const coverage={}; let previous=well.common_middle;
  for(const [i,step] of well.steps.entries()){
    check(step.parent===previous&&step.accepted,'well predecessor '+i);
    previous=step.state;
  }
  check(previous===well.root.G5_state&&well.root.force_interval_N[0]<=0&&well.root.force_interval_N[1]>=0&&well.root.slope_interval_N_per_mm[0]>0,'minimum classification');
  for(const [name,record] of Object.entries(wall.source_records)){
    const source=fragment('a90',record), orders={};
    for(const rule of ['G3','G5']){
      const state=Object.values(source.latest_states).find(v=>v.order===Number(rule.slice(1)));
      const cursor=Object.values(source.source_cursors).find(v=>v.member.includes('/'+rule+'/'));
      if(!state&&!cursor)continue;
      check(cursor&&cursor.total===(rule==='G3'?328:556),'section blocks '+name+' '+rule);
      if(state)check(state.h_mm===thinner,'state thickness '+name);
      if(name==='minimum-M13-thinner-02'){
        const root=well.root.by_rule[rule];
        check(state&&cursor.completed===cursor.total&&state.checkpoint_sha256===root.state_sha256&&
          state.x_sha256===root.x_sha256&&root.fixed_section_positive&&root.fixed_lambda_min>0&&
          root.k_N_per_mm>0&&root.section_g_inf<=2e-5,'accepted root '+rule);
      }
      orders[rule]={state:state||null,section:cursor};
    }
    coverage[name]=orders;
  }
  const partial=coverage['saddle-M13-thinner-01'];
  check(partial.G3.section.completed===328&&partial.G5.section.completed===537,'saddle saved source');
  return {a30:{degree:30,K:fold.K,angular_modes:[oldFold.M,fold.M],physical:fold.physical,fixed_C_S:fold.fixed_C_S,
    h_mm:centers.G5.h_mm,C_mm:centers.G5.C_mm,source_h_envelope_mm:fold.local_source_linear_h_envelope_mm,
    adjacent_M9_to_M11:comparisons,centers,trial_states:trials,initial_sections:initial,space_converged_h_mm:null},
    a90:{degree:90,M:13,physical:wall.physical,fixed_C_S:wall.fixed_C_S,prior_h_mm:oldPair.h_mm,
      old_pair_G5:oldPair.by_rule.G5.saddle_minus_well,old_ratio:oldPair.by_rule.G5.whole_family_ratio,target_h_mm:thinner,
      source_parent:wall.original_middle,common_middle:wall.interior[0],minimum:well,source_coverage:coverage,
      saddle:null,remaining_G5_blocks:partial.G5.section.total-partial.G5.section.completed,barrier_J:null,whole_family_ratio:null},
    original_archives:plan.official_archives,new_equilibria:0,new_material_integrations:0};
}

const base = process.argv[2] || '.';
const plan = JSON.parse(fs.readFileSync(path.join(base,'parameters/a30_M11_measured_fold_and_a90_M13_second_thickness_minimum_and_saddle_source_4f20805d.json'),'utf8'));
const data = Object.fromEntries(Object.entries(plan.sources).map(([key, source]) => {
  const bytes = fs.readFileSync(path.join(base,source.path));
  if (bytes.length !== source.bytes || createHash('sha256').update(bytes).digest('hex') !== source.sha256)
    throw Error('Changed original source '+source.path);
  return [key,JSON.parse(bytes)];
}));
process.stdout.write(JSON.stringify(receive(plan,data),null,2)+'\n');
