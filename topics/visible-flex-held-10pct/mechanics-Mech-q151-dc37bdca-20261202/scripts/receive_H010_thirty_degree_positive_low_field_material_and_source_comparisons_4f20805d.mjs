import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

function receive(plan, data) {
  function check(ok, message) { if (!ok) throw Error(message); }
  const {producer_manifest:m, field_result:r, progress:p, material:i, incoming:v,
         canonical:canon, wide, physical_plan:physical} = data;
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const f=r.field, w=p.sample_witness;
  check(Number(m.run_id)===plan.run_id && m.case===plan.case && m.source_sha===plan.run_head &&
        m.script_sha256===plan.script_sha256 && m.solver_step==='success' &&
        m.job.args.includes(plan.sources.physical_plan.sha256), 'Different execution source');
  for (const [key,member] of Object.entries({field_result:'low_well_joint_results.json',progress:'point/progress.json',
          material:'joint_identity.json',incoming:'original_low30_iteration_95.json'})) {
    check(m.outputs[member].sha256===plan.sources[key].sha256 && m.outputs[member].bytes===plan.sources[key].bytes,
          'Changed recorded document '+member);
  }
  check(physical.point_sha256===plan.sources.wide.sha256 && physical.canonical_low[1]===plan.sources.canonical.sha256 &&
        physical.parent===r.parent && r.prior_field.x_sha256===wide.actual_field.x_sha256 &&
        i.actual_previous_parent.x_sha256===physical.x_sha256 && p.actual_previous_parent.x_sha256===physical.x_sha256 &&
        Number(canon.degree)===30 && canon.h_mm===.1 && canon.n_coeff===3009 && canon.source_stationarity_both &&
        wide.h_mm===.1 && wide.control.degree===30 && r.degree===30 && r.h_mm===.1 && r.control.target_mm===null &&
        canon.control.target_mm===null && wide.control.target_mm===null,'Different amplitude prescription or original field');
  check(r.contract===i.contract && r.contract===p.contract && r.contract===v.numerical_owner.node_contract &&
        i.old_dimension===3711 && i.dimension===3735 && i.allowed_C_free_S_fixed===r.allowed_dimension &&
        r.allowed_dimension===3728 && i.registered_24.length===24 && r.full_39_work_reconstruction.length===39 &&
        r.full_39_work_reconstruction.every(row=>row.length===6) && p.field.x_sha256===f.x_sha256 &&
        v.field.iteration===95 && v.field.iteration<f.iteration && !r.deformed_stability_spectrum_computed &&
        m.outputs[f.member].sha256===f.npz_sha256 && m.outputs[f.member].npy_raw_payload_sha256['x.npy']===f.x_sha256 &&
        w.x_sha256===f.x_sha256 && m.outputs[w.file].sha256===w.sha256,'Different stored field or material coordinates');
  const work={};
  for (const [tag,count] of Object.entries({G3:328,G5_even:556,G5_odd:556})) {
    const src=r.source_force_files[tag], rule=src.archive.rule, out=m.outputs[src.file];
    const ob=r.measured[tag];
    check(src.archive.blocks===count && src.archive.sha256===out.sha256 &&
          src.reported_work_39.length===39 && src.old_force_reused===false && rule.order===(tag==='G3'?3:5) &&
          src.file==='work/'+tag+'/'+f.x_sha256+'.npz' && rule.nt===128 &&
          /^([0-9a-f]{64})$/.test(out.npy_raw_payload_sha256['witness.npy']) &&
          out.npy_raw_payload_sha256['done.npy']===(count===328?'45a6141f0a16273041a10b579a9b7e7be4198eb34dfeeaecfc9486a32b6cc776':'cfd37ef3256bf233599d326315e6633bb151b98a634269d16ead9e78c9bb38ef') &&
          r.measured[tag].all_three_stationary,'Different archived source block or projected force '+tag);
    work[tag]={file:src.file,sha256:out.sha256,joined_force_sha256:src.gradient_sha256,blocks:count,
               source_quadrature_u_sha256:rule.u_sha256,registered_virtual_work_count:src.reported_work_39.length};
  }
  const norms={};
  for(const [tag,ob] of Object.entries(r.measured)){
    const gate=ob.stationarity_gate, g=[ob.projected_inf,ob.retained_3711_inf,ob.canonical_3009_projected_inf];
    check(ob.all_three_stationary && Math.max(...g)<=gate && gate===.00002 && ob.constraint_pose_pass &&
          ob.registration_min_eigen_mm2>0 && ob.min_area_ratio>0 && ob.C_mm>0 && !ob.active_C_nonnegative,
          'Unqualified fixed-orientation field '+tag);
    norms[tag]={joint:g[0],retained:g[1],canonical:g[2],C_mm:ob.C_mm,S_mm:ob.S_mm,S_reaction_N:ob.S_constraint_reaction_N};
  }
  check(r.all_sources_stationary,'Source qualification absent');
  const even=r.measured.G5_even,combined=r.measured.G5_256;
  const peakNames={quadrature_mid_abs:'mid',quadrature_exterior_abs:'exterior',quadrature_interior_abs:'interior',maximum_surface_abs:'surface'};
  const withTraces={...combined};
  for (const [key,name] of Object.entries(peakNames)) withTraces[key]=Math.max(combined[key],r.physical_trace[name].value);
  function compare(name,previous,current) {
    const table=r[name], fields={};
    for (const [key,t] of Object.entries(table)) {
      const a=previous[key],b=current[key],diff=Math.abs(a-b),rel=b?diff/Math.abs(b):null,
            ok=b?diff<=.02*Math.abs(b):null;
      check(t.previous===a && t.current===b && t.absolute===diff && t.relative_to_current===rel && t.pass_2pct===ok,
            'Changed numerical comparison '+name+'/'+key);
      fields[key]={previous:a,current:b,absolute_difference:diff,relative_to_current:rel,passes_2pct:ok};
    }
    const failed=Object.keys(fields).filter(k=>fields[k].passes_2pct===false);
    return {fields,failed};
  }
  const comparisons={
    G3_to_G5_even:compare('G3_to_G5_even',r.measured.G3,even),
    G5_even_to_256:compare('G5_even_to_256',even,combined),
    canonical_3009_to_joint_3735:compare('canonical_low_to_joint_G5_even_same_measure',canon.G5,even),
    retained_3711_to_joint_3735:compare('retained_wide_to_joint_G5_256_with_same_traces',
       {...wide.source_G5_256,...wide.G5_256_peaks_including_material_traces},withTraces)
  };
  return {h_mm:r.h_mm,degree:r.degree,fixed_S_amplitude_C_free:true,run_id:plan.run_id,job_id:plan.job_id,
          source_artifact:plan.artifact,field:f,actual_starting_field:v.field,original_wide_field:r.prior_field,
          physical_dimension:i.dimension,fixed_S_dimension:r.allowed_dimension,source_blocks:work,
          projected_forces_and_controls:norms,source_stationarity:r.all_sources_stationary,
          response_comparisons:comparisons,material_trace:r.physical_trace,full_deformed_inertia:null,
          scope:'The actual positive-amplitude stationary point has fixed orientation. Deformed stability, the complete amplitude path and convergence of the failed responses remain open.',
          sources:plan.sources};
}
const base=dirname(dirname(fileURLToPath(import.meta.url)));
const plan=JSON.parse(readFileSync(join(base,'parameters/H010_thirty_degree_positive_low_field_material_and_source_comparisons_4f20805d.json'),'utf8'));
const data=Object.fromEntries(Object.entries(plan.sources).map(([key,source])=>{
  const path=join(base,source.path);
  const bytes=existsSync(path)?readFileSync(path):execFileSync('git',['-C',base,'show',source.ref+':./'+source.path],{maxBuffer:100000});
  if (bytes.length !== source.bytes || createHash('sha256').update(bytes).digest('hex') !== source.sha256) throw Error(source.path);
  return [key,JSON.parse(bytes)];
}));
writeFileSync(join(base,'results/source_receipts/H010_thirty_degree_positive_low_field_material_and_source_comparisons_4f20805d.json'),JSON.stringify(receive(plan,data),null,2)+'\n');
