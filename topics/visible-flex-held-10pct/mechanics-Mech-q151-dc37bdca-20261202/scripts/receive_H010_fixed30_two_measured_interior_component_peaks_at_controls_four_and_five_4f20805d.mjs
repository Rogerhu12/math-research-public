export function receive(plan,read) {
  const check=(v,msg)=>{if(!v)throw Error(msg);};
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const docs=Object.fromEntries(Object.entries(plan.sources).map(([k,s])=>[k,read(s)]));
  const {manifest,request,summary,identity,half}=docs;
  check(Number(manifest.run_id)===plan.archive.run_id && manifest.source_sha===plan.archive.source_commit &&
    manifest.solver_step==='success' && manifest.source_recovery==='success' &&
    manifest.job.args.includes(plan.sources.request.sha256),'Different original job or peak plan');
  for(const s of Object.values(plan.sources)) if(s.member)check(manifest.outputs[s.member].bytes===s.bytes &&
    manifest.outputs[s.member].sha256===s.sha256,'Changed source member '+s.member);
  check(summary.degree===30 && summary.h_mm===.1 && summary.body==='H010' && same(summary.new_controls,[4,5]) &&
    same(summary.correction_order,[4,5]) && !summary.pending.length && same(summary.original_source_archive,request.source_archive) &&
    identity.contract===summary.contract && identity.inputs.old_reference===request.H0_reference &&
    identity.existing_midpoint.sha256===plan.sources.half.sha256 && half.source_stationarity &&
    half.actual_field.x_sha256===summary.results[12].x && summary.results[12].reused &&
    !summary.accepted_midpoint_recomputed,'Different curve or midpoint');
  const controls={};
  for(const i of [4,5]){
    const rec=summary.results[i],doc=docs['response'+i],old=docs['point'+i],parent=doc.original_2985_parent;
    const marker=summary.measured_peak_controls[i],field=doc.actual_field,prefix='fields/i0'+i+'/';
    check(rec.stationary && doc.source_stationarity && doc.full_3037_source_stationarity &&
      doc.physical_coefficients===3045 && doc.measured_fixed_directions===3037 && doc.degree===30 &&
      field.iteration===rec.iterations && field.x_sha256===rec.x && field.sha256===manifest.outputs[prefix+field.member].sha256 &&
      doc.target_C_mm===marker.target_mm && doc.target_C_mm===rec.C_mm &&
      marker.x===parent.x_sha256 && parent.x_sha256===old.field.x_sha256 && parent.i===i &&
      marker.original_point.sha256===plan.sources['point'+i].sha256 &&
      marker.original_peak_value===old.G5[marker.quantity] && identity.inputs.original_fields[i]===marker.x,
      'Different stationary peak field '+i);
    const sources={};
    for(const [tag,n] of [['G3',328],['G5',556]]){
      const o=doc.measured_sources[tag],owner=o.current_force_provenance;
      check(o.qualified && o.projected_inf<=2e-5 && owner.coverage.blocks===n &&
        owner.sha256===manifest.outputs[prefix+owner.member].sha256 && owner.member.endsWith('-'+rec.x+'.npz'),
        'Different terminal material source '+i+'/'+tag);
      const values={};
      for(const [k,v] of Object.entries(doc.original_2985_to_3045[tag])){
        const prior=k==='maximum_surface_abs' && !(k in old[tag])?
          Math.max(old[tag].quadrature_exterior_abs,old[tag].quadrature_interior_abs):old[tag][k];
        check(v.first===prior && v.second===o[k] && v.abs_difference===Math.abs(prior-o[k]),'Different old or new field quantity '+k);
        values[k]=o[k];
      }
      sources[tag]={values,gradient_sha256:owner.gradient_sha256,projected_inf:o.projected_inf,projected_l2:o.projected_l2,
        source_contract:owner.coverage.contract,source_member:prefix+owner.member,member_sha256:owner.sha256,completed_blocks:n};
    }
    for(const [k,v] of Object.entries(doc.between_two_integrations)){
      const asTuple=o=>[o.abs_difference,o.relative_to_second,o.passes_2pct,o.zero_denominator];
      check(v.first===sources.G3.values[k] && v.second===sources.G5.values[k] && rec.G5[k]===v.second &&
        same(asTuple(v),rec.quadrature[k]) && same(asTuple(doc.original_2985_to_3045.G5[k]),rec.spatial_G5[k]),
        'Different complete comparison '+k);
    }
    const axes={};
    for(const [key,entries] of Object.entries({G3_to_G5:doc.between_two_integrations,G5_2985_to_3045:doc.original_2985_to_3045.G5})){
      axes[key]={main_pass:plan.main.filter(k=>entries[k].passes_2pct).length,main_count:plan.main.length,
        failed_main:plan.main.filter(k=>!entries[k].passes_2pct),measured:entries};
    }
    controls[i]={target_C_mm:doc.target_C_mm,old_x:parent.x_sha256,old_predecessor:parent.preceding_csv_x_sha256,
      old_component_peak:marker,actual_field:field,stationary:true,sources,axes};
  }
  return {body:summary.body,h_mm:summary.h_mm,degree:summary.degree,controls,midpoint:summary.results[12],
    natural_H0:identity.inputs.old_reference,main_quantities:plan.main,archive:plan.archive,source_archive:request.source_archive,
    source_documents:plan.sources,new_equilibria:0,new_integrations:0};
}

import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(fs.readFileSync(path.resolve(root,process.argv[2]||'parameters/H010_fixed30_two_measured_interior_component_peaks_at_controls_four_and_five_4f20805d.json'),'utf8'));
  const read=s=>{
    if(!/^[0-9a-f]{40}$/.test(s.ref)||s.path.startsWith('/')||s.path.split('/').includes('..'))throw Error('Invalid source');
    let raw;const local=path.join(root,s.path);
    if(fs.existsSync(local)){const b=fs.readFileSync(local);if(b.length===s.bytes&&createHash('sha256').update(b).digest('hex')===s.sha256)raw=b;}
    if(!raw)raw=execFileSync('git',['show',s.ref+':./'+s.path],{cwd:root,maxBuffer:100000});
    if(raw.length!==s.bytes||createHash('sha256').update(raw).digest('hex')!==s.sha256)throw Error('Changed original source '+s.path);
    return s.path.endsWith('.csv')?raw.toString('utf8'):JSON.parse(raw);
  };
  process.stdout.write(JSON.stringify(receive(plan,read),null,2)+'\n');
}
