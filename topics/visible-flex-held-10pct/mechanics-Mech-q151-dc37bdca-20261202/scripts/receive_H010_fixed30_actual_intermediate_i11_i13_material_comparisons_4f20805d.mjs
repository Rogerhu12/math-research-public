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
  const f=report.actual_field, prefix='fields/i'+i+'/';
  const stored=manifest.outputs[prefix+f.member];
  require(report.h_mm===.1 && report.degree===30 && report.physical_coefficients===dimension &&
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
  const {identity,summary,manifest,fine_manifest,physical_plan}=docs;
  require(identity.degree===30 && identity.h_mm===.1 && identity.fixed_C_S===3001 &&
    same(identity.dimensions,[2985,3009,3045]) && same(Object.keys(summary),['11','13']) &&
    same(Object.keys(identity.controls),['11','13']) && physical_plan.producer_manifest.sha256===plan.sources.fine_manifest.sha256 &&
    identity.request===plan.sources.physical_plan.sha256 && physical_plan.archive.archive_sha256===plan.fine_archive.archive_sha256,
    'Different source or constrained space');
  for(const [mf,arch] of [[manifest,plan.intermediate_archive],[fine_manifest,plan.fine_archive]])
    require(Number(mf.run_id)===arch.run_id && mf.source_sha===arch.source_commit && mf.source_recovery==='success' &&
      mf.solver_step==='success','Different original run');
  const counts={};
  for(const axis of ['intermediate_source','coarse_to_intermediate_G5','intermediate_to_fine_G5'])
    counts[axis]={primary_pass:0,primary_total:0,all_pass:0,all_total:0};
  function tally(axis,column,k) {
    const count=counts[axis];
    ++count.all_total;
    if(column.passes_2pct) ++count.all_pass;
    if(primary.includes(k)) {
      ++count.primary_total;
      if(column.passes_2pct) ++count.primary_pass;
    }
  }
  const controls=[];
  for(const i of [11,13]) {
    const id=identity.controls[i], row=summary[i], mid=docs['mid'+i], fine=docs['fine'+i], start=docs['start'+i];
    const middle=actual(i,mid,manifest,3009), upper=actual(i,fine,fine_manifest,3045), former=fine.original_2985_parent;
    require(physical_plan.fine_responses[i]===plan.sources['fine'+i].sha256 && former.i===i && former.degree===30 &&
      former.body==='H010' && former.x_sha256===id.legacy_x && fine.actual_field.x_sha256===id.fine_x &&
      row.control===i && row.stationary===true && row.stop===null && row.contract===mid.contract &&
      start.contract===mid.contract && row.target_C_mm===id.target.target_mm &&
      row.target_C_mm===mid.target_C_mm && row.target_C_mm===fine.target_C_mm &&
      same(row.current,mid.actual_field) && same(row.actual_field,mid.actual_field),'Different control or parent');
    const source={}, spatial={};
    for(const k of metrics) {
      const col=comparison(mid.measured_sources.G3[k],mid.measured_sources.G5[k],mid.between_two_integrations[k]);
      require(same(col,row.G3_to_G5[k]),'Different source comparison');
      source[k]=col;
      tally('intermediate_source',col,k);
    }
    for(const [tag,n] of Object.entries(ruleBlocks)) {
      const embedded=start.source[tag], raw=embedded.measured_original_source;
      require(embedded.original_published_field===id.legacy_x && raw.original_field===id.legacy_x &&
        raw.original_source_document.sha256===former.point_sha256 && raw.completed_blocks===n &&
        embedded.embedded_3009_x===id.embedded_x && embedded.retained_3009_gradient_sha256===id.gradient[tag] &&
        fine_manifest.outputs[raw.shared_source_member].sha256===raw.shared_source_sha256,'Different embedded source');
      const old={}, next={};
      for(const k of metrics) {
        const m=mid.measured_sources[tag][k], f=fine.measured_sources[tag][k];
        const baseline=raw.measured_same_field_energies_J[k] ?? fine.original_2985_to_3045[tag][k].first;
        if(primary.includes(k)) require(baseline===start.observed[tag][k],'Embedded energy or strain differs');
        old[k]=comparison(baseline,m,row.original_2985_to_3009[tag][k]);
        require(same(old[k],mid.held_and_midpoint_comparison[tag][k]),'Old value mismatch');
        next[k]=comparison(m,f,row.actual_3009_to_actual_3045[tag][k]);
        if(tag==='G5') {tally('coarse_to_intermediate_G5',old[k],k);tally('intermediate_to_fine_G5',next[k],k);}
      }
      spatial[tag]={from_2985_to_3009:old,from_3009_to_3045:next};
    }
    controls.push({i,target_C_mm:row.target_C_mm,contract:mid.contract,parent:former.x_sha256,
      embedded_field:id.embedded_x,embedded_gradient:id.gradient,intermediate:middle,fine:upper,
      intermediate_G3_to_G5:source,spatial_comparisons:spatial});
  }
  return {body:'H010',thickness_mm:.1,degree:30,natural_H0:identity.natural_H0,
    physical_dimensions:identity.dimensions,primary_metrics:primary,counts,controls,
    intermediate_archive:plan.intermediate_archive,comparison_archive:plan.fine_archive,
    scope:'Two measured fixed-amplitude controls on the 30 degree path. Each source comparison uses one stationary field. Displacement-space comparisons use independently stationary fields at the same control.'};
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
