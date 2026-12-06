import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';

function receive(plan,inputs){
  const {manifest:m,summary:s,response:r,previous_search:proof,coarse,previous_index:idx,request:p}=inputs;
  const need=(v,msg)=>{if(!v)throw Error(msg)};
  const main=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
  const keys=[...main,'maximum_surface_abs','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm'];
  function difference(a,b,record,label){
    need(Number.isFinite(a)&&Number.isFinite(b),label);
    const abs=Math.abs(a-b), rel=b===0?null:abs/Math.abs(b),pass=rel===null?null:rel<=.02;
    need(record.first===a && record.second===b && record.abs_difference===abs && record.relative_to_second===rel &&
      record.passes_2pct===pass && record.zero_denominator===(b===0),label);
    return {first:a,second:b,absolute_difference:abs,relative_to_second:rel,within_2pct:pass};
  }
  const pre=idx.controls['0'],field=r.actual_field,parent=r.original_2985_parent;
  need(Number(m.run_id)===plan.result_archive.run_id && m.source_sha===plan.result_archive.source_commit &&
    m.solver_step==='success' && m.job.args.includes(plan.sources.request.sha256) &&
    m.script_sha256===p.operators['scripts/'+m.job.script],'Finished original run');
  for(const key of ['response','summary','previous_search']){
    const src=plan.sources[key],meta=m.outputs[src.path.split('/output/')[1]];
    need(meta.bytes===src.bytes && meta.sha256===src.sha256,'Emitted member '+key);
  }
  need(p.control_index.sha256===plan.sources.previous_index.sha256 && s.original_search_and_state.sha256===p.control_index.sha256 &&
    p.physical_archive.archive_sha256===idx.archive.archive_sha256 && p.curve_contract===idx.contract &&
    p.current_x===pre.current.x && p.current_g===pre.current.g && proof.iteration===80 && proof.source==='G3' &&
    proof.source_x===pre.current.x && proof.source_g===pre.current.g && s.h_mm===.2 && s.degree===60 &&
    s.new_controls.length===1 && s.new_controls[0]===0 && s.pending.length===0 && s.results['12'].reused &&
    s.results['12'].x===idx.reused_midpoint_result.x && s.results['24'].x===idx.controls['24'].response.x &&
    idx.controls['24'].qualified && !s.accepted_midpoint_recomputed,'Earlier field and accepted controls');
  need(r.contract===pre.contract,'Continuation differs from the original fixed-amplitude control');
  need(r.degree===60 && r.h_mm===.2 && r.physical_coefficients===3045 && r.measured_fixed_directions===3037 &&
    r.source_stationarity && r.full_3037_source_stationarity && r.displacement_spaces.join(',')==='2985,3045' &&
    r.correction_iterations===field.iteration && s.results['0'].x===field.x_sha256 &&
    s.results['0'].file.sha256===plan.sources.response.sha256 && m.outputs['fields/i00/'+field.member].sha256===field.sha256 &&
    parent.body==='H020' && parent.degree===60 && parent.i===0 && parent.x_sha256===coarse.field.x_sha256 &&
    parent.state_member_sha256===coarse.field.npz_sha256 && p.original_x===parent.x_sha256 &&
    parent.original_document.sha256===plan.sources.coarse.sha256 && coarse.n_coeff===2985,'Original and corrected endpoints');
  const integration={},spatial={},sources={};
  for(const tag of ['G3','G5']){
    const old=coarse[tag],fine=r.measured_sources[tag],force=fine.current_force_provenance;
    const count=tag==='G3'?328:556;
    need(old.stationarity_pass && fine.qualified && fine.projected_inf<=2e-5 && force.coverage.blocks===count &&
      force.member.endsWith(field.x_sha256+'.npz') && m.outputs['fields/i00/'+force.member].sha256===force.sha256 &&
      /^[a-f0-9]{64}$/.test(force.gradient_sha256),'Same-field source '+tag);
    sources[tag]={x_sha256:field.x_sha256,gradient_sha256:force.gradient_sha256,member:force.member,
      member_sha256:force.sha256,blocks:count,projected_inf:fine.projected_inf,projected_l2:fine.projected_l2};
    spatial[tag]={};
    for(const k of keys){
      const oldValue=k==='maximum_surface_abs'&&old[k]===undefined?Math.max(old.quadrature_exterior_abs,old.quadrature_interior_abs):old[k];
      spatial[tag][k]=difference(oldValue,fine[k],r.original_2985_to_3045[tag][k],tag+' '+k);
    }
  }
  for(const k of keys)integration[k]=difference(r.measured_sources.G3[k],r.measured_sources.G5[k],r.between_two_integrations[k],k);
  return {schema:plan.schema,h_mm:r.h_mm,degree:r.degree,index:0,target_C_mm:r.target_C_mm,physical_coefficients:3045,
    fixed_directions:3037,archive:plan.result_archive,previous_accepted_iteration:proof,actual_field:field,
    added_correction_steps:field.iteration-proof.iteration,original_field:coarse.field,original_parent:coarse.actual_previous_parent,
    previously_accepted_x:{i12:s.results['12'].x,i24:s.results['24'].x},sources,integration,spatial,
    main_quantities:main,passed_main:{integration:main.filter(k=>integration[k].within_2pct===true).length,
      spatial_G3:main.filter(k=>spatial.G3[k].within_2pct===true).length,spatial_G5:main.filter(k=>spatial.G5[k].within_2pct===true).length},
    new_equilibria:0,new_source_integrations:0};
}

const base=path.resolve(process.argv[2] || '.');
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/H020_fixed60_full_amplitude_at_the_measured_eighty_first_material_field_4f20805d.json'),'utf8'));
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
