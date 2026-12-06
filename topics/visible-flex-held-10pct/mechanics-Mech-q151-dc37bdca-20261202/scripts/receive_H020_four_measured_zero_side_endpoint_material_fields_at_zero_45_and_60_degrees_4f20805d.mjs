import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

function materialResponses(plan,read){
  const check=(ok,msg)=>{if(!ok)throw Error(msg)};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const columns=['first','second','abs_difference','relative_to_second','passes_2pct','zero_denominator'];
  const compact=axis=>Object.fromEntries(Object.entries(axis).map(([metric,v])=>{
    check(same(Object.keys(v),columns),'Different comparison columns');
    return [metric,columns.map(k=>v[k])];
  }));
  const recover=axis=>Object.fromEntries(Object.entries(axis).map(([metric,v])=>[metric,Object.fromEntries(columns.map((k,j)=>[k,v[j]]))]));
  const rules={},cases=[];
  for(const input of plan.cases){
    const doc=read(input.response),accepted=read(input.accepted);
    const original=input.degree===0?accepted.rows.find(r=>r.index===input.control).field_sha256:input.degree===45?accepted.stationary_field.x_sha256:accepted.actual_corrected_x;
    check(original===doc.actual_field.x_sha256 && doc.degree===input.degree && doc.h_mm===.2 && doc.full_3037_source_stationarity && doc.actual_field.iteration===6,'Different zero-side fixed material field');
    const axes={source:compact(doc.between_two_integrations),G3:compact(doc.original_2985_to_3045.G3),G5:compact(doc.original_2985_to_3045.G5)};
    check(same(recover(axes.source),doc.between_two_integrations) && same(recover(axes.G3),doc.original_2985_to_3045.G3) && same(recover(axes.G5),doc.original_2985_to_3045.G5),'Changed material response comparisons');
    const measured={};
    for(const [tag,values] of Object.entries(doc.measured_sources)){
      const force=values.current_force_provenance,{rule,...coverage}=force.coverage;
      if(!(tag in rules))rules[tag]=rule;
      check(same(rules[tag],rule) && coverage.blocks===({G3:328,G5:556})[tag],'Different source rule or block count');
      measured[tag]={...values,current_force_provenance:{...force,coverage}};
      const rebuilt={...measured[tag],current_force_provenance:{...force,coverage:{rule:rules[tag],...coverage}}};
      check(same(rebuilt,values),'Different current material measurements');
    }
    const field={...doc};
    for(const k of ['measured_sources','original_2985_to_3045','between_two_integrations']) delete field[k];
    cases.push({control:input.control,field,measured_sources:measured,comparisons:axes,accepted_response:input.accepted});
  }
  return {schema:'q151_H020_four_stationary_material_responses_at_the_zero_side_v1',source_rules:rules,comparison_columns:columns,cases};
}
const base=path.resolve(process.argv[2] || '.');
const git=(args,options={})=>execFileSync('git',['-C',base,...args],options);
const prefix=git(['rev-parse','--show-prefix'],{encoding:'utf8'}).trimEnd();
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/H020_four_measured_zero_side_endpoint_material_fields_at_zero_45_and_60_degrees_4f20805d.json'),'utf8'));
for(const commit of new Set(plan.cases.flatMap(c=>[c.response.ref,c.accepted.ref]))) {
  if(!/^[0-9a-f]{40}$/.test(commit)) throw new Error('Invalid source commit');
  try {git(['cat-file','-e',commit+'^{commit}'],{stdio:'ignore'});}
  catch {git(['fetch','--no-tags','--depth=1','origin',commit]);}
}
const result=materialResponses(plan,ref=>{
  const name=ref.ref+':'+prefix+ref.path;
  if(ref.git_blob && git(['rev-parse',name],{encoding:'utf8'}).trim()!==ref.git_blob) throw new Error('Different original Git object');
  const raw=git(['show',name],{maxBuffer:100000});
  if(raw.length!==ref.bytes || crypto.createHash('sha256').update(raw).digest('hex')!==ref.sha256) throw new Error('Different source field document');
  return JSON.parse(raw);
});
fs.writeFileSync(path.join(base,'results/source_receipts/H020_four_measured_zero_side_endpoint_material_fields_at_zero_45_and_60_degrees_4f20805d.json'),JSON.stringify(result)+'\n');
