import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const sha = x => crypto.createHash('sha256').update(x).digest('hex');
const require = (ok, message) => { if (!ok) throw new Error(message); };
const primary = ['total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'];
const metrics = [...primary,'C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm','maximum_surface_abs'];
const ruleBlocks = {G3:328,G5:556};
const same = (a,b) => JSON.stringify(a) === JSON.stringify(b);

function comparison(first, second, original) {
  const delta=Math.abs(first-second), relative=second===0 ? null : delta/Math.abs(second);
  require(Number.isFinite(first) && Number.isFinite(second) &&
    original.first===first && original.second===second && original.abs_difference===delta &&
    original.relative_to_second===relative && original.zero_denominator===(second===0) &&
    original.passes_2pct===(relative===null ? delta===0 : relative<=.02),'Different measured comparison');
  return original;
}

function actual(i, report, manifest, dimension) {
  const f=report.actual_field, prefix='fields/i'+String(i).padStart(2,'0')+'/';
  const stored=manifest.outputs[prefix+f.member];
  require(report.h_mm===.1 && report.degree===0 && report.physical_coefficients===dimension &&
    report.measured_fixed_directions===dimension-8 && report.source_stationarity &&
    report.source_stationarity_on_resolved_section && !report.original_field_reused &&
    f.iteration===report.correction_iterations && f.sha256===stored.sha256 &&
    f.x_sha256===stored.npy_raw_payload_sha256['x.npy'] &&
    f.g_sha256===stored.npy_raw_payload_sha256['g.npy'],'Different accepted field');
  const sources={};
  for(const [tag,blocks] of Object.entries(ruleBlocks)) {
    const v=report.measured_sources[tag], s=v.current_force_provenance, piece=manifest.outputs[prefix+s.member];
    require(v.qualified && v.projected_inf<=2e-5 && s.member.includes(f.x_sha256) &&
      s.sha256===piece.sha256 && piece.npy_raw_payload_sha256['gradient.npy']===s.gradient_sha256 &&
      s.coverage.blocks===blocks && s.coverage.restored>=0 && s.coverage.restored<=blocks && s.coverage.sha256===s.sha256 &&
      s.coverage.rule.order===(tag==='G3'?3:5),'Different force at accepted field '+tag);
    sources[tag]={file:s.member,sha256:s.sha256,gradient_sha256:s.gradient_sha256,blocks,
      projected_inf:v.projected_inf,constraint_error_mm:v.constraint_error_mm,pose_error:v.pose_error,
      min_area_ratio:v.min_area_ratio};
  }
  return {physical_coefficients:dimension,fixed_directions:dimension-8,field:f,sources};
}

