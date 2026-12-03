import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const sha=raw=>crypto.createHash('sha256').update(raw).digest('hex');
const buildReceipt=function(p,planSHA,read){
 const source=read("source.json",p.completed_source.source_json_sha256);
 const summary=read("summary.json",p.completed_source.summary_json_sha256);
 if(source.value.contract!==p.physical_source_contract||summary.value.contract!==p.physical_source_contract)throw Error("Different physical contract");
 const completed=[], failures=[], documents=[
  {path:"source.json",sha256:source.sha256,bytes:source.bytes},
  {path:"summary.json",sha256:summary.sha256,bytes:summary.bytes}
 ];
 for(const spec of p.sections){
  const prefix="tangents/"+spec.case+"/"+spec.rule+"/";
  for(const [name,hash] of Object.entries(spec.signed_documents)){
   const v=read(prefix+name,hash);documents.push({path:prefix+name,sha256:v.sha256,bytes:v.bytes});
   if(name==="complete_spectrum.json"&&JSON.stringify(v.value.binding)!==JSON.stringify(spec.binding))throw Error("Different spectrum binding");
  }
  if(spec.accepted_tangent_sha256){
   const f=read(prefix+"tangent.json",spec.accepted_tangent_sha256), t=f.value;
   documents.push({path:prefix+"tangent.json",sha256:f.sha256,bytes:f.bytes});
   if(!t.complete||t.identity!==spec.binding.identity||t.x_sha256!==spec.binding.x_sha256||!t.generalized.all_modes_assembled)throw Error("Incomplete accepted section");
   completed.push({
    case:spec.case,rule:spec.rule,source_record:prefix+"tangent.json",source_record_sha256:f.sha256,
    x_sha256:t.x_sha256,control:t.control,C_mm:t.C_mm,S_mm:t.S_mm,
    physical_coordinates:t.physical_coordinates,all_feasible_coordinates:t.all_feasible_coordinates,
    assembly:t.assembly,source_stationarity:t.source_stationarity,
    generalized:t.generalized,classification:t.classification,
    lowest_specific_test:t.lowest_specific_test,source_phase_times:t.source_phase_times,
    source_energy_replay_difference_J:t.source_energy_replay_difference_J,
    natural_section_positive_lower_bound:t.natural_section_positive_lower_bound,
    completed_spectral_cache:t.completed_spectral_cache,coordinate_recovery:t.coordinate_recovery,
    zero_harmonics:t.zero_harmonics,amplitude_release:t.amplitude_release
   });
  }else{
   const f=read(prefix+"failure.json",spec.signed_documents["failure.json"]);
   const c=read(prefix+"physical_coordinate_recovery.json",spec.signed_documents["physical_coordinate_recovery.json"]);
   failures.push({case:spec.case,rule:spec.rule,x_sha256:spec.binding.x_sha256,dimension:spec.binding.dimension,
    failure:f.value,physical_coordinate_recovery:c.value,stability_classification_accepted:false,
    planned_action:"Restore the signed complete matrix, spectrum and scalar validations; normalize NumPy scalar types only for JSON output."});
  }
 }
 return {
  schema:"q151-four-complete-M7-sections-and-two-JSON-failures-received-v1",
  session:"Mech-q151-4f20805d-20261202",
  recovery_plan:{path:"parameters/amplitude_M7_finish_saved_spectra_JSON_scalars_4f20805d.json",sha256:planSHA},
  actual_producer:p.completed_source,physical_source_contract:p.physical_source_contract,
  complete_sections:completed,failed_output_sections:failures,source_documents:documents,
  interpretation:{
   four_accepted_records_preserved_without_recomputation:true,
   complete_section_does_not_imply_all_control_directions_stationary:true,
   fixed_C_positive_spectrum_does_not_imply_phase_only_minimum:true,
   zero_amplitude_is_not_B_or_fully_released_equilibrium:true,
   zero45_first_order_sign_remains_unresolved:true,
   current_M7_and_128_source_angular_only:true,
   independent_128_to256_source_angular_check_pending:true,
   finite_precision_not_continuum_proof:true,
   added_adjacent_eigenvalue_2pct_gate:false
  }
 };
};
const [base,planPath,expectedPlanSHA,out]=process.argv.slice(2);
if(!out)throw Error('Usage: node amplitude_M7_completed_recovery_receipt_4f20805d.mjs BASE PLAN PLAN_SHA OUT');
const raw=fs.readFileSync(planPath),plan=JSON.parse(raw);
if(sha(raw)!==expectedPlanSHA)throw Error('Different signed recovery plan');
const [run,attempt,caseName]=plan.completed_source.producer.split('/');
const root=path.join(base,'results','runs',run,'extension-'+attempt+'-'+caseName,'output');
const read=(name,expected)=>{const raw=fs.readFileSync(path.join(root,name));const actual=sha(raw);if(actual!==expected)throw Error('Different original small source '+name);return {value:JSON.parse(raw),sha256:actual,bytes:raw.length};};
const result=buildReceipt(plan,expectedPlanSHA,read);
const text=JSON.stringify(result,null,2)+'\n';
fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,text);console.log(JSON.stringify({file:out,bytes:Buffer.byteLength(text),sha256:sha(text),accepted:result.complete_sections.length,failed_output:result.failed_output_sections.length}));
