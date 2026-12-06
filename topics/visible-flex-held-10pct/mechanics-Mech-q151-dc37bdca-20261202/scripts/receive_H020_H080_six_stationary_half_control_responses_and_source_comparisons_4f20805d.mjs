import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

function receiveMaterialResponses(plan,read){
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const check=(ok,msg)=>{if(!ok)throw Error(msg)};
  const projections=read(plan.projections),parents=read(plan.grouped_responses),accepted=plan.completion_tables.map(read);
  const columns=['first','second','abs_difference','relative_to_second','passes_2pct','zero_denominator'];
  const table=source=>Object.fromEntries(Object.entries(source).map(([metric,entry])=>{
    check(same(Object.keys(entry),columns),'Different measured comparison columns');
    return [metric,columns.map(k=>entry[k])];
  }));
  const expand=source=>Object.fromEntries(Object.entries(source).map(([metric,row])=>[metric,Object.fromEntries(columns.map((k,i)=>[k,row[i]]))]));
  const xrows=[],sweeps={},diameter_rows=[];
  for(const ref of plan.responses){
    const doc=read(ref),angle=doc.degree;
    check(angle===ref.degree && doc.full_3037_source_stationarity,'Different selected stationary material field');
    if(ref.body===plan.grouped_body){
      check(same(parents.responses[String(angle)],doc) && ['G3','G5'].every(tag=>accepted[1].by_angle[angle][tag].total_J===doc.measured_sources[tag].total_J),'Different consolidated measured response');
      diameter_rows.push({degree:angle,field:doc.actual_field,responses_key:String(angle)});
      continue;
    }
    check(JSON.stringify(accepted[0]).includes(doc.actual_field.x_sha256),'Different published half-amplitude endpoint');
    const field={...doc},provenance={},observers={};
    for(const name of ['measured_sources','held_and_midpoint_comparison','between_two_integrations']) delete field[name];
    for(const tag of ['G3','G5']){
      const raw=doc.measured_sources[tag],held=projections.by_angle[angle][tag];
      const {shared_sweep,...local}=raw.current_force_provenance;
      if(!(tag in sweeps))sweeps[tag]=shared_sweep;
      check(same(sweeps[tag],shared_sweep),'Changed shared material sweep');
      provenance[tag]=local;
      observers[tag]={...held,current_force_provenance:{shared_sweep:sweeps[tag],...local}};
      check(same(raw,observers[tag]),'Different current force provenance or stationary observations');
    }
    const axes={source:table(doc.between_two_integrations),G3:table(doc.held_and_midpoint_comparison.G3),G5:table(doc.held_and_midpoint_comparison.G5)};
    check(same(expand(axes.source),doc.between_two_integrations) && same(expand(axes.G3),doc.held_and_midpoint_comparison.G3) && same(expand(axes.G5),doc.held_and_midpoint_comparison.G5),'Changed material response comparison');
    xrows.push({field,fixed_control_observations_key:String(angle),current_force:provenance,comparisons:axes});
  }
  return {schema:'q151_six_measured_fixed_half_responses_v1',source_rules:sweeps,comparison_columns:columns,[plan.projected_body]:{measured_source_observations:plan.projections,cases:xrows},[plan.grouped_body]:{complete_measured_responses:plan.grouped_responses,cases:diameter_rows},stationary_response_tables:plan.completion_tables};
}
const base=path.resolve(process.argv[2] || '.');
const git=(args,options={})=>execFileSync('git',['-C',base,...args],options);
const prefix=git(['rev-parse','--show-prefix'],{encoding:'utf8'}).trimEnd();
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/H020_H080_six_stationary_half_control_responses_and_source_comparisons_4f20805d.json'),'utf8'));
for(const commit of new Set([...plan.responses,...plan.completion_tables,plan.projections,plan.grouped_responses].map(s=>s.ref))) {
  if(!/^[0-9a-f]{40}$/.test(commit)) throw new Error('Invalid source commit');
  try {git(['cat-file','-e',commit+'^{commit}'],{stdio:'ignore'});}
  catch {git(['fetch','--no-tags','--depth=1','origin',commit]);}
}
const result=receiveMaterialResponses(plan,ref=>{
  const name=ref.ref+':'+prefix+ref.path;
  if(ref.git_blob && git(['rev-parse',name],{encoding:'utf8'}).trim()!==ref.git_blob) throw new Error('Different original Git object');
  const raw=git(['show',name],{maxBuffer:100000});
  if(raw.length!==ref.bytes || crypto.createHash('sha256').update(raw).digest('hex')!==ref.sha256) throw new Error('Different source field document');
  return JSON.parse(raw);
});
fs.writeFileSync(path.join(base,'results/source_receipts/H020_H080_six_stationary_half_control_responses_and_source_comparisons_4f20805d.json'),JSON.stringify(result)+'\n');
