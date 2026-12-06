import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const sha = x => crypto.createHash('sha256').update(x).digest('hex');
const require = (ok, message) => { if (!ok) throw new Error(message); };
const primary = ['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
const metrics = [...primary,'C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm','maximum_surface_abs'];
const same = (a,b) => JSON.stringify(a) === JSON.stringify(b);

function comparison(first, second, original) {
  const delta=Math.abs(first-second), relative=second===0 ? null : delta/Math.abs(second);
  require(Number.isFinite(first) && Number.isFinite(second) &&
    original.first===first && original.second===second && original.abs_difference===delta &&
    original.relative_to_second===relative && original.zero_denominator===(second===0) &&
    original.passes_2pct===(relative===null ? delta===0 : relative<=.02),'Different measured comparison');
  return original;
}


export function receive(plan,docs) {
  const {manifest,identity,summary,progress,response,previous,embedded,job}=docs;
  const row=summary.results[11], prior=previous.pending_i11, f=response.field, input=identity.inputs;
  require(Number(manifest.run_id)===plan.archive.run_id && manifest.source_sha===plan.archive.source_commit &&
    manifest.case===job.name && same(manifest.job,job) && manifest.solver_step==='success' &&
    plan.archive.archive_name==='q151-extension-'+manifest.run_id+'-1-'+job.name,'Different source execution');
  for(const key of ['summary','identity','embedded','progress','response']) {
    const spec=plan.sources[key], member=spec.path.split('/output/')[1], saved=manifest.outputs[member];
    require(saved.bytes===spec.bytes && saved.sha256===spec.sha256,'Different signed original '+key);
  }
  require(same(summary.new_controls,[11]) && same(summary.pending,[]) && same(Object.keys(summary.results),['11']) &&
    summary.original_parent_chain_preserved && summary.corrected_path_continuation_between_distinct_C_established===false &&
    input.physical===3009 && input.fixed_directions===3001 && input.degree===30 && input.h_mm===.6 &&
    input.joined_reference===previous.natural_reference && identity.contract===summary.contract &&
    response.contract===progress.contract && progress.contract===prior.contract && embedded.contract===identity.contract &&
    same(response.parent,embedded.parent) && same(prior.parent,response.parent) &&
    same(input.original_fields[11],[embedded.parent.field.x_sha256,embedded.parent.sha256]) &&
    same(response.controls,{degree:30,target_mm:embedded.fixed_target_mm}) && row.C===response.controls.target_mm &&
    !embedded.stationary && response.source_stationarity_pass && response.source_G3_status==='G3_assessed' &&
    progress.G3_valid && f.iteration===98 && row.iterations===f.iteration && progress.history.at(-1).iteration===98 &&
    row.sha256===plan.sources.response.sha256 && row.x===f.x_sha256 && same(f,prior.field) && same(f,progress.field) &&
    manifest.outputs[f.member].sha256===f.npz_sha256 && manifest.outputs[f.member].npy_raw_payload_sha256['x.npy']===f.x_sha256,
    'Different 98-step field, original control, measured model or predecessor');
  const witness=progress.sample_witness;
  require(witness.x_sha256===f.x_sha256 && manifest.outputs[witness.file].sha256===witness.sha256,
          'Different six-jet witness for the stationary field');
  const sources={},source={},space={};
  for(const [tag,blocks,old,done] of [
    ['G3',328,328,'45a6141f0a16273041a10b579a9b7e7be4198eb34dfeeaecfc9486a32b6cc776'],
    ['G5',556,536,'cfd37ef3256bf233599d326315e6633bb151b98a634269d16ead9e78c9bb38ef']]) {
    const s=response.source[tag],a=s.archive,member=manifest.outputs[a.file],raw=member.npy_raw_payload_sha256;
    require(a.blocks===blocks && a.previous_blocks===old && a.field_sha256===f.x_sha256 &&
      a.sha256===member.sha256 && a.joined_gradient_sha256===raw['gradient.npy'] &&
      raw['canonical.npy']===a.canonical_gradient_sha256 && raw['done.npy']===done &&
      s.all_three_stationarity_pass && s.stationarity_pass && s.constraint_pose_pass &&
      Math.max(s.projected_inf,s.legacy_L2_retained_projected_inf,s.canonical_fixed_projected_inf)<=s.stationarity_gate,
      'Different completed source, numerical field or stationary projection');
    if(tag==='G5')require(a.file===prior.G5.file && old===prior.G5.saved_blocks && blocks-old===prior.G5.remaining_blocks &&
      raw['signature.npy']===prior.G5.npy_raw_payload_sha256['signature.npy'],'Different resumed G5 cursor');
    sources[tag]=s;
  }
  const counts={primary:{source:0,space:0,total:6},all:{source:0,space:0,total:12}};
  for(const key of metrics) {
    const s=response.source_rules_observables[key],m=response.old_to_new_at_G5[key];
    source[key]=comparison(sources.G3[key],sources.G5[key],s);
    space[key]=comparison(m.first,sources.G5[key],m);
    for(const group of primary.includes(key)?['primary','all']:['all']) {
      counts[group].source+=Number(s.passes_2pct);
      counts[group].space+=Number(m.passes_2pct);
    }
  }
  const middle=previous.existing_midpoint.row;
  require(same(previous.existing_midpoint,summary.existing_joint_midpoint),'Different accepted half-amplitude reference');
  const low=previous.controls[13],mid=Object.fromEntries(metrics.map(k=>[k,middle.responses[k].joint_G5]));
  const vals=[sources.G5,mid,low.source.G5], controls=[row.C,middle.C_mm,low.C_mm];
  const intervals=[summary.stationary_positive_adjacent_samples[0],previous.measured_positive_interval];
  const measured=intervals.map((e,j)=>{
    const x=vals[j],y=vals[j+1],dU=y.total_J-x.total_J;
    require(same(e.i_from_full,[11+j,12+j]) && same(e.C_mm,controls.slice(j,j+2)) &&
      same(e.G5_endpoint_force_N,[x.C_reaction_N,y.C_reaction_N]) && e.G5_energy_change_J===dU &&
      e.G5_energy_secant_N===1000*dU/(controls[j+1]-controls[j]),'Different stationary adjacent energy samples');
    return {...e,delta_membrane_J:y.membrane_J-x.membrane_J,delta_bending_J:y.bending_J-x.bending_J};
  });
  return {shell:'H060',degree:30,h_mm:.6,material_spaces:[2985,3009],fixed_directions:3001,
    shared_natural_reference:input.joined_reference,accepted_i:11,field:f,parent:response.parent,
    true_G3_steps:f.iteration,new_G3_steps:0,new_G3_blocks:0,new_G5_blocks:20,
    source:sources,G3_to_G5:source,G5_2985_to_3009:space,primary_metrics:primary,counts,
    measured_valley_controls:[11,12,13].map((i,j)=>({i,C_mm:controls[j],G5:vals[j]})),
    adjacent_intervals:measured,continuous_extremum_location_mm:null,
    continued_between_distinct_amplitudes:false,original_arrays:plan.archive};
}

function main() {
  const [planPath,destination]=process.argv.slice(2);
  const base=process.cwd(), plan=JSON.parse(fs.readFileSync(planPath,'utf8')), docs={};
  for(const [key,item] of Object.entries(plan.sources)) {
    let raw;
    if(fs.existsSync(path.join(base,item.path))) raw=fs.readFileSync(path.join(base,item.path));
    else raw=execFileSync('git',['-C',base,'show',item.ref+':./'+item.path],{maxBuffer:100000});
    require(raw.length===item.bytes && sha(raw)===item.sha256,'Different original document '+key);
    docs[key]=JSON.parse(raw);
  }
  fs.writeFileSync(destination,JSON.stringify(receive(plan,docs),null,2)+'\n');
}
if(process.argv[1] && pathToFileURL(path.resolve(process.argv[1])).href===import.meta.url) main();
