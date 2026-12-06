import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

function receiveFreePhaseFields(plan,read){
  const check=(ok,msg)=>{if(!ok)throw Error(msg)};
  const same=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const commonKeys=['natural_reference_producer','source_restoration','geometry_producer','geometry_restoration','fixed_dictionary_chart','explicit_native_frame','n_coeff','source_equilibrium_h_mm','first_equilibrium_reused','degrees','physical_rules','exact_runtime_selection','accepted_natural_tensors_recomputed','accepted_natural_eigendecompositions_recomputed','accepted_geometry_audits_repeated','fine_history_has_own_actual_parents'];
  const shared={},modelFamilies={},rows=[];
  for(const c of plan.cases){
    const s=read(c.source),point=read(c.original_point),owner=read(c.ownership),response=read(c.response);
    check(owner.archive.label===c.body && owner.point_document_sha256===c.original_point.sha256 && same(point.field,owner.original_field) && point.field.x_sha256===response.original_field && point.h_mm===s.h_mm && point.degree===response.degree && point.contract===s.contract && point.source_stationarity_both && response.same_field_two_source_stationarity,'Different own fine-history point or material response');
    const common=Object.fromEntries(commonKeys.map(k=>[k,s[k]]));
    if(!rows.length)Object.assign(shared,common);
    check(same(shared,common),'Different geometry, reference recovery, or source axes');
    const model={operators:s.operators,dictionary_replay_diagnostics:s.dictionary_replay_diagnostics};
    if(!(s.size in modelFamilies))modelFamilies[s.size]=model;
    check(same(modelFamilies[s.size],model),'Different material operators for the registered body');
    const specific=Object.fromEntries(Object.entries(s).filter(([k])=>!(k in shared) && !(k in model)));
    const reconstruct=k=> k in shared?shared[k]:k in model?modelFamilies[s.size][k]:specific[k];
    check(same(s,Object.fromEntries(Object.keys(s).map(k=>[k,reconstruct(k)]))),'Different source field registration');
    rows.push({body:c.body,material_source:specific,original_point:point,ownership:c.ownership,measured_response:c.response});
  }
  return {schema:'q151_five_free_phase_torque_controls_and_their_original_material_sources_v1',shared_geometry_and_integration:shared,material_operators_by_size:modelFamilies,controls:rows};
}
const base=path.resolve(process.argv[2] || '.');
const git=(args,options={})=>execFileSync('git',['-C',base,...args],options);
const prefix=git(['rev-parse','--show-prefix'],{encoding:'utf8'}).trimEnd();
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/five_free_phase_torque_controls_and_their_original_material_source_fields_4f20805d.json'),'utf8'));
for(const commit of new Set(plan.cases.flatMap(c=>[c.source.ref,c.original_point.ref,c.ownership.ref,c.response.ref]))) {
  if(!/^[0-9a-f]{40}$/.test(commit)) throw new Error('Invalid source commit');
  try {git(['cat-file','-e',commit+'^{commit}'],{stdio:'ignore'});}
  catch {git(['fetch','--no-tags','--depth=1','origin',commit]);}
}
const result=receiveFreePhaseFields(plan,ref=>{
  const name=ref.ref+':'+prefix+ref.path;
  if(ref.git_blob && git(['rev-parse',name],{encoding:'utf8'}).trim()!==ref.git_blob) throw new Error('Different original Git object');
  const raw=git(['show',name],{maxBuffer:100000});
  if(raw.length!==ref.bytes || crypto.createHash('sha256').update(raw).digest('hex')!==ref.sha256) throw new Error('Different source field document');
  return JSON.parse(raw);
});
const material={...result,controls:result.controls.map(({original_point,...row})=>row)};
const peaks={schema:"q151_free_phase_five_observed_torque_controls",controls:result.controls.map(r=>({body:r.body,point:r.original_point}))};
for(const [name,data] of [["five_free_phase_torque_controls_and_their_original_material_source_fields_4f20805d",material],["five_free_phase_torque_controls_original_stresses_energies_and_loads_4f20805d",peaks]])
  fs.writeFileSync(path.join(base,"results/source_receipts/"+name+".json"),JSON.stringify(data)+"\n");