export function receive(plan, docs) {
  const {identity,summary,manifest,index,physical}=docs;
  const ids=Object.keys(summary).map(Number);
  require(identity.h_mm===.1 && identity.degree===0 && identity.fixed_C_S===3001 &&
    same(identity.dimensions,[2985,3009,3045]) && same(Object.keys(identity.controls),Object.keys(summary)) &&
    same(ids,physical.controls.slice().sort((a,b)=>a-b)) && ids.length===10 &&
    identity.request===plan.sources.physical.sha256 && index.archive.archive_sha256===physical.archive.archive_sha256 &&
    physical.index[1]===plan.sources.index.sha256 && manifest.source_sha===plan.archive.source_commit &&
    Number(manifest.run_id)===plan.archive.run_id && manifest.solver_step==='success' && manifest.source_recovery==='success' &&
    manifest.job.args.includes(identity.request),'Different original material control, archive or solver');
  const axes=['source_G3_G5','space_2985_3009_G5','space_3009_3045_G5'];
  const counts=Object.fromEntries(axes.map(a=>[a,{primary_pass:0,primary_total:0,all_pass:0,all_total:0}]));
  const extrema={};
  function tally(axis,i,k,v) {
    const n=counts[axis];
    ++n.all_total;
    if(v.passes_2pct) ++n.all_pass;
    if(primary.includes(k)) {
      ++n.primary_total;
      if(v.passes_2pct) ++n.primary_pass;
      const z=extrema[axis];
      if(!z || v.relative_to_second>z.relative_to_fine)
        extrema[axis]={control:i,quantity:k,absolute:v.abs_difference,relative_to_fine:v.relative_to_second};
    }
  }
  const controls=[];
  let maximumEnergyDifference=0;
  const tuple=v=>[v.abs_difference,v.relative_to_second,v.passes_2pct,v.zero_denominator];
  for(const i of ids) {
    const mid=docs['middle'+i], fine=docs['fine'+i], start=docs['start'+i], row=docs['comparison'+i];
    const id=identity.controls[i], s=summary[i], state=fine.state, late=state.response, parent=id.legacy_x;
    const source=actual(i,mid,manifest,3009);
    require(s.stationary && s.stop===null && s.comparison_sha256===plan.sources['comparison'+i].sha256 &&
      same(s.current,mid.actual_field) && row.stationary && same(row.actual_field,mid.actual_field) &&
      id.target.degree===0 && id.target.target_mm===s.target_C_mm && mid.target_C_mm===s.target_C_mm &&
      late.C_mm===s.target_C_mm && row.contract===mid.contract && mid.contract===start.contract &&
      fine.control===i && state.original_x===parent && state.qualified && late.stationary &&
      id.fine_x===late.x && id.fine_x===state.current.x && fine.state.original_response.sha256===late.file.sha256 &&
      index.control_files[String(i)].sha256===plan.sources['fine'+i].sha256 && same(late.spaces,[2985,3045]),
      'Different fixed-C/S equilibrium or original parent');
    for(const [tag,n] of Object.entries(ruleBlocks)) {
      const emb=start.source[tag], g=emb.measured_original_source, bank=index.sources[tag], f=state.sources[tag];
      require(f.x===id.fine_x && f.qualified && f.completed_blocks===n && f.projected_inf<=2e-5 &&
        emb.original_published_field===parent && g.original_field===parent && g.completed_blocks===n &&
        g.original_source_document.sha256===state.actual_original_source.sha256 &&
        emb.retained_3009_gradient_sha256===id.gradient[tag] && emb.embedded_3009_x===id.embedded_x &&
        bank.completed===n && bank.sha256===g.shared_source_sha256 && bank.member===g.shared_source_member &&
        g.gradient_3045_sha256===fine[tag+'_initial_source'].full_g,'Different registered material source');
    }
    const columns={};
    for(const k of metrics) {
      const src3=mid.measured_sources.G3[k], src5=mid.measured_sources.G5[k];
      const integration=comparison(src3,src5,row.G3_to_G5[k]);
      require(same(integration,mid.between_two_integrations[k]),'Different rule comparison');
      tally(axes[0],i,k,integration);
      const old={},next={};
      for(const tag of ['G3','G5']) {
        const retained=mid.measured_sources[tag][k], upper=row.actual_3009_to_actual_3045[tag][k].second;
        const lower=row.original_2985_to_3009[tag][k].first;
        old[tag]=comparison(lower,retained,row.original_2985_to_3009[tag][k]);
        next[tag]=comparison(retained,upper,row.actual_3009_to_actual_3045[tag][k]);
        require(same(old[tag],mid.held_and_midpoint_comparison[tag][k]) &&
          (!primary.includes(k) || lower===start.observed[tag][k]),'Different embedded original quantity');
      }
      const old5=old.G5.first, new5=next.G5.second;
      const oldComparison=originalTuple(old5,new5), published=late.spatial_G5[k];
      const energy=['total_J','membrane_J','bending_J'].includes(k);
      // The source sweep resummed the same original field energy in its own tile order.
      if(energy) maximumEnergyDifference=Math.max(maximumEnergyDifference,Math.abs(published[0]-oldComparison[0]));
      const oldMatches=energy ? Math.abs(published[0]-oldComparison[0])<=1e-12+1e-8*Math.abs(old5) &&
        published[2]===oldComparison[2] && published[3]===oldComparison[3] : same(published,oldComparison);
      require(new5===late.G5[k] && oldMatches && same(late.quadrature[k],originalTuple(next.G3.second,new5)),
        'Different previous double-source or displacement-space record');
      tally(axes[1],i,k,old.G5);
      tally(axes[2],i,k,next.G5);
      columns[k]=[old5,src5,new5,tuple(integration),tuple(old.G5),tuple(next.G5)];
    }
    controls.push({control:i,target_C_mm:s.target_C_mm,contract:mid.contract,parent_2985:parent,
      embedded_x:id.embedded_x,embedded_3009_g:id.gradient,actual_3009:source,
      actual_3045:{field:state.current,sources:state.sources},G5_values_and_comparisons:columns});
  }
  return {body:'H010',degree:0,h_mm:.1,displacement_dimensions:identity.dimensions,
    natural_reference:identity.natural_H0,primary_metrics:primary,counts,maximum_primary_difference:extrema,
    maximum_resummed_2985_energy_difference_J:maximumEnergyDifference,
    columns:['2985_G5','3009_G5','3045_G5','3009_G3_to_G5','2985_to_3009_G5','3009_to_3045_G5'],
    comparison_fields:['absolute_difference','relative_to_second','passes_2pct','zero_denominator'],
    controls,intermediate_archive:plan.archive,original_fine_archive:index.archive,new_material_integrations:0,
    additional_equilibria_in_this_receive:0};
}

function originalTuple(a,b) {
  const d=Math.abs(a-b),r=b===0?null:d/Math.abs(b);
  return [d,r,r===null?d===0:r<=.02,b===0];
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
  fs.writeFileSync(destination,JSON.stringify(receive(plan,docs))+'\n');
}
if(process.argv[1] && pathToFileURL(path.resolve(process.argv[1])).href===import.meta.url) main();
