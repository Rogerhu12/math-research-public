import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';

function receive(runText,summaryText,artifact,hash){
  const run=JSON.parse(runText),s=JSON.parse(summaryText);
  assert.equal(run.solver_step,'success');assert.equal(s.stage,'complete');
  assert.equal(artifact.name,'q151-extension-'+run.run_id+'-'+run.attempt+'-'+run.case);
  const small=run.outputs['peak_source_summary.json'],file=run.outputs[s.endpoint];
  assert.equal(hash(summaryText),small.sha256);
  assert.equal(s.detailed_sha256,run.outputs['peak_source_result.json'].sha256);
  assert.equal(s.input_x_sha256,s.source_read.source_fields[s.selected].x_sha256);
  assert.equal(s.final.x_sha256,file.npy_raw_payload_sha256['x.npy']);
  assert.equal(s.initial.x_sha256,s.input_x_sha256);
  assert.ok(s.final.proper_pose && s.final.projected_inf<=2e-5);
  const source={};
  const globalKeys=['membrane_J','bending_J','shell_J','middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain',
    'surface_most_compressive_strain','surface_most_tensile_strain'];
  for(const [rule,r] of Object.entries(s.independent_source)){
    source[rule]={projected_inf:r.projected_inf,projected_l2:r.projected_l2??null,stationary:r.stationary,
      relative_to_fine:Object.fromEntries(globalKeys.map(k=>[k,r.versus_G5t512[k].relative_to_fine]))};
  }
  const sampling={};
  for(const [name,r] of Object.entries(s.read_envelopes)){
    if(name==='fine')continue;
    const p=Object.fromEntries(globalKeys.map(k=>[k,r.items[k].relative_to_fine]));
    const vm=Object.fromEntries(Object.entries(r.items).filter(([k])=>k.includes('von_mises')).map(([k,v])=>[k,v.relative_to_fine]));
    const passed=v=>Object.values(v).every(x=>x!==null&&x<=.02);
    sampling[name]={primary_relative_to_fine:p,primary_pass:passed(p),additional_von_mises_relative_to_fine:vm,additional_von_mises_pass:passed(vm)};
  }
  const changed=s.native_to_relaxed,physical_change={};
  for(const k of ['membrane_J','bending_J','shell_J','contact_J','total_potential_J','drive_torque_Nm','finger_N_0','finger_N_1',
                  'C_over_C0','amplitude_ratio','middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain',
                  'surface_most_compressive_strain','surface_most_tensile_strain'])physical_change[k]=changed[k];
  return {schema:'q151-actual-held-physical-peak-source-corrected-v1',source:{run:run.run_id,case:run.case,commit:run.source_sha,
    job:artifact.job_id,artifact_id:artifact.id,zip_sha256:artifact.digest.slice(7),zip_bytes:artifact.size_in_bytes,
    official_sha256:hash(runText),summary_sha256:small.sha256,detailed_sha256:s.detailed_sha256,driver_sha256:run.script_sha256},
    selected:s.selected,original_field_x:s.input_x_sha256,terminal_x:s.final.x_sha256,endpoint:s.endpoint,endpoint_npz_sha256:file.sha256,
    physical_equilibria:s.new_equilibria,fixed_field_initial_source_residual:s.initial.projected_inf,
    physical:s.final,source_relaxation_at_same_rule:physical_change,source_axes:source,search_axes:sampling,
    searched_fine:s.read_envelopes.fine,full_spectrum:s.spectrum_head,
    primary_stationarity_bound:s.primary_stationarity_bound??null,
    primary_energy_strain_sampling_pass:Object.values(sampling).every(x=>x.primary_pass),
    additional_VM_sampling_pass:Object.values(sampling).every(x=>x.additional_von_mises_pass),
    archived_terminal_gradients:s.terminal_gradient_arrays??null,
    scope:'This physical control, branch and sampled load angle on the K12/M8/F15 space. The equilibrium rule uses 855 source spans, fifth-order quadrature and 512 material angles. Displacement-space, contact-rule, penalty, continuous angular extrema and whole-cycle branch selection are separate comparisons.'};
}

const [dir,meta,out]=process.argv.slice(2);
if(!out)throw Error('Supply the signed producer directory, artifact metadata JSON, and output JSON.');
const read=f=>fs.readFileSync(f,'utf8'),hash=s=>createHash('sha256').update(s).digest('hex');
const a=receive(read(path.join(dir,'run.json')),read(path.join(dir,'output/peak_source_summary.json')),JSON.parse(read(meta)),hash);
fs.writeFileSync(out,JSON.stringify(a,null,2)+'\n');
