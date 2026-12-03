import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

function requireTruth(ok,message) {
  if (!ok) throw Error(message);
}
function compare(lo,hi) {
  const absolute=Math.abs(hi-lo);
  const relative=hi===0?null:absolute/Math.abs(hi);
  return {coarse:lo,fine:hi,absolute_difference:absolute,relative_to_abs_fine:relative,adjacent_2pct:relative===null?null:relative<=.02};
}
function closeEn(x,y) {
  return Number.isFinite(x)&&Number.isFinite(y)&&Math.abs(x-y)<=64*Number.EPSILON*Math.max(Math.abs(x),Math.abs(y),1e-18);
}
function fields(object,keys) { return Object.fromEntries(keys.map(key=>[key,object[key]])); }
function handle(kind,p,docs){
  if(kind==='M11'){
    const summary=docs.summary, out={};
    for(const name of ['well30','zero90']){
      const d=docs[name],s=summary.fields[name];
      const controls=Object.keys(d.reaction_comparisons);
      requireTruth(d.current_128_and_256_full_and_retained_stationary&&d.energy_and_gradient_angular_axis_qualified&&d.complete&&
        d.x_sha256===s.x_sha256&&s.sha256===p.members[name].sha256,'Wrong signed M11 field or criterion');
      for(const obj of [d.observable_comparisons,d.reaction_comparisons]){
        for(const [key,x] of Object.entries(obj)){
          const y=compare(x.original_128,x.combined_256);
          requireTruth(y.adjacent_2pct===x.adjacent_2pct&&closeEn(x.absolute_difference,y.absolute_difference)&&
            (y.relative_to_abs_fine===null?x.relative_to_abs_256===null:closeEn(x.relative_to_abs_256,y.relative_to_abs_fine)),
            'Changed M11 observable '+key);
        }
      }
      const full=d.combined_256;
      out[name]={field:d.x_sha256,control:d.control,source_field:d.source_field,gradient_payloads:d.arrays,
        two_source_angular_first_variations_valid:true,full_projected_inf:full.projected_inf,
        retained_M9_projected_inf:full.retained_M9_projected_inf,physical_reactions:fields(full,['C_reaction_N','torque_Nm']),
        source_256:full.source_observables,relative_to_256:Object.fromEntries(Object.entries(d.observable_comparisons).map(([k,v])=>[k,v.relative_to_abs_256])),
        reaction_angular_metrics:Object.fromEntries(controls.map(k=>[k,d.reaction_comparisons[k].relative_to_abs_256]))};
    }
    return {source:p.origin,contract:summary.contract,fields:out,new_equilibria:0,new_H_blocks:0,new_eigenvalues:0};
  }
  if(kind==='fold'){
    const p0=docs.center,prev=p0.original,levels={};
    for(const k of ['G3','G5']){
      const point=p0.centers[k],z=point.observation;
      requireTruth(point.status==='solved'&&point.K===65&&point.M===7&&z.all_fixed_coefficients===2932&&
        z.negative===0&&z.near_zero===0&&z.fixed_section_minimum_resolved&&Math.abs(z.force_N)<=1e-7&&Math.abs(z.k_N_per_mm)<=3e-6&&z.projected_inf<=1e-8,
        'Wrong true source center');
      levels[k]={h_mm:point.h_mm,C_mm:point.C_mm,x_sha256:point.x_sha256,checkpoint_sha256:point.checkpoint_sha256,
        ...fields(z,['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs','projected_inf','force_N',
        'k_N_per_mm','direct_schur_N_per_mm','fixed_section_lambda_min','fixed_section_lambda_max','all_fixed_coefficients','finite_section_force_correction_N'])};
    }
    const hc=compare(prev.h_mm,levels.G5.h_mm);
    requireTruth(closeEn(hc.relative_to_abs_fine,p0.angular_M5_to_M7.h_mm.relative_to_abs_fine)&&
      p0.both_center_equations_solved&&p0.critical_h_radial_source_2pct&&p0.native_grid.join(',')==='48,128,21,5'&&p0.angle_deg===60,'Wrong angular comparison');
    return {source:p.origin,angle_deg:60,K:65,M:7,original_native_control_grid:p0.native_grid,
      branch:'coalescence of the near-full local equilibrium and the saddle',center:levels,M5_parent:prev,
      critical_h_same_K_M5_to_M7:hc,h_G3_to_G5:compare(levels.G3.h_mm,levels.G5.h_mm),
      C_same_K_M5_to_M7:compare(prev.C_mm,levels.G5.C_mm),M7_new_side_points_solved:p0.new_side_points_solved,
      radial_K_comparison_at_M7:p0.adjacent_radial_space_at_M7_measured,finite_space_center_only:true};
  }
  const summary={};
  for(const [key,d] of Object.entries(docs)){
    const k=d.target_K,bar=d.common_wall_barrier;
    requireTruth(d.actual_h_mm===.005&&d.M===5&&d.angle_deg===90&&d.native_grid.join(',')==='64,128,25,5'&&bar.real_pair_both_rules&&bar.barrier_source_2pct,'Wrong common wall/ring/pair');
    const points={};
    for(const level of ['G3','G5']){
      const a=d.points.saddle[level],b=d.points.minimum[level],delta=a.observation.energy_J-b.observation.energy_J;
      requireTruth(a.status==='solved'&&b.status==='solved'&&a.observation.radial_type==='saddle'&&b.observation.radial_type==='minimum'&&
        a.h_mm===b.h_mm&&b.h_mm===d.actual_h_mm&&delta>0&&closeEn(delta,bar[level].saddle_minus_well_J)&&
        closeEn(delta/bar.prescribed_bending_J,bar[level].ratio_to_prescribed),'Wrong observed barrier');
      points[level]={...bar[level],saddle:{state:a.state,x_sha256:a.x_sha256,C_mm:a.C_mm,observation:a.observation},
        minimum:{state:b.state,x_sha256:b.x_sha256,C_mm:b.C_mm,observation:b.observation}};
    }
    summary[key]={K:k,source:p.members[key].origin,original_actual_source:d.actual_parent,B_iso_J:bar.prescribed_bending_J,points,
      deltaU_G3_to_G5:compare(points.G3.saddle_minus_well_J,points.G5.saddle_minus_well_J)};
  }
  const a=summary.K49,b=summary.K65,spatial={};requireTruth(a.K===49&&b.K===65&&a.B_iso_J===b.B_iso_J,'Different prescribed comparison');
  for(const order of ['G3','G5']){
    const aa=a.points[order],bb=b.points[order],pair={};
    for(const role of ['saddle','minimum']){
      const c=aa[role].observation,d=bb[role].observation;
      pair[role]=Object.fromEntries(['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'].map(k=>[k,compare(c[k],d[k])]));
      pair[role].C_mm=compare(aa[role].C_mm,bb[role].C_mm);
      pair[role].maximum_both_faces=compare(Math.max(c.exterior_abs,c.interior_abs),Math.max(d.exterior_abs,d.interior_abs));
    }
    spatial[order]={saddle_minus_well_J:compare(aa.saddle_minus_well_J,bb.saddle_minus_well_J),
      ratio:compare(aa.ratio_to_prescribed,bb.ratio_to_prescribed),fields:pair};
  }
  return {h_mm:.005,angle_deg:90,M:5,native_control_grid:[64,128,25,5],levels:summary,same_wall_K49_to_K65:spatial,
    new_folds_or_equilibria:0,thin_limit_verified:false};
}

