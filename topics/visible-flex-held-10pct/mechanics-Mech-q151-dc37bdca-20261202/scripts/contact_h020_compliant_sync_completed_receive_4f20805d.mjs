/** Reproduce the h=0.2 compliant/sync receipt from published small text files. */
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {dirname,join,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

function receive(files,hash) {
  const checked=(valid,error)=>{if(!valid)throw Error(error);};
  const run=JSON.parse(files.run),parent=JSON.parse(files.parent);
  const summary=JSON.parse(files.summary),resume=JSON.parse(files.resume),wrapper=JSON.parse(files.wrapper);
  const src={summary:'contact_held_complete_small.json',csv:'contact_held_complete_curve_small.csv',
    resume:'contact_resume.json',replay:'contact_resume_parent_replay.json',wrapper:'contact_run.json'};
  const source={};
  for(const [key,path] of Object.entries(src)){
    source[path]=hash(files[key]);
    checked(source[path]===run.outputs[path].sha256,'Wrong official small member '+path);
  }
  checked(hash(files.run)==='2d502ba30fa0d6f62d42b86551dc1beeddf3eead06b3f9d89bd3a6fd4d2221a3'&&
    run.run_id==='47050351115'&&run.source_sha==='0f7a63930d1f08cea9ebc593bd5810fbbbbaa916'&&
    hash(files.parent)===resume.identity.parent_receipt_sha256&&
    run.outputs['states.npz'].sha256===wrapper.state_archive_sha256&&
    summary.compact_csv_sha256===hash(files.csv)&&summary.postprocessing_equilibrium_solves===0&&
    resume.stage==='completed'&&resume.final.prefix_verified&&resume.final.verified_json_mirror,'Returned identities differ');
  const parse=(txt)=>{
    const lines=txt.trimEnd().split(/\r?\n/),keys=lines.shift().split(',');
    return lines.map(line=>{const v=line.split(',');checked(v.length===keys.length,'Unexpected CSV quoting or column count');
      return Object.fromEntries(keys.map((k,i)=>[k,v[i]]));});
  };
  const rows=parse(files.csv), groups={};
  for(const group of ['loaded','release']){
    const data=rows.filter(r=>r.group===group),old=summary.counts_and_gates[group];
    const count=pred=>data.filter(pred).length;
    const tally=key=>data.reduce((a,v)=>(a[v[key]]=(a[v[key]]||0)+1,a),{});
    const stats=groups[group]={count:data.length,native_stationary:count(v=>v.stationary==='True'),
      proper:count(v=>v.proper==='True'),original_independent:count(v=>v.independent_producer_pass==='True'),
      strict_global:tally('strict_global'),strict_global_regions_stationary:count(v=>v.strict_global==='passed'&&
        v.producer_regions_pass==='True'&&v.stationary==='True'&&v.proper==='True'),native_spectral_labels:tally('producer_spectrum')};
    checked(data.every((v,i)=>+v.index===i&&/^[a-f0-9]{64}$/.test(v.x_sha256))&&stats.count===old.count&&
      stats.native_stationary===old.native_stationary&&stats.proper===old.proper&&stats.original_independent===old.independent_producer_pass&&
      stats.strict_global_regions_stationary===old.strict_global_regions_and_native_stationary&&
      Object.entries(old.strict_global).every(([k,v])=>stats.strict_global[k]===v)&&
      Object.entries(old.producer_spectral_labels).every(([k,v])=>stats.native_spectral_labels[k]===v),'Count or gate discrepancy '+group);
    stats.least_Ritz_relative_to_reported_tolerance=old.least_Ritz_relative_to_reported_tolerance;
    stats.original_regional_failures_by_field=old.original_regional_failures_by_field;
    stats.strict_global_failures_by_field=old.strict_global_failures_by_field;
  }
  const loaded=rows.filter(r=>r.group==='loaded'),released=rows.filter(r=>r.group==='release');
  checked(loaded.length===145&&released.length===8&&resume.initial.saved_rows===145&&resume.initial.saved_releases===1&&
    resume.final.original_rows_unchanged===145&&resume.final.original_release_rows_unchanged===1&&
    resume.final.added_release_rows===7&&resume.readback.matched_fields===153,'Wrong retained or added row counts');
  const arrays=run.outputs['states.npz'].npy_raw_payload_sha256,orig=parent.outputs['states.npz'].npy_raw_payload_sha256;
  const retainedPayload={};
  for(const k of ['x.npy','d.npy','theta_deg.npy']){
    checked(arrays[k]===orig[k],'Different original loading coefficient or angle payload '+k);
    retainedPayload[k]=arrays[k];
  }
  const links=resume.final.release_parent_links;
  checked(links[0].x_sha256===orig['release_x.npy']&&links[0].d_sha256===orig['release_d.npy']&&
    released.every((r,i)=>r.x_sha256===links[i].x_sha256&&+r.from_index===links[i].source_index&&
      r.direction===links[i].hand&&loaded[+r.from_index].x_sha256===links[i].source_x_sha256),'Wrong release linkage');
  let work=0,energySumError=0,torqueSumError=0;
  const sweepWork={increasing:0,decreasing:0};
  for(const [i,r] of loaded.entries()){
    const t=5*(i<=72?i:144-i),direction=i<=72?'increasing':'decreasing';
    checked(Math.abs(+r.theta_deg-t)<1e-8&&r.direction===direction,'Different prescribed path');
    energySumError=Math.max(energySumError,Math.abs(+r.membrane_J+ +r.bending_J+ +r.contact_J+ +r.finger_J- +r.total_potential_J));
    torqueSumError=Math.max(torqueSumError,Math.abs(+r.upper_drive_torque_Nm+ +r.lower_drive_torque_Nm- +r.drive_torque_Nm));
    if(i){
      const p=loaded[i-1],w=.5*(+r.drive_torque_Nm+ +p.drive_torque_Nm)*(+r.theta_deg- +p.theta_deg)*Math.PI/180;
      work+=w;sweepWork[direction]+=w;
    }
  }
  const dU=+loaded.at(-1).total_potential_J- +loaded[0].total_potential_J;
  checked(Math.abs(work-summary.external_work.work_J)<1e-12&&Math.abs(dU-summary.external_work.delta_potential_J)<1e-12&&
    Object.keys(sweepWork).every(k=>Math.abs(sweepWork[k]-summary.external_work.sweeps[k].work_J)<1e-12)&&
    energySumError<1e-12&&torqueSumError<1e-12,'Recomputed energy or work differs');
  const peaks={};
  for(const k of ['drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm','plus_force_N','minus_force_N','membrane_J',
                  'bending_J','contact_J','finger_J','total_potential_J','C_over_C0','amplitude_ratio','surface_abs']){
    const p=loaded.reduce((a,b)=>Math.abs(+a[k])>=Math.abs(+b[k])?a:b);
    const reported=summary.loaded_extrema[k].max_abs;
    checked(+p.index===reported[0]&&+p[k]===reported[3],'Maximum differs '+k);
    peaks[k]=reported;
  }
  const halfTurns={};
  for(const dir of ['increasing','decreasing']){
    const segment=loaded.filter(r=>r.direction===dir),pairs=[];
    for(const r of segment){
      const u=segment.find(j=>Math.abs(+j.theta_deg- +r.theta_deg-180)<1e-8);
      if(u)pairs.push([r,u]);
    }
    const diff=(k,j)=>pairs.map(([a,b])=>({indices:[+a.index,+b.index],angles_deg:[+a.theta_deg,+b.theta_deg],
       absolute_difference:Math.abs(+a[k]- +b[j])})).sort((a,b)=>b.absolute_difference-a.absolute_difference)[0];
    halfTurns[dir]={same_sweep_pairs:pairs.length,max_torque_difference_Nm:diff('drive_torque_Nm','drive_torque_Nm'),
                    max_swapped_finger_difference_N:diff('plus_force_N','minus_force_N')};
  }
  return {schema:'q151-h020-compliant-sync-completed-small-receipt-v1',run:run.run_id,source_sha:run.source_sha,case:run.case,
    official_sha256:hash(files.run),parent_official_sha256:hash(files.parent),small_member_sha256:source,
    artifact:{id:15693880404,zip_bytes:1429460,github_sha256:'92b9efcc2e4acb88cd59d534a33a9c53788cb0333d03ddb1d8748f97c7d8ed8d',
      output_npz_sha256_from_official:run.outputs['states.npz'].sha256},
    original:resume.identity,original_loaded_payloads:retainedPayload,original_release_0_x_sha256:links[0].x_sha256,
    original_loading_retained:145,original_releases_retained:1,new_loading:0,new_releases:7,same_field_readbacks:153,
    producer_model_summarizer_sha256:summary.summarizer_sha256,counts:groups,actual_inconclusive_native_indices:resume.final.original_inconclusive_spectrum_indices,
    extrema_tuple:summary.extremum_tuple,loaded_absolute_peaks:peaks,fine_surface_abs_max:summary.independent_fine_loaded_extrema.independent_fine_surface_abs.max_abs,
    loading_work_J:work,by_sweep_work_J:sweepWork,delta_potential_J:dU,work_minus_delta_J:work-dU,
    max_energy_partition_disagreement_J:energySumError,max_torque_partition_disagreement_Nm:torqueSumError,
    largest_paired_work_terms:summary.external_work.largest_absolute_paired_contributions,half_turn_actual_branches:halfTurns,
    releases:summary.releases.map(r=>({index:r.index,from_index:r.from_index,theta_deg:r.theta_deg,hand:r.direction,
      C_over_C0:r.C_over_C0,amplitude_ratio:r.amplitude_ratio,total_potential_J:r.total_potential_J,
      strict_global:r.strict_global,original_regions:r.producer_regions_pass,spectrum:r.ritz_resolution})),
    scope:'Small published text members only. The producer verified the original and final NPZ in the physical job. ZIP identity is GitHub metadata. These finite results do not certify a converged full physical loop.'};
}

const base=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const out=join(base,'results/runs/47050351115/extension-1-resume-contact-h020-compliant-sync-L2-releases');
const prev=join(base,'results/runs/46926975423/extension-1-contact-h020-compliant-sync-L2/run.json');
const read=path=>readFileSync(path,'utf8');
const files={run:read(join(out,'run.json')),parent:read(prev)};
for(const [k,v] of Object.entries({summary:'contact_held_complete_small.json',csv:'contact_held_complete_curve_small.csv',
    resume:'contact_resume.json',replay:'contact_resume_parent_replay.json',wrapper:'contact_run.json'})){
  files[k]=read(join(out,'output',v));
}
const sha=bytes=>createHash('sha256').update(bytes).digest('hex');
const result=receive(files,sha);
const output=process.argv[2]??join(base,'results/contact_h020_compliant_sync_completed_receive_4f20805d.json');
writeFileSync(output,JSON.stringify(result,null,2)+'\n');
