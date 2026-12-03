/** Reproduce the compact receipt of the two officially returned K25 cases. */
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {dirname,join,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

function receiveK25(files,hash) {
 const require=(b,m)=>{if(!b)throw Error(m);};
 const run=JSON.parse(files.run),state=JSON.parse(files.status);
 require(hash(files.run)==="02a8080cd938ec676c11ab2d9e5c2fb7fb0e9e4d34d57ea0c5a5f53668e0370e","Different official first reception");
 require(run.source_sha==="d48bc62cd9963c9ff73cffdffbb738db8ef7d540"&&run.solver_step==="success"&&run.case==="H150-K25-h010-h060-first-reception","Unexpected producer");
 require(state.new_equilibrium_solves===0&&state.new_integrations===0&&state.physical_convergence_accepted===false,"Different reception scope");
 const checked=(name,text)=>{require(run.outputs[name].sha256===hash(text),"Output identity differs "+name);return JSON.parse(text);};
 checked("K25_first_reception_status_4f20805d.json",files.status);
 const cases=[];
 for(const h of ["010","060"]){
  const stem="free_shell_H150_h"+h+"_K25_",summaryPath="results/"+stem+"summary_4f20805d.json",auditPath="results/"+stem+"archive_audit_4f20805d.json";
  const a=checked(auditPath,files[h+"_archive_audit"]),s=checked(summaryPath,files[h+"_summary"]);
  require(a.verified_member_count===405&&a.verified_state_npz===396&&a.verified_raw_payloads===1188&&a.verified_parent_links===396,"Incomplete original archive");
  require(a.native_space.nr===64&&a.native_space.nt===128&&a.native_space.K===25&&a.native_space.M===5&&s.C0_mm===a.native_space.C0_mm,"Different native material ring");
  require(a.new_equilibrium_solves===0&&a.new_field_integrations===0&&a.physical_case_converged===false&&s.profiles.length===5&&s.phase_cycle.counts.every(x=>x===73),"Changed path scope");
  const paths={};
  for(const p of ["amplitude","cycle"]){const q=a.paths[p];paths[p]={counts:q.counts,producer_fine_global_regional_combinations:q.producer_fine_global_regional_combinations,fine_stationarity_strict_global_producer_region_combinations:q.fine_stationarity_strict_global_producer_region_combinations,native_spectra_checked:q.native_spectra_checked,native_checked_spectra_with_negative_modes:q.native_checked_spectra_with_negative_modes,global_fine_path_peaks:q.global_fine_path_peaks,zero_fine_values:q.zero_fine_values,readback_grids:q.readback_grids};}
  const profiles=s.profiles.map(q=>({alpha_deg:q.degree,native_full:{total_J:q.start.total_J,membrane_J:q.start.membrane_J,bending_J:q.start.bending_J,amplitude_reaction_N:q.start.amplitude_reaction_N},native_zero:{total_J:q.zero.total_J,membrane_J:q.zero.membrane_J,bending_J:q.zero.bending_J,rms_B_mm:q.zero.rms_distance_B_mm,amplitude_reaction_N:q.zero.amplitude_reaction_N},sampled_min:{C_over_C0:q.min.C_over_C0,total_J:q.min.total_J},sampled_order:q.full_to_zero_order,sampled_start_to_peak_J:q.start_to_peak_rise_J,sampled_later_rise_J:q.sampled_max_later_rise_J,radial_force_zero_brackets_C_over_C0:q.radial_zero_brackets,max_fixed_history_gap_J:q.max_fixed_history_gap_J}));
  const outputs=Object.fromEntries(Object.entries(run.outputs).filter(([name])=>name.includes(stem)));
  cases.push({case:s.case,native_space:a.native_space,original_run:a.producer_run,original_job:a.producer_job,original_run_sha256:a.original_run_sha256,original_archive:{id:a.original_archive_id,sha256:a.original_archive_sha256},verified:{members:a.verified_member_count,states:a.verified_state_npz,arrays:a.verified_raw_payloads,parent_links:a.verified_parent_links},outputs,tracked_ring_readback:a.tracked_ring_readback,independent_gates:s.independent_gates,strict_paths:paths,profiles,phase_30_well:s.phase_controlled_30deg_well,zero_minus_30well_fixed_fields:a.thirty_degree_zero_minus_well_fixed_fields_J,phase_cycle:{counts:s.phase_cycle.counts,peak_absolute_torque:s.phase_cycle.peak_absolute_torque,max_forward_return_difference:s.phase_cycle.max_forward_return_difference,selected_forward:s.phase_cycle.forward.filter(r=>[0,5,15,30,40,45,90,135,180].includes(r.degree))},physical_case_converged:false});
 }
 return {schema:"q151-H150-K25-two-cases-received-v1",session:"Mech-q151-4f20805d-20261202",producer_run:47054153314,producer_job:144073334492,compute_commit:run.source_sha,publication_commit:"620aecaba67cf3b07f28f242c75cd93ddfd77252",official_run_sha256:hash(files.run),producer_script_sha256:run.script_sha256,producer_parameter_request_sha256:run.request_sha256,reception_artifact:{id:15693094964,bytes:588022,sha256:"eefdf31905677c55317c6e010ca950f2d0c0bd939f6c639882eb363b7b12850c"},new_equilibrium_solves:0,new_integrations:0,cases,scope:"The original ZIP/NPZ/member/parent checks were executed by the signed CI reader. This receipt reads only the signed small summaries. Native 64x128 material-ring fields differ from the source-equilibrium 48x128 control, and sampled rises are not accepted activation barriers."};
}

const base=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const dir=join(base,'results/runs/47054153314/extension-1-H150-K25-h010-h060-first-reception');
const read=p=>readFileSync(p,'utf8');
const files={run:read(join(dir,'run.json')),status:read(join(dir,'output/K25_first_reception_status_4f20805d.json'))};
for(const h of ['010','060']) for(const k of ['summary','archive_audit'])
  files[h+'_'+k]=read(join(dir,'output/results/free_shell_H150_h'+h+'_K25_'+k+'_4f20805d.json'));
const sha=raw=>createHash('sha256').update(raw).digest('hex');
const output=process.argv[2]??join(base,'results/free_shell_H150_K25_two_cases_received_4f20805d.json');
writeFileSync(output,JSON.stringify(receiveK25(files,sha),null,2)+'\n');
