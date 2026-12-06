import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';

function receive(plan,inputs){
  const main=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
  const measures=[...main,'C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm','maximum_surface_abs'];
  const need=(v,label)=>{if(!v)throw Error(label)};
  function compare(left,right,original,label){
    need(Number.isFinite(left)&&Number.isFinite(right),label);
    const abs=Math.abs(left-right),rel=right===0?null:abs/Math.abs(right),pass=rel===null?null:rel<=0.02;
    need(original.first===left && original.second===right && original.abs_difference===abs &&
      original.relative_to_second===rel && original.passes_2pct===pass && original.zero_denominator===(right===0),label);
    return {first:left,second:right,absolute_difference:abs,relative_to_second:rel,within_2pct:pass};
  }
  function value(source,key){
    if(key==='maximum_surface_abs' && source[key]===undefined)
      return Math.max(source.quadrature_mid_abs,source.quadrature_exterior_abs,source.quadrature_interior_abs);
    return source[key];
  }
  const run=inputs.run, cases=[];
  need(Number(run.run_id)===plan.reader_archive.run_id && run.source_sha===plan.reader_archive.source_commit && String(run.attempt)==='1','Reader identity');
  for(const [key,src] of Object.entries(plan.sources)){
    if(key==='run'||key.endsWith('_source')) continue;
    const pub=run.outputs[src.path.split('/output/')[1]];
    need(pub?.bytes===src.bytes && pub.sha256===src.sha256,'Published member '+key);
  }
  for(const [body,accepted] of Object.entries(plan.accepted)){
    const idx=inputs[body], inv=inputs[body+'_members'];
    need(idx.body===body && idx.new_equilibria===0 && idx.new_integrations===0 &&
      idx.archive.archive_sha256===inv.archive.archive_sha256 &&
      JSON.stringify(idx.recovered_stationary_controls)===JSON.stringify(accepted),'Inventory '+body);
    for(const id of accepted){
      const key=body+'_'+id, c=idx.controls[id], r=inputs[key], coarse=inputs[key+'_source'], p=r.original_2985_parent;
      const folder=c.original_response.member.slice(0,c.original_response.member.lastIndexOf('/')+1);
      const x=r.actual_field.x_sha256;
      need(c.qualified && c.response.stationary && c.contract===r.contract && r.degree===c.degree &&
        r.h_mm===idx.h_mm && r.full_3037_source_stationarity && r.physical_coefficients===3045 &&
        r.measured_fixed_directions===3037 && r.displacement_spaces.join(',')==='2985,3045' &&
        c.current.x===x && c.response.x===x && r.correction_iterations===c.response.iterations &&
        r.actual_field.sha256===inv.outputs[folder+r.actual_field.member].sha256 &&
        r.actual_field.g_sha256===c.current.g,'Selected field '+key);
      need(r.original_2985_parent.body===body && p.degree===c.degree && p.i===c.index && p.x_sha256===c.original_x &&
        coarse.h_mm===idx.h_mm && coarse.degree===c.degree && coarse.index===c.index && coarse.field.x_sha256===p.x_sha256 &&
        coarse.field.npz_sha256===p.state_member_sha256 && p.original_document.sha256===plan.sources[key+'_source'].sha256 &&
        c.original_source_document.sha256===p.original_document.sha256 &&
        c.original_response.sha256===plan.sources[key].sha256 &&
        inv.outputs[c.original_response.member].sha256===c.original_response.sha256,'Original field '+key);
      const sources={},spatial={},quadrature={};
      for(const tag of ['G3','G5']){
        const fine=r.measured_sources[tag],force=fine.current_force_provenance,stable=c.source_states[tag];
        const blocks=tag==='G3'?328:556;
        need(stable.x===x && stable.qualified && stable.completed===blocks && stable.g===force.gradient_sha256 &&
          force.coverage.blocks===blocks && inv.outputs[stable.member].sha256===force.sha256 &&
          fine.projected_inf<=2e-5 && fine.projected_inf===stable.projected_inf &&
          idx.sources[tag].rows[id].original_x===c.original_x &&
          inv.outputs[idx.sources[tag].member].sha256===idx.sources[tag].sha256,'Final material source '+key+tag);
        sources[tag]={x_sha256:x,gradient_sha256:stable.g,member:stable.member,member_sha256:force.sha256,
          blocks,projected_inf:fine.projected_inf,projected_l2:fine.projected_l2};
        spatial[tag]=Object.fromEntries(measures.map(k=>[k,compare(value(coarse[tag],k),value(fine,k),
          r.original_2985_to_3045[tag][k],key+' '+tag+' '+k)]));
      }
      for(const k of measures)quadrature[k]=compare(r.measured_sources.G3[k],r.measured_sources.G5[k],
        r.between_two_integrations[k],key+' G3/G5 '+k);
      cases.push({body,h_mm:idx.h_mm,degree:c.degree,index:c.index,C_mm:r.measured_sources.G5.C_mm,
        iterations:r.correction_iterations,physical_coefficients:3045,allowed_directions:3037,
        original_x_sha256:c.original_x,original_parent:c.original_parent,actual_field:r.actual_field,
        original_response:c.original_response,original_archive:idx.archive,actual_sources:sources,
        quadrature,spatial_G3:spatial.G3,spatial_G5:spatial.G5,
        passed_primary:{integration:main.filter(k=>quadrature[k].within_2pct===true).length,
          spatial_G3:main.filter(k=>spatial.G3[k].within_2pct===true).length,
          spatial_G5:main.filter(k=>spatial.G5[k].within_2pct===true).length},
        failed_primary_G5:main.filter(k=>spatial.G5[k].within_2pct!==true)});
    }
  }
  return {schema:plan.schema,reader_archive:plan.reader_archive,primary_quantities:main,cases,
    remaining_selected_controls:Object.fromEntries(Object.keys(plan.accepted).map(b=>[b,inputs[b].remaining_controls])),
    scope:'Four original stationary fields. The two source rules and the 2985 to 3045 material comparison are reported separately for each quantity.',
    new_equilibria:0,new_source_integrations:0};
}

const base=path.resolve(process.argv[2] || '.');
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/H040_H080_four_measured_fixed_amplitude_fields_and_their_spatial_comparisons_4f20805d.json'),'utf8'));
const prefix=execFileSync('git',['rev-parse','--show-prefix'],{cwd:base,encoding:'utf8'}).trim();
const inputs={};
for(const [key,src] of Object.entries(plan.sources)) {
  const local=path.join(base,src.path);
  let body=fs.existsSync(local)?fs.readFileSync(local):Buffer.alloc(0);
  const valid=()=>body.length===src.bytes && createHash('sha256').update(body).digest('hex')===src.sha256;
  if(!valid())body=execFileSync('git',['show',src.ref+':'+prefix+src.path],{cwd:base,maxBuffer:100000});
  if(!valid())throw Error('Different original source '+src.path);
  inputs[key]=JSON.parse(body);
}
process.stdout.write(JSON.stringify(receive(plan,inputs),null,2)+'\n');
