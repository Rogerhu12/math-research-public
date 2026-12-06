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


function field(index, value, manifest) {
  const file='fields/i'+index+'/'+value.member;
  const n=manifest.outputs[file];
  require(n.sha256===value.sha256 && n.npy_raw_payload_sha256['x.npy']===value.x_sha256 &&
          n.npy_raw_payload_sha256['g.npy']===value.g_sha256,'Different archived field or Cartesian force at i'+index);
  return {file,...value};
}

export function receive(plan,docs) {
  const {prior,original,manifest,summary,identity,response,next,stop}=docs;
  const r=summary.results[0],old=response.original_2985_parent,v=response.actual_field;
  require(manifest.source_sha===plan.archive.source_commit && Number(manifest.run_id)===plan.archive.run_id &&
    manifest.solver_step==='success' && manifest.source_recovery==='success' &&
    plan.archive.archive_name.endsWith(manifest.case) && summary.h_mm===.2 && summary.degree===30 &&
    summary.contract===identity.contract && prior.contract===summary.contract &&
    original.h_mm===.2 && original.size==='H150' && original.degree===30 && original.n_coeff===2985 &&
    original.field.x_sha256===old.x_sha256 && old.x_sha256===identity.inputs.original_fields[0] &&
    old.point_sha256===plan.sources.original.sha256 && original.source_stationarity_both &&
    response.degree===30 && response.h_mm===.2 && response.physical_coefficients===3045 &&
    response.measured_fixed_directions===3037 && response.source_stationarity_on_resolved_section &&
    response.source_stationarity && response.full_3037_source_stationarity &&
    same(response.displacement_spaces,[2985,3045]) && !response.original_field_reused &&
    r.x===v.x_sha256 && r.iterations===v.iteration && v.iteration===response.correction_iterations &&
    r.file.sha256===plan.sources.response.sha256 && r.C_mm===response.target_C_mm &&
    prior.stopped[0].includes(v.x_sha256),'Different original full-amplitude field or material space');
  const actual=field('00',v,manifest), measured={};
  for(const [tag,blocks] of Object.entries(ruleBlocks)) {
    const s=response.measured_sources[tag],obs=s.current_force_provenance,n=manifest.outputs['fields/i00/'+obs.member];
    require(s.qualified && s.stationarity_pass && s.projected_inf<=2e-5 && s.min_area_ratio>0 &&
      obs.member.includes(v.x_sha256) && n.sha256===obs.sha256 &&
      n.npy_raw_payload_sha256['gradient.npy']===obs.gradient_sha256 &&
      obs.coverage.blocks===blocks && obs.coverage.restored>=0 && obs.coverage.restored<=blocks &&
      obs.coverage.sha256===obs.sha256 && same(obs.coverage.rule,identity.inputs.source_rules[tag==='G3'?0:1]),
      'Different qualified material integral '+tag);
    measured[tag]=s;
  }
  const counts={primary:{source:0,space:0,total:0},all:{source:0,space:0,total:0}};
  const source={},space={};
  for(const key of metrics) {
    source[key]=comparison(measured.G3[key],measured.G5[key],response.between_two_integrations[key]);
    space[key]=comparison(original.G5[key],measured.G5[key],response.original_2985_to_3045.G5[key]);
    for(const name of primary.includes(key)?['all','primary']:['all']) {
      counts[name].source+=Number(source[key].passes_2pct);counts[name].space+=Number(space[key].passes_2pct);
      counts[name].total++;
    }
  }
  require(same(Object.keys(prior.results),['11','12','13']) && same(Object.keys(summary.results),['0','11','12','13']) &&
    [11,12,13].every(i=>same(prior.results[i],summary.results[i])) && !summary.accepted_midpoint_recomputed &&
    summary.pending.length===21 && summary.pending.includes(1) && !summary.pending.some(i=>[0,11,12,13].includes(i)) &&
    stop.kind==='TimeoutError' && stop.reason===summary.stopped[1] && next.source==='G3' &&
    next.history.at(-1).iteration+1===next.field.iteration &&
    !manifest.outputs['fields/i01/material_midpoint_responses.json'],'Different subsequent correction boundary');
  const pending=field('01',next.field,manifest);
  return {body:'H020',h_mm:.2,degree:30,accepted_here:[0],reused_controls:[11,12,13],
    original_2985_field:old,source_reference:identity.inputs.old_reference,
    actual_3045_field:actual,C_target_mm:r.C_mm,physical_coefficients:3045,fixed_directions:3037,counts,
    primary_metrics:primary,measured_sources:measured,source_comparison:source,original_2985_to_3045_G5:space,
    subsequent_control_i1:{source:next.source,field:pending,accepted_steps:next.field.iteration,
      latest_energy_J:next.history.at(-1).energy_J,stop:stop.reason,dual_source_stationary:false},
    pending_controls:summary.pending,refined_path_continuation:summary.refined_path_continuation_between_distinct_C_established,
    archive:plan.archive};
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
