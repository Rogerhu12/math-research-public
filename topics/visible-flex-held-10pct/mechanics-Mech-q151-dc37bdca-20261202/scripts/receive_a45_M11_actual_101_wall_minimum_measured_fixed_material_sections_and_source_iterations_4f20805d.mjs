import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

function collectSectionHistories(plan,read){
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const check=(ok,msg)=>{if(!ok)throw Error(msg)};
  const root=read(plan.measured_branch),columns=[],rules={},shared={};
  const keys=['K','M','angle_deg','fixed_section_D_sha256','material_phase_dictionary','mode','native_grid','natural_C_mm','one_mm_radial_lift_sha256','original_ring_q','profile_contract','reference_seed_h_mm','solver_tolerances','source_sha256','schema'];
  function record(value){
    const names=Object.keys(value);let j=columns.findIndex(a=>same(a,names));
    if(j<0){j=columns.length;columns.push(names);}
    const vs=Object.values(value);
    check(same(Object.fromEntries(columns[j].map((k,i)=>[k,vs[i]])),value),'Changed measured iteration');
    return {layout:j,values:vs};
  }
  const sections=[];
  for(const ref of plan.histories){
    const d=read(ref),tag='G'+d.order;
    const m=plan.steps_key.split('.').reduce((value,key)=>value[key],root).map(step=>(step.measurement??step).by_rule?.[tag]).find(m=>m?.x_sha256===d.x_sha256 && m?.state_sha256===d.checkpoint_sha256);
    check(m && m.status==='solved' && d.status==='solved' && m.C_mm===d.C_mm && m.h_mm===d.h_mm && m.force_N===d.latest_observation.force_N && m.source_observables.energy_J===d.latest_observation.energy_J && same(d.trace.at(-1),d.latest_observation),'Different signed energy section');
    check(d.source_block_coverage.full_section.completed_blocks===({G3:328,G5:556})[tag],'Incomplete source gradient or Hessian');
    const common=Object.fromEntries(keys.map(k=>[k,d[k]]));
    if(!sections.length)Object.assign(shared,common);
    check(same(shared,common),'Different material space or source operator in the same branch');
    if(!(tag in rules))rules[tag]=d.axes;
    check(same(rules[tag],d.axes),'Different material quadrature');
    const field={...d};
    for(const k of [...keys,'axes','latest_observation','trace','source_gradient_pre_relaxations'])delete field[k];
    const relaxations=d.source_gradient_pre_relaxations.map(r=>{
      const {history,...search}=r;
      return {search,steps:history.map(record)};
    });
    sections.push({section:ref.section,source:tag,field,section_observations:d.trace.map(record),source_gradient_relaxations:relaxations});
  }
  return {schema:'q151_fixed_material_fold_section_iteration_measurements_v1',branch:plan.role,measured_branch:plan.measured_branch,material_space:shared,quadrature:rules,observation_columns:columns,final_observation:'last row of section_observations',sections};
}
const base=path.resolve(process.argv[2] || '.');
const git=(args,options={})=>execFileSync('git',['-C',base,...args],options);
const prefix=git(['rev-parse','--show-prefix'],{encoding:'utf8'}).trimEnd();
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/a45_M11_actual_101_wall_minimum_measured_fixed_material_sections_and_source_iterations_4f20805d.json'),'utf8'));
for(const commit of new Set([plan.measured_branch,...plan.histories].map(s=>s.ref))) {
  if(!/^[0-9a-f]{40}$/.test(commit)) throw new Error('Invalid source commit');
  try {git(['cat-file','-e',commit+'^{commit}'],{stdio:'ignore'});}
  catch {git(['fetch','--no-tags','--depth=1','origin',commit]);}
}
const result=collectSectionHistories(plan,ref=>{
  const name=ref.ref+':'+prefix+ref.path;
  if(ref.git_blob && git(['rev-parse',name],{encoding:'utf8'}).trim()!==ref.git_blob) throw new Error('Different original Git object');
  const raw=git(['show',name],{maxBuffer:100000});
  if(raw.length!==ref.bytes || crypto.createHash('sha256').update(raw).digest('hex')!==ref.sha256) throw new Error('Different source field document');
  return JSON.parse(raw);
});
fs.writeFileSync(path.join(base,'results/source_receipts/a45_M11_actual_101_wall_minimum_measured_fixed_material_sections_and_source_iterations_4f20805d.json'),JSON.stringify(result)+'\n');