const [base,plan,out]=process.argv.slice(2);
if(!base||!plan||!out)throw Error('Usage: node receive_actual_M11_fold_and_h005_4f20805d.mjs TASK_ROOT PLAN_JSON OUT_DIR');
const h=data=>crypto.createHash('sha256').update(data).digest('hex');
const records=JSON.parse(fs.readFileSync(plan));
fs.mkdirSync(out,{recursive:true});
for(const [kind,p] of Object.entries(records)){
  const docs={};
  for(const [label,z] of Object.entries(p.members)){
    const f=path.join(base,z.path),raw=fs.readFileSync(f);
    requireTruth(h(raw)===z.sha256,'Changed signed small receipt '+z.path);
    const origin=z.origin||p.origin;
    const manifest=fs.readFileSync(path.join(base,origin.folder,'run.json'));
    const blob=crypto.createHash('sha1').update('blob '+manifest.length+'\0').update(manifest).digest('hex');
    requireTruth(blob===origin.manifest_git_blob_sha1&&manifest.length===origin.manifest_bytes,'Different physical manifest');
    const m=JSON.parse(manifest);
    requireTruth(m.solver_step==='success'&&m.source_sha===origin.production_source&&Number(m.run_id)===origin.run_id&&
      m.case===origin.case&&m.outputs[z.member].sha256===z.sha256,'Wrong signed numerical producer');
    docs[label]=JSON.parse(raw);
    if(kind==='M11'&&label!=='summary'){
      const a=docs[label].arrays;
      const entry=m.outputs['points/'+label+'/'+a.file];
      requireTruth(entry.sha256===a.sha256&&entry.npy_raw_payload_sha256['x.npy']===a.x_sha256&&
        entry.npy_raw_payload_sha256['combined_256_gradient.npy']===a.combined_256_gradient_sha256,'Wrong angular payload');
    } else if(kind==='fold'){
      for(const item of Object.values(docs[label].centers))
        requireTruth(m.outputs[item.checkpoint_file].sha256===item.checkpoint_sha256&&
          m.outputs[item.checkpoint_file].npy_raw_payload_sha256['x.npy']===item.x_sha256,'Wrong center NPZ');
    } else if(kind==='wall'){
      for(const both of Object.values(docs[label].points))for(const item of Object.values(both))
        requireTruth(m.outputs[item.state].sha256===item.npz_sha256&&m.outputs[item.state].npy_raw_payload_sha256['x.npy']===item.x_sha256,
          'Wrong fixed-wall root member');
    }
  }
  fs.writeFileSync(path.join(out,p.filename),JSON.stringify(handle(kind,p,docs),null,2)+'\n');
}
