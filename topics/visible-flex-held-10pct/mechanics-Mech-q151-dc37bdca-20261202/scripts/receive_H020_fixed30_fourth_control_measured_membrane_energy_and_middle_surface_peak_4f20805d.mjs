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
  const {manifest,summary,request,coarse,response,identity}=inputs;
  const same=(left,right)=>JSON.stringify(left)===JSON.stringify(right);
  const r=response,field=r.actual_field,folder='fields/i04/',p=r.original_2985_parent;
  need(manifest.run_id===String(plan.archive.run_id) && manifest.source_sha===plan.archive.source_commit &&
    manifest.solver_step==='success' && manifest.job.args.includes(plan.sources.request.sha256) &&
    manifest.script_sha256===request.operators['scripts/'+manifest.job.script], 'Actual material solver and request');
  for(const key of ['summary','response','identity']){
    const doc=plan.sources[key],output=manifest.outputs[doc.path.split('/output/')[1]];
    need(output.bytes===doc.bytes && output.sha256===doc.sha256,'Original member '+key);
  }
  need(same(request.control,[30,4]) && same(summary.selected_controls,[[30,4]]) &&
    identity.body==='H020' && identity.h_mm===.2 && identity.degree===30 && identity.index===4 &&
    identity.contract===r.contract && identity.original_curve===summary.source_curve_contract &&
    identity.plan===plan.sources.request.sha256 && same(identity.original_archive,request.archive) &&
    identity.target_C_mm===r.target_C_mm && identity.target_C_mm===summary.target_C_mm &&
    summary.original_source_blocks_recomputed===0 && summary.stationary && summary.stop===null,'Matched source and control');
  need(same(p,identity.parent) && p.body==='H020' && p.degree===30 && p.i===4 &&
    p.x_sha256===coarse.field.x_sha256 && p.x_sha256===request.original_x_sha256 &&
    p.state_member_sha256===coarse.field.npz_sha256 && p.original_document.sha256===plan.sources.coarse.sha256 &&
    coarse.n_coeff===2985 && coarse.h_mm===.2 && coarse.degree===30 && coarse.index===4,'Original 2985-coordinate field');
  need(r.physical_coefficients===3045 && r.measured_fixed_directions===3037 && r.source_stationarity &&
    r.full_3037_source_stationarity && same(r.displacement_spaces,[2985,3045]) && !summary.reused &&
    summary.x===field.x_sha256 && same(summary.current,field) && r.correction_iterations===summary.iterations &&
    summary.iterations===field.iteration && summary.file.sha256===plan.sources.response.sha256 &&
    manifest.outputs[folder+field.member].sha256===field.sha256,'Accepted stationary field');
  const sources={},spatial={},integration={};
  for(const tag of ['G3','G5']){
    const fine=r.measured_sources[tag],force=fine.current_force_provenance,old=identity.source_owners[tag];
    const n=tag==='G3'?328:556;
    need(fine.qualified && fine.projected_inf<=2e-5 && old.original_field===p.x_sha256 &&
      old.original_source_document.sha256===plan.sources.coarse.sha256 && old.completed_blocks===n &&
      request.members[old.shared_source_member].sha256===old.shared_source_sha256 && old.source_rule.order===Number(tag[1]) &&
      force.member.endsWith(field.x_sha256+'.npz') && force.coverage.blocks===n &&
      manifest.outputs[folder+force.member].sha256===force.sha256,'Matching original and final '+tag+' material sources');
    sources[tag]={original_3045_gradient_sha256:old.gradient_3045_sha256,original_bank_member:old.shared_source_member,
      original_bank_sha256:old.shared_source_sha256,x_sha256:field.x_sha256,gradient_sha256:force.gradient_sha256,
      current_member:folder+force.member,current_member_sha256:force.sha256,blocks:n,projected_inf:fine.projected_inf,
      projected_l2:fine.projected_l2};
    spatial[tag]=Object.fromEntries(measures.map(k=>[k,compare(value(coarse[tag],k),value(fine,k),
      r.original_2985_to_3045[tag][k],tag+' '+k)]));
  }
  for(const k of measures){
    integration[k]=compare(r.measured_sources.G3[k],r.measured_sources.G5[k],r.between_two_integrations[k],k);
    need(summary.G5[k]===r.measured_sources.G5[k],'Published fine quantity '+k);
  }
  return {schema:plan.schema,body:'H020',h_mm:.2,degree:30,index:4,target_C_mm:r.target_C_mm,
    physical_coefficients:3045,allowed_directions:3037,archive:plan.archive,original_curve_archive:request.archive,
    original_field:coarse.field,original_predecessor:coarse.actual_previous_parent,actual_field:field,sources,
    integration,spatial,primary_quantities:main,passed_primary:{integration:main.filter(k=>integration[k].within_2pct===true).length,
      spatial_G5:main.filter(k=>spatial.G5[k].within_2pct===true).length},
    unresolved_primary_G5:main.filter(k=>spatial.G5[k].within_2pct!==true),new_equilibria:0,new_source_integrations:0};
}

const base=path.resolve(process.argv[2] || '.');
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/H020_fixed30_fourth_control_measured_membrane_energy_and_middle_surface_peak_4f20805d.json'),'utf8'));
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
