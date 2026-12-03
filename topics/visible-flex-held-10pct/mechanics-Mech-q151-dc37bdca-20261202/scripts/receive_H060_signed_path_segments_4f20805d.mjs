import {readFileSync,mkdirSync,writeFileSync} from 'node:fs';
import {join,resolve,basename} from 'node:path';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';

export function receive(manifestText,summaryText,rows,source,hash) {
  const m=JSON.parse(manifestText), s=JSON.parse(summaryText);
  if (m.source_sha!==source.producer || String(m.run_id)!==String(source.run) || m.case!==source.case ||
      hash(manifestText)!==source.manifest_sha256 || hash(summaryText)!==m.outputs['path_segment_summary.json'].sha256)
    throw Error('Different signed path producer or summary');
  const fields=['C_mm','S_mm','membrane_J','bending_J','total_J','C_reaction_N','S_constraint_reaction_N','torque_Nm',
    'quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs','projected_inf',
    'old_L1_reference_projected_inf','constraint_error_mm','pose_error','registration_min_eigen_mm2','min_area_ratio'];
  const headers=['label','degree','target_mm','rule',...fields,'node_x_sha256','checkpoint_sha256','node_contract'];
  const lines=[headers.join(',')], signed={},byRoute={};
  for (const [name,route] of Object.entries(s.routes)) {
    const ordered=[];
    let previous=null;
    for (const label of route.points) {
      const inSummary=s.points[label],raw=rows[inSummary.result],d=JSON.parse(raw);
      const signedDoc=m.outputs[inSummary.result],member=m.outputs[d.field.member];
      if (hash(raw)!==signedDoc.sha256 || signedDoc.sha256!==inSummary.sha256 ||
          member.sha256!==d.field.npz_sha256 || member.npy_raw_payload_sha256['x.npy']!==d.field.x_sha256 ||
          d.field.x_sha256!==inSummary.state.x_sha256 || d.G5.identity!==d.field.x_sha256 ||
          (previous!==null && previous!==d.actual_previous_parent.x_sha256))
        throw Error('Different numerical path member or preceding coefficient field for '+label);
      const tangent=['G3','G5'].map(rule=>{
        const row=d[rule];
        if (!(row.stationarity_gate===2e-5 && Number.isFinite(row.projected_inf))) throw Error('Incomplete projected residual');
        const values=fields.map(f=>row[f]??(f==='maximum_surface_abs'?Math.max(row.quadrature_exterior_abs,row.quadrature_interior_abs):''));
        lines.push([label,d.degree,d.target_mm??'',rule,...values,d.field.x_sha256,d.field.npz_sha256,d.node_contract].join(','));
        return row.projected_inf<=2e-5 && row.old_L1_reference_projected_inf<=2e-5 &&
               row.min_area_ratio>0 && row.registration_min_eigen_mm2>0 && Math.max(row.pose_error,row.constraint_error_mm)<=1e-8;
      }).every(Boolean);
      if (tangent!==d.L2_source_qualified) throw Error('Stationarity summary differs for '+label);
      const sq=d.source_quadrature;
      signed[label]={document:inSummary.result,sha256:signedDoc.sha256,original_K17_ordinal:d.original.ordinal,
        original_K17_x_sha256:d.original.original_x_sha256,actual_previous_x_sha256:d.actual_previous_parent.x_sha256,
        x_sha256:d.field.x_sha256,checkpoint_sha256:d.field.npz_sha256,field_member:d.field.member,
        accepted_steps:d.accepted_correction_steps,source_dual_residual_and_constraints:tangent,
        G3_G5_energy_force_amplitude_2pct:sq.energy_force_amplitude_2pct,
        G3_G5_mid_and_across_faces_2pct:sq.membrane_and_cross_surface_peak_2pct,
        separate_physical_faces_2pct:sq.each_physical_face_2pct,
        max_relative_G3_G5_among_defined_quantities:Math.max(...Object.values(sq.all_observables)
           .map(a=>a.relative_to_abs_fine).filter(a=>Number.isFinite(a)))};
      previous=d.field.x_sha256;
      ordered.push(label);
    }
    byRoute[name]={original_history:route.original_history,initial:route.initial,ordered,completed:route.complete};
  }
  if (Object.keys(signed).length!==Object.keys(s.points).length) throw Error('Not all returned source points were received');
  const csv=lines.join('\n')+'\n';
  return {csv,json:JSON.stringify({schema:'q151-authenticated-H060-original48-ring-source-path-segments-v1',
    ...source,request_sha256:m.request_sha256,script_sha256:m.script_sha256,summary_sha256:hash(summaryText),
    checked_original_run_member_hashes:true,independent_NPZ_binary_open_by_this_reducer:false,scope:'Authenticated per-point source and Actions manifest entries. A separate recomputation or reopening of the binary archive is not part of the small table reception.',
    csv_sha256:hash(csv),ordered_routes:byRoute,points:signed,sampled_force_intervals:s.sampled_force_intervals,
    full_five_curves_complete:s.full_five_curves_complete,full_phase_cycle_complete:s.full_phase_cycle_complete,
    adjacent_displacement_space_verified:s.complete_angular_or_displacement_space_verified,
    complete_fixed_sections_verified:false,continuous_interval_sign_certified:false},null,2)+'\n'};
}

if (process.argv[1] && import.meta.url===pathToFileURL(resolve(process.argv[1])).href) {
  const [dir,sourceFile,outDir,stem]=process.argv.slice(2);
  if (!stem || basename(stem)!==stem) throw Error('Usage: node receiver.mjs RUN_DIRECTORY SOURCE_JSON OUTPUT_DIRECTORY STEM');
  const source=JSON.parse(readFileSync(sourceFile,'utf8'));
  const manifest=readFileSync(join(dir,'run.json'),'utf8'), summary=readFileSync(join(dir,'output','path_segment_summary.json'),'utf8');
  const rows=Object.fromEntries(Object.values(JSON.parse(summary).points).map(r=>[r.result,readFileSync(join(dir,'output',r.result),'utf8')]));
  const report=receive(manifest,summary,rows,source,s=>createHash('sha256').update(s).digest('hex'));
  mkdirSync(outDir,{recursive:true});
  for (const [suffix,data] of Object.entries(report)) writeFileSync(join(outDir,stem+'.'+suffix),data);
}
