import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {pathToFileURL} from 'node:url';

function requireValue(value,message) { if (!value) throw Error(message); }

export function receive(plan,read,hash) {
  const get=k=>{const text=read(k);requireValue(hash(text)===plan.documents[k],'Different signed output '+k);return JSON.parse(text)};
  const pair=get('rule_pair.json'), reference=get('actual_M7_to_M9_transfer.json'), identity=get('continuation_identity.json'), previous=get('restoration.json');
  requireValue(pair.contract===identity.contract && pair.contract===reference.contract && pair.contract===previous.contract &&
    previous.source===plan.resumed_from && pair.angle_deg===plan.angle_deg && pair.both_center_equations_solved &&
    pair.native_grid[0]===48 && pair.native_grid[1]===128 && reference.structure.K===plan.K && reference.structure.new_M===9 &&
    reference.structure.new_size===19*3*plan.K+15 && reference.shared_native_reference.reference_h_mm===pair.reference_seed_h_mm &&
    reference.shared_native_reference.completed_rows===464 && reference.shared_native_reference.K81_M7_block_used &&
    reference.shared_native_reference.K65_M9_block_used && reference.shared_native_reference.intersection_exact &&
    reference.natural_metric_sha256===reference.shared_native_reference.H0_sha256,
    'Different physical field, old member, original ring or allowed space');
  const centers={};
  for (const [label,N] of [['G3',328],['G5',556]]) {
    const progress=get(label+'/progress.json');
    const ip=label+'/states/blocks/full_section/index.json';
    const idx=get(ip);
    const c=pair.centers[label],obs=progress.latest_observation,proof=progress.source_block_coverage.full_section;
    requireValue(progress.x_sha256===c.x_sha256 && c.x_sha256===obs.x_sha256 &&
      progress.checkpoint_sha256===c.checkpoint_sha256 && label+'/'+progress.checkpoint_file===c.checkpoint_file &&
      progress.h_mm===c.h_mm && progress.C_mm===c.C_mm && progress.h_mm===obs.h_mm && progress.C_mm===obs.C_mm &&
      progress.status==='solved' && c.status==='solved' && progress.angle_deg===plan.angle_deg &&
      progress.K===plan.K && progress.M===9 && c.order===progress.order && obs.physical_coefficients===reference.structure.new_size &&
      obs.all_fixed_coefficients===obs.physical_coefficients-8 && obs.full_section_passes && obs.derivative_passes &&
      obs.fixed_section_minimum_resolved && obs.fixed_section_lambda_min>0 && obs.negative===0 && obs.near_zero===0 &&
      obs.transversality_observed && proof.completed_blocks===N && proof.index_sha256===plan.documents[ip] &&
      idx.phase==='full_section' && idx.total===N && idx.completed===N && idx.contract_sha256===proof.contract_sha256,
      'Unresolved or different physical fold center '+label);
    const names=['H','force','force_bend','probe_fd','strain','totals'];
    requireValue(names.length===Object.keys(idx.members).length && names.every(k=>Array.isArray(idx.members[k])&&idx.members[k].length>0) &&
      idx.members.H.at(-1).stop===obs.physical_coefficients**2 && idx.members.force.at(-1).stop===obs.physical_coefficients &&
      idx.members.force_bend.at(-1).stop===obs.physical_coefficients, 'Incomplete original tangent or force directory');
    centers[label]={field_sha256:c.x_sha256,field_member:c.checkpoint_file,field_npz_sha256:c.checkpoint_sha256,
      source_blocks:N,fixed_dimension:obs.all_fixed_coefficients,lambda_min:obs.fixed_section_lambda_min,lambda_max:obs.fixed_section_lambda_max,
      projected_inf:obs.projected_inf,force_N:obs.force_N,k_N_per_mm:obs.k_N_per_mm,direct_schur_N_per_mm:obs.direct_schur_N_per_mm,
      dr_dh_N_per_mm:obs.dr_dh_N_per_mm,energy_J:obs.energy_J,membrane_J:obs.membrane_J,bending_J:obs.bending_J,
      mid_abs:obs.mid_abs,exterior_abs:obs.exterior_abs,interior_abs:obs.interior_abs,
      h_mm:c.h_mm,C_mm:c.C_mm,hessian_index_sha256:proof.index_sha256};
  }
  requireValue(centers.G3.field_sha256===centers.G5.field_sha256,'This receiver is registered for the same G3/G5 location');
  const q=pair.angular_M7_to_M9.h_mm,delta=Math.abs(q.fine-q.coarse)/Math.abs(q.fine);
  requireValue(q.fine===centers.G5.h_mm && q.coarse===pair.original.h_mm && delta===q.relative_to_abs_fine &&
    pair.critical_h_adjacent_angular_2pct===(delta<=.02) && !pair.source_side_brackets_verified &&
    !pair.new_side_points_solved,'Inconsistent spatial or branch classifications');
  return {producer:plan,geometry:'H150 same original 48-ring controls, retained F15 material space',branch:pair.physical_branch,
    centers,reference_h_mm:pair.reference_seed_h_mm,prior_M7:pair.original,source_rule_h_and_C:pair.source_rule_h_and_C,
    angular_M7_to_M9:pair.angular_M7_to_M9,same_source_center_observables:pair.source_center_observables,
    adjacent_M_h_qualified:pair.critical_h_adjacent_angular_2pct,actual_both_sides_in_M9:false,
    complete_material_phase_stationarity_tested:false,NPZ_arrays_opened_by_this_small_receiver:false};
}

if (process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href) {
  const [base,config,output]=process.argv.slice(2);
  const plan=JSON.parse(fs.readFileSync(config,'utf8'));
  const folder=path.join(base,'results','runs',String(plan.run),'extension-1-'+plan.case);
  const raw=fs.readFileSync(path.join(folder,'run.json'));
  const git=crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
  requireValue(raw.length===plan.manifest_bytes && git===plan.manifest_git_blob_sha1,'Changed official full manifest');
  const mf=JSON.parse(raw);
  requireValue(String(mf.run_id)===String(plan.run) && mf.source_sha===plan.source_commit && mf.script_sha256===plan.entry_sha256 &&
    mf.solver_step==='success' && mf.case===plan.case && Object.entries(plan.documents).every(([k,v])=>mf.outputs[k].sha256===v),'Different native production');
  const result=receive(plan,k=>fs.readFileSync(path.join(folder,'output',k),'utf8'),
    text=>crypto.createHash('sha256').update(text).digest('hex'));
  for (const c of Object.values(result.centers)) {
    const item=mf.outputs[c.field_member];
    requireValue(item.sha256===c.field_npz_sha256 && item.npy_raw_payload_sha256['x.npy']===c.field_sha256,'Different producer x');
  }
  fs.mkdirSync(path.dirname(output),{recursive:true});
  fs.writeFileSync(output,JSON.stringify(result,null,2)+'\n');
}
