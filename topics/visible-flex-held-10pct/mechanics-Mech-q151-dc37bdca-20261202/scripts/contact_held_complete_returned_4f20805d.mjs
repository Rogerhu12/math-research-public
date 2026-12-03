import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';

export function receive(runText,subset,files,artifact,hash,sequenceText){
 const run=JSON.parse(runText),names=['contact_held_complete_small.json','contact_held_complete_curve_small.csv','held_physical_readback.json','held_physical_loaded.csv','held_physical_release.csv'];
 if(artifact.name!=='q151-extension-'+run.run_id+'-'+run.attempt+'-'+run.case)throw Error('Wrong originating artifact');
 let companion;
 if(run.solver_step!=='success'){
    const signed=run.outputs['held_two_cases_sequence.json'];
    if(run.solver_step!=='failure'||!sequenceText||!signed||hash(sequenceText)!==signed.sha256||
      unescape(encodeURIComponent(sequenceText)).length!==signed.bytes)throw Error('Missing signed independent reception');
    const q=JSON.parse(sequenceText),reader=q.stages.original_h040_compliant_sync,other=q.stages.actual_h020_fixed_sync_from_130;
    if(run.run_id!=='47096280639'||run.source_sha!=='eae67ce7f3ac8d071d635bfa90a1abcb99688c82'||
      q.received_plan_sha256!=='d49652b657826034368c8f6f917daa8b8c458a1417e99e9619adef6e362e3379'||
      subset!=='held_h040cs/contact-h040-compliant-sync-L2'||reader.returncode!==0||reader.status!=='completed'||
      reader.actual_sha256!==reader.expected_sha256||reader.actual_sha256!=='e94fbfd6ac1b73b0bead687f4db70a4a0737128657d5062e49fa5c4a2e23d1bb'||
      !q.original_archive_read_succeeded||q.actual_native_continuation_succeeded||other.returncode===0)throw Error('Other stage or wrong physical archive');
    companion={sequence_sha256:signed.sha256,parent_job_status:run.solver_step,archive_stage:reader,independent_h020_stage:other};
 }
 const members={};for(const n of names){const k=subset?subset+'/'+n:n,m=run.outputs[k];if(!m||m.sha256!==hash(files[n])||m.bytes!==unescape(encodeURIComponent(files[n])).length)throw Error('Received bytes differ '+n);members[k]=m;}
 const c=JSON.parse(files[names[0]]),p=JSON.parse(files[names[2]]);
 if(c.compact_csv_sha256!==hash(files[names[1]])||p.table_sha256[names[3]]!==hash(files[names[3]])||p.table_sha256[names[4]]!==hash(files[names[4]]))throw Error('Producer table cross-hash mismatch');
 function rows(s){const grid=[];let cells=[],buf='',q=false;
  for(let i=0;i<s.length;i++){const v=s[i];if(v==='"'){if(q&&s[i+1]==='"'){buf+='"';i++;}else q=!q;}
   else if(v===','&&!q){cells.push(buf);buf='';}else if(v==='\n'&&!q){cells.push(buf.replace(/\r$/,''));grid.push(cells);cells=[];buf='';}else buf+=v;}
  if(q)throw Error('Incomplete CSV');if(buf||cells.length){cells.push(buf.replace(/\r$/,''));grid.push(cells);}
  return grid.slice(1).map(c=>Object.fromEntries(grid[0].map((k,i)=>[k,c[i]])));}
 const force=rows(files[names[1]]),loaded=rows(files[names[3]]),release=rows(files[names[4]]);
 const quantities=['membrane_J','bending_J','shell_J','middle_abs','exterior_abs','interior_abs','surface_min','surface_max'];
 for(const [group,rr] of [['loaded',loaded],['release',release]]){
  const traced=force.filter(v=>v.group===group);
  if(traced.length!==rr.length||rr.length!==p.counts[group].count)throw Error('Wrong archived count '+group);
  let count={};for(let i=0;i<rr.length;i++){let z=rr[i],q=traced[i];
   if(z.x_sha256!==q.x_sha256||+z.index!==i||+q.index!==i)throw Error('Different Cartesian field '+group+i);
   let bad=false,zero=false;for(const n of quantities){const a=+z['coarse_'+n],b=+z['fine_'+n];
   if(!Number.isFinite(a)||!Number.isFinite(b))throw Error('Undefined field');if(b===0)zero=true;else if(Math.abs(a-b)/Math.abs(b)>.02)bad=true;}
   const cls=bad?'failed':zero?'undefined_zero_fine':'passed';if(cls!==z.field_measurement)throw Error('Different same-field gate '+i);
   count[cls]=(count[cls]||0)+1;}
  for(const k of Object.keys(count))if(count[k]!==p.counts[group].physical_same_field_2pct[k])throw Error('Gate count differs');
 }
 const peaks={};
 for(const n of [...quantities,'surface_abs']){
  const get=(z,level)=>n==='surface_abs'?Math.max(Math.abs(+z[level+'_surface_min']),Math.abs(+z[level+'_surface_max'])):+z[level+'_'+n];
  function max(level){const row=loaded.reduce((a,b)=>(n==='surface_min'?get(b,level)<get(a,level):n==='surface_max'?get(b,level)>get(a,level):Math.abs(get(b,level))>Math.abs(get(a,level)))?b:a);return {value:get(row,level),index:+row.index,
          theta_deg:+row.theta_deg,control:row.control,x_sha256:row.x_sha256};}
  const a=max('coarse'),b=max('fine');peaks[n]={coarse:a,fine:b,relative_to_fine:b.value?Math.abs(a.value-b.value)/Math.abs(b.value):null};
 }
 const fine=c.independent_fine_loaded_extrema.independent_fine_surface_abs.max_abs;
 if(Math.abs(peaks.surface_abs.fine.value-fine[3])>1.e-12||peaks.surface_abs.fine.index!==fine[0])throw Error('Independent surface envelope mismatch');
 const L=c.loaded_extrema;
 return {schema:'q151-complete-held-cycle-certified-text-and-angular-envelope-v1',source:{run:run.run_id,case:run.case,source_sha:run.source_sha,
  job:artifact.job_id,artifact_id:artifact.id,zip_sha256:artifact.digest.slice(7),zip_bytes:artifact.size_in_bytes,official_sha256:hash(runText),small_output_members:members,...(companion?{independently_completed_archive_stage:companion}:{})},
  original_native_and_readback:p.received,original_input_identity:p.archived_inputs,counts:c.counts_and_gates,
  scope_specific_same_field:Object.fromEntries(['loaded','release'].map(g=>[g,p.counts[g].physical_same_field_2pct])),
  native_vs_fine:Object.fromEntries(['loaded','release'].map(g=>[g,p.counts[g].native_sampling_to_independent_fine.status])),
  sampled_whole_cycle_sensor_extrema:{max_abs_control_torque_Nm:L.drive_torque_Nm.max_abs,plus_hand_force_N:L.plus_force_N.max_abs,minus_hand_force_N:L.minus_force_N.max_abs,
   max_total_potential_J:L.total_potential_J.max_abs,min_true_two_component_amplitude_ratio:L.amplitude_ratio.min,max_true_two_component_amplitude_ratio:L.amplitude_ratio.max},
  independent_whole_loaded_cycle_peaks:peaks,all_nine_sampled_angular_peaks_within_two_percent:Object.values(peaks).every(x=>x.relative_to_fine!==null&&x.relative_to_fine<=.02),
  work:c.external_work,releases:c.releases,release_count:release.length,
  scope:'Received 145 archived loaded and all stored release fields. Adjacent readback maxima are calculated over sampled controls. State-by-state stationarity, source-space/penalty refinement, branch continuity and continuous-angle extrema retain their own tests.'};
}

if(process.argv[2]){
 const [run,dir,prefix,art,out,sequence]=process.argv.slice(2);const read=f=>fs.readFileSync(f,'utf8');
 const names=['contact_held_complete_small.json','contact_held_complete_curve_small.csv','held_physical_readback.json','held_physical_loaded.csv','held_physical_release.csv'];
 const fs0=Object.fromEntries(names.map(k=>[k,read(path.join(dir,k))]));
 fs.writeFileSync(out,JSON.stringify(receive(read(run),prefix,fs0,JSON.parse(read(art)),s=>createHash('sha256').update(s).digest('hex'),sequence?read(sequence):undefined),null,2)+'\n');
}
