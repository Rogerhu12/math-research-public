import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {pathToFileURL} from 'node:url';

export function receive(plan,docs) {
  const {manifest,registration,index,identity,middle,comparison,embedded,progress,fine,coarse}=docs;
  const check=(ok,label)=>{if(!ok)throw Error(label);};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const primary=['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
  const keys=[...primary,'maximum_surface_abs','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm'];
  const field=middle.actual_field, section=identity.controls['8'], row=index['8'];
  check(manifest.source_sha===plan.archive.source_commit && Number(manifest.run_id)===plan.archive.run_id &&
    manifest.case===manifest.job.name && plan.archive.archive_name.endsWith('-1-'+manifest.case) &&
    manifest.script_sha256===plan.producer_script && manifest.job.args.includes(plan.sources.registration.sha256) &&
    manifest.solver_step==='success' && manifest.source_recovery==='success','Original producer and archive');
  for(const [key,s] of Object.entries(plan.sources)) {
    if (!s.path.includes('/output/') || ['coarse','fine'].includes(key)) continue;
    const member=manifest.outputs[s.path.split('/output/')[1]];
    check(member.bytes===s.bytes && member.sha256===s.sha256,'Original member '+key);
  }
  check(same(registration.controls,[8]) && same(registration.archive,fine.archive) &&
    registration.measured_eighth_control[1]===fine.original_sources.response.sha256 &&
    registration.fine_x===fine.actual_field.x_sha256 && registration.fine_x===section.fine_x &&
    coarse.field.x_sha256===section.legacy_x && fine.original_2985_parent.x_sha256===section.legacy_x &&
    same(identity.dimensions,[2985,3009,3045]) && identity.fixed_C_S===3001 && identity.request===plan.sources.registration.sha256 &&
    identity.degree===0 && middle.degree===0 && identity.h_mm===.1 && middle.h_mm===.1 &&
    coarse.index===8 && coarse.control.target_mm===middle.target_C_mm && middle.target_C_mm===fine.C_mm &&
    section.target.target_mm===middle.target_C_mm,'Actual control, geometry and source fields');
  check(middle.physical_coefficients===3009 && middle.measured_fixed_directions===3001 && middle.full_3001_source_stationarity &&
    middle.source_stationarity && !middle.original_field_reused && row.stationary && row.stop===null && row.control===8 &&
    same(Object.keys(index),['8']) && row.comparison_sha256===plan.sources.comparison.sha256 &&
    [row,comparison,embedded,progress].every(v=>v.contract===middle.contract) &&
    [row.current,comparison.current,comparison.actual_field,progress.field].every(v=>same(v,field)) &&
    field.iteration===7 && progress.history.length===7 && progress.source==='G3','Seven-step intermediate equilibrium');
  const archived=manifest.outputs['fields/i08/'+field.member];
  check(archived.sha256===field.sha256 && archived.npy_raw_payload_sha256['x.npy']===field.x_sha256 &&
    archived.npy_raw_payload_sha256['g.npy']===field.g_sha256,'Current coefficient and force arrays');
  const compare=(a,b,r)=>{
    const d=Math.abs(a-b),v=b===0?null:d/Math.abs(b);
    check(Number.isFinite(a)&&Number.isFinite(b)&&r.first===a&&r.second===b&&r.abs_difference===d&&
      r.relative_to_second===v&&r.zero_denominator===(b===0)&&r.passes_2pct===(v===null?null:v<=.02),'Measured pair and original 2 percent test');
    return r;
  };
  const source={},coarseToMiddle={G3:{},G5:{}},middleToFine={G3:{},G5:{}},currentSources={};
  for(const [tag,blocks] of Object.entries({G3:328,G5:556})){
    const a=middle.measured_sources[tag],b=fine.measured_sources[tag],e=embedded.source[tag],v=a.current_force_provenance;
    const saved=manifest.outputs['fields/i08/'+v.member],o=e.measured_original_source;
    check(a.qualified && a.projected_inf<=2e-5 && b.qualified && a.min_area_ratio>0 &&
      v.coverage.blocks===blocks && v.coverage.rule.order===Number(tag.slice(1)) && v.coverage.rule.nt===128 &&
      v.coverage.rule.source_aligned && v.coverage.sha256===v.sha256 && v.sha256===saved.sha256 &&
      v.member.includes(field.x_sha256) && saved.npy_raw_payload_sha256['gradient.npy']===v.gradient_sha256 &&
      e.original_published_field===section.legacy_x && e.embedded_3009_x===section.embedded_x &&
      e.retained_3009_gradient_sha256===section.gradient[tag] && o.completed_blocks===blocks &&
      o.original_source_document.sha256===plan.sources.coarse.sha256,'Original and terminal physical sources '+tag);
    currentSources[tag]={blocks,member:v.member,member_sha256:v.sha256,gradient_sha256:v.gradient_sha256,
      projected_inf:a.projected_inf,projected_l2:a.projected_l2,initial_3009_gradient:section.gradient[tag]};
    for(const k of keys){
      const coarseValue=coarse[tag][k]??Math.max(coarse[tag].quadrature_exterior_abs,coarse[tag].quadrature_interior_abs);
      const isEnergy=['total_J','membrane_J','bending_J'].includes(k);
      const base=isEnergy ? o.measured_same_field_energies_J[k] : coarseValue;
      if(isEnergy){
        check(embedded.observed[tag][k]===base && Number.isFinite(coarseValue),'Same embedded physical energy');
      }
      coarseToMiddle[tag][k]=compare(base,a[k],comparison.original_2985_to_3009[tag][k]);
      middleToFine[tag][k]=compare(a[k],b[k],comparison.actual_3009_to_actual_3045[tag][k]);
    }
  }
  for(const k of keys)source[k]=compare(middle.measured_sources.G3[k],middle.measured_sources.G5[k],comparison.G3_to_G5[k]);
  const tally=row=>({primary:primary.filter(k=>row[k].passes_2pct===true).length,all:keys.filter(k=>row[k].passes_2pct===true).length});
  const zero=fine.measured_membrane_window.samples['24'],u3=middle.measured_sources.G5.membrane_J,u5=fine.measured_sources.G5.membrane_J;
  check(zero.C_mm===0 && u5===fine.measured_membrane_window.samples['8'].G5.membrane_J &&
    u3<zero.G5.membrane_J && u5<zero.G5.membrane_J,'Measured i8 and zero samples');
  return {schema:'q151-H010-fixed-zero-eighth-control-three-material-levels-v1',h_mm:.1,degree:0,i:8,
    target_C_mm:middle.target_C_mm,original_2985_x:section.legacy_x,embedded_3009_x:section.embedded_x,
    actual_3009_field:field,actual_3045_field:fine.actual_field,original_natural_H0:identity.natural_H0,
    physical_coefficients:identity.dimensions,middle_fixed_directions:3001,current_sources:currentSources,
    primary_metrics:primary,counts:{G3_to_G5:tally(source),G5_2985_to_3009:tally(coarseToMiddle.G5),
      G5_3009_to_3045:tally(middleToFine.G5),primary_total:primary.length,all_total:keys.length},
    measured_3009_G3_to_G5:source,original_2985_to_3009:coarseToMiddle,actual_3009_to_3045:middleToFine,
    sampled_membrane_J:{i8_2985:embedded.observed.G5.membrane_J,i8_3009:u3,i8_3045:u5,i24_3045:zero.G5.membrane_J,
      i8_minus_i24_3045:u5-zero.G5.membrane_J},archive:plan.archive,sources:plan.sources};
}

function main(){
 const [input,destination]=process.argv.slice(2),base=process.cwd(),plan=JSON.parse(fs.readFileSync(input,'utf8')),docs={};
 for(const [key,item] of Object.entries(plan.sources)){
  const raw=fs.existsSync(path.join(base,item.path))?fs.readFileSync(path.join(base,item.path)):execFileSync('git',['-C',base,'show',item.ref+':./'+item.path],{maxBuffer:100000});
  if(raw.length!==item.bytes||crypto.createHash('sha256').update(raw).digest('hex')!==item.sha256)throw Error('Original document mismatch '+key);
  docs[key]=JSON.parse(raw);
 }
 fs.writeFileSync(destination,JSON.stringify(receive(plan,docs),null,2)+'\n');
}
if(process.argv[1]&&pathToFileURL(path.resolve(process.argv[1])).href===import.meta.url)main();
