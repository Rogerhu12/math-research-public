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
  const {manifest,summary,request,identity,previous,old_index}=inputs;
  const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const match=(key)=>{const a=plan.sources[key], member=a.path.split('/output/')[1], b=manifest.outputs[member];
    need(b && b.bytes===a.bytes && b.sha256===a.sha256,'Published member '+key);};
  for(const key of ['identity','summary','i0','i4','bank_G3','bank_G5'])match(key);
  need(manifest.run_id===String(plan.archive.run_id) && manifest.source_sha===plan.archive.source_commit &&
    manifest.solver_step==='success' && manifest.job.args.includes(plan.sources.request.sha256) &&
    manifest.script_sha256===plan.producer_sha256 && manifest.job.name===plan.case,'Finished computation');
  need(request.degree===45 && equal(request.priority,[4,0]) && request.control_index.sha256===plan.sources.old_index.sha256 &&
    request.measured_searches.sha256===plan.sources.previous.sha256 && summary.original_search_and_state.sha256===request.measured_searches.sha256 &&
    equal(summary.new_controls,request.priority) && equal(summary.correction_order,request.priority) && summary.pending.length===0 &&
    summary.h_mm===.1 && summary.degree===45 && !summary.accepted_midpoint_recomputed && summary.results[12].reused &&
    summary.results[12].file.sha256===identity.existing_midpoint.sha256 && identity.contract===old_index.contract &&
    old_index.contract===previous.original_contract && previous.original_contract===summary.original_full_curve_contract &&
    previous.native_H0_3009_sha256===identity.inputs.old_reference &&
    equal(old_index.selected_controls,[0,3,4,5,24]),'Original plan and source rows');
  const cases=[];
  for(const id of request.priority){
    const key='i'+id,r=inputs[key],old=inputs['original_'+key],parent=r.original_2985_parent;
    const field=r.actual_field,x=field.x_sha256,folder='fields/i'+String(id).padStart(2,'0')+'/';
    const prior=previous.controls[id],s=summary.results[id];
    need(s.stationary && !s.reused && s.x===x && s.iterations===field.iteration && field.iteration===81 &&
      prior.accepted_search_counts.current_G3===80 && prior.source==='G3' && prior.original_field===parent.x_sha256 &&
      prior.contract===r.contract && equal(r.displacement_spaces,[2985,3045]) && r.physical_coefficients===3045 &&
      r.measured_fixed_directions===3037 && r.full_3037_source_stationarity && s.file.sha256===plan.sources[key].sha256 &&
      manifest.outputs[folder+field.member].sha256===field.sha256,'Stationary field '+key);
    need(parent.body==='H010' && parent.i===id && parent.degree===45 && r.h_mm===.1 && r.degree===45 &&
      old.n_coeff===2985 && old.degree===45 && old.index===id && parent.x_sha256===old.field.x_sha256 &&
      parent.x_sha256===identity.inputs.original_fields[id] && parent.state_member_sha256===old.field.npz_sha256 &&
      parent.original_document.sha256===plan.sources['original_'+key].sha256,'2985-coordinate parent '+key);
    const quad={},space={},sources={};
    for(const tag of ['G3','G5']){
      const fine=r.measured_sources[tag],force=fine.current_force_provenance,blocks=tag==='G3'?328:556;
      const bank=inputs['bank_'+tag].sources[id];
      need(fine.qualified && fine.projected_inf<=2e-5 && force.coverage.blocks===blocks && force.member.endsWith(x+'.npz') &&
        manifest.outputs[folder+force.member].sha256===force.sha256 && bank.original_field===parent.x_sha256 &&
        bank.original_source_document.sha256===parent.original_document.sha256 && bank.completed_blocks===blocks &&
        bank.shared_source_sha256===manifest.outputs[bank.shared_source_member].sha256 &&
        old_index.sources[tag].sha256===bank.shared_source_sha256 && bank.source_rule.order===Number(tag[1]),
        'Same-field sources '+key+' '+tag);
      sources[tag]={x_sha256:x,gradient_sha256:force.gradient_sha256,member:folder+force.member,
        sha256:force.sha256,projected_inf:fine.projected_inf,projected_l2:fine.projected_l2,blocks,
        embedded_3045_gradient_sha256:bank.gradient_3045_sha256};
      space[tag]=Object.fromEntries(measures.map(k=>[k,compare(value(old[tag],k),value(fine,k),r.original_2985_to_3045[tag][k],key+' '+tag+' '+k)]));
    }
    for(const k of measures)quad[k]=compare(r.measured_sources.G3[k],r.measured_sources.G5[k],r.between_two_integrations[k],key+' '+k);
    cases.push({control:id,h_mm:.1,degree:45,target_C_mm:r.target_C_mm,physical_coefficients:3045,allowed_directions:3037,
      prior_iteration:80,prior_x_sha256:prior.x_sha256,prior_g_sha256:prior.g_sha256,actual_field:field,
      previous_parent:old.actual_previous_parent,original_field:old.field,sources,integration:quad,spatial_G3:space.G3,spatial_G5:space.G5,
      passed_primary:{integration:main.filter(k=>quad[k].within_2pct===true).length,spatial_G5:main.filter(k=>space.G5[k].within_2pct===true).length},
      failed_primary_G5:main.filter(k=>space.G5[k].within_2pct!==true)});
  }
  return {schema:plan.schema,archive:plan.archive,primary_quantities:main,cases,reused_half_field:summary.results[12].x,
    new_equilibria:0,new_source_integrations:0};
}

const base=path.resolve(process.argv[2] || '.');
const plan=JSON.parse(fs.readFileSync(path.join(base,'parameters/H010_fixed45_full_amplitude_and_fourth_control_at_the_measured_3045_fields_4f20805d.json'),'utf8'));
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
