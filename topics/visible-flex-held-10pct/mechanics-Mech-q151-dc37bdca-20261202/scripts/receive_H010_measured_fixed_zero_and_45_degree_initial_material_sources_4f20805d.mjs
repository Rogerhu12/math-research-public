import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {receive} from './receive_H010_measured_fixed_zero_and_45_degree_controls_4f20805d.mjs';

function initialMaterialSources(plan, read, result){
  const controls=[];
  for(const item of plan.cases){
    const report=result.cases.find(c=>c.degree===item.degree);
    const summary=read(item.summary);
    for(const row of report.rows){
      const source=read(row.source);
      const {original_x,original_source_document,...g3}=source.G3_initial_source;
      const {original_x:originalG5,original_source_document:sourceG5,...g5}=source.G5_initial_source;
      if(original_x!==row.original_x || originalG5!==row.original_x ||
        JSON.stringify(original_source_document)!==JSON.stringify(sourceG5))throw Error('Different initial material source');
      const measured={degree:item.degree,index:row.index,fixed_section_contract:source.state.contract,
        original_source_document,G3:g3,G5:g5,initial_projections:source.initial_projections};
      const initial=tag=>({original_x,...measured[tag],original_source_document});
      const state={
        original_x:row.original_x, original_predecessor_x:row.original_predecessor_x,
        actual_original_source:original_source_document,
        contract:measured.fixed_section_contract, current:row.field, original_response:row.original_response,
        qualified:true, sources:row.sources, response:summary.results[row.index]
      };
      const restored={control:row.index,state,G3_initial_source:initial('G3'),
        G5_initial_source:initial('G5'),initial_projections:measured.initial_projections};
      if(JSON.stringify(restored)!==JSON.stringify(source))throw Error('Changed initial or final material record '+row.index);
      controls.push(measured);
    }
  }
  return {specimen:'H010',thickness_mm:.1,material_spaces:[2985,3045],
    original_source_plan:'parameters/H010_measured_fixed_zero_and_45_degree_controls_4f20805d.json',
    response_reports:result.cases.map(c=>({degree:c.degree,final_fields:'results/source_receipts/H010_fixed'+c.degree+'_actual_material_controls_4f20805d.json',
      original_response_rows:c.source_summary})),controls};
}


const root=path.resolve(process.argv[2] || '.');
const planPath='parameters/H010_measured_fixed_zero_and_45_degree_controls_4f20805d.json';
const plan=JSON.parse(fs.readFileSync(path.join(root,planPath),'utf8'));
function read(ref) {
  if(!/^[a-f0-9]{40}$/.test(ref.ref) || path.isAbsolute(ref.path) || ref.path.split('/').includes('..'))throw Error('Invalid material source');
  const current=path.join(root,ref.path);
  let data=fs.existsSync(current)?fs.readFileSync(current):null;
  const matches=b=>b && b.length===ref.bytes && createHash('sha256').update(b).digest('hex')===ref.sha256;
  if(!matches(data)) data=execFileSync('git',['show',ref.ref+':./'+ref.path],{cwd:root,maxBuffer:100000});
  if(!matches(data))throw Error('Changed material source '+ref.path);
  return JSON.parse(data);
}
const result=initialMaterialSources(plan,read,receive(plan,read));
fs.writeFileSync(path.join(root,'results/source_receipts/H010_measured_fixed_zero_and_45_degree_initial_material_sources_4f20805d.json'),JSON.stringify(result)+'\n');
