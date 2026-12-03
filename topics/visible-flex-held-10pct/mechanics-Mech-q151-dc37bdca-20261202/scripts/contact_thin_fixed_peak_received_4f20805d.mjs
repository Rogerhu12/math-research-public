import fs from 'node:fs';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';

const H=text=>createHash('sha256').update(text,'utf8').digest('hex');

export function receive(runText,headText,planText,artifact,registration){
 const r=JSON.parse(runText),v=JSON.parse(headText),p=JSON.parse(planText);
 const must=(c,s)=>{if(!c)throw Error(s);}, eq=(a,b,s)=>must(a===b,s);
 const near=(a,b,tol=1.e-13)=>Number.isFinite(a)&&Number.isFinite(b)&&Math.abs(a-b)<=tol*Math.max(1,Math.abs(a),Math.abs(b));
 const facts=r.outputs;
 eq(r.run_id,String(registration.run),'wrong run');eq(r.case,registration.case,'wrong case');eq(r.source_sha,registration.source,'wrong head');
 eq(artifact.workflow_run.id,Number(r.run_id),'wrong archive run');eq(artifact.workflow_run.head_sha,r.source_sha,'wrong archive head');
 eq(r.script_sha256,registration.worker_sha256,'wrong implementation');eq(v.producer_sha256,r.script_sha256,'different producer');
 eq(r.solver_step,'success','primary solve failed');eq(v.stage,'complete','incomplete primary');eq(v.schema,'q151-signed-thin-fixed-force-surface-peak-source-v1','wrong calculation');
 eq(v.plan_sha256,H(planText),'wrong plan');eq(r.job.args[r.job.args.indexOf('--plan-sha256')+1],H(planText),'different argv');
 eq(facts['thin_fixed_peak_summary.json'].sha256,H(headText),'wrong compact result');eq(facts['thin_fixed_peak_result.json'].sha256,v.detailed_sha256,'wrong full result');
 eq(facts['thin_fixed_peak_spectrum.json'].sha256,v.spectrum_sha256,'wrong loaded spectrum');
 const tr=v.terminal,j=facts[tr.file];eq(j.sha256,tr.state_sha256,'wrong signed endpoint');
 eq(j.npy_raw_payload_sha256['x.npy'],v.final.x_sha256,'different endpoint coefficients');eq(j.npy_raw_payload_sha256['d.npy'],v.final.d_sha256,'different actual two finger travels');
 eq(v.frame.shell_allowed,621,'wrong shell dimension');eq(v.frame.independent_finger_coordinates,0,'fixed pad has no independent coordinates');eq(v.frame.complete_allowed,621,'wrong loaded chart');
 eq(v.spectrum_head.dimension,621,'incomplete loaded spectrum');must(near(v.spectrum_head.projected_inf,v.final.projected_inf,1e-9),'wrong field at spectrum');
 const frameRefs=v.reference_arrays;
 for(const n of ['A','W','H0']){const z=frameRefs[n];eq(z.raw_sha256,v.frame[n+'_sha256'],'wrong native frame');eq(facts[z.path].sha256,z.npz_sha256,'wrong frame member');}
 const term=v.terminal_arrays;
 eq(term.x_sha256,v.final.x_sha256,'different terminal derivative');eq(term.d_sha256,v.final.d_sha256,'different terminal finger coordinates');
 for(const [name,dim] of Object.entries({shell_gradient:627,contact_gradient:627,contact_travel_gradient:2,fixed_gap_travel:2,projected_total:621})){
   const f=term.files[name];eq(f.shape.length,1,'derivative shape');eq(f.shape[0],dim,'wrong '+name);eq(facts[f.path].sha256,f.npz_sha256,'unsigned derivative');}
 const sourceOrigin={};let C0=null;
 for(const [k,q] of Object.entries(p.states)){
   const n=v.states[k].native,s=v.states[k].same_field_G5;eq(n.x_sha256,q.x_sha256,'different original field');eq(s.x_sha256,n.x_sha256,'different material field on G5');
   must(n.finger_travel_mm.length===2&&n.finger_travel_mm.every(d=>d===0)&&s.finger_travel_mm.every(d=>d===0),'different fixed pad displacement');
   eq(n.total_potential_J===q.total_potential_J||near(n.total_potential_J,q.total_potential_J,2.e-9),true,'original potential');
   must(near(n.amplitude_ratio,q.amplitude_ratio,2.e-8),'original two-component amplitude');
   const normal=n.projected_C_mm/n.C_over_C0;
   if(C0===null)C0=normal;else must(near(C0,normal),'different natural lobe amplitude');
   must(near(n.amplitude_ratio,Math.hypot(n.projected_C_mm,n.projected_S_mm)/Math.abs(C0)),'wrong original amplitude field');
   must(near(s.amplitude_ratio,Math.hypot(s.projected_C_mm,s.projected_S_mm)/Math.abs(C0)),'wrong source amplitude sensor');
   const derivatives=v.states[k].source_fields;
   for(const [j,dim] of Object.entries({x:627,d:2,shell_gradient:627})){
     const ref=derivatives.arrays[j],key=derivatives.directory+'/'+ref.path;
     eq(facts[key].sha256,ref.npz_sha256,'unknown historical source derivative');
     eq(facts[key].npy_raw_payload_sha256['values.npy'],ref.raw_sha256,'different historical derivative raw data');
     eq(ref.shape[0],dim,'historical source field dimension'); }
   eq(derivatives.arrays.x.raw_sha256,n.x_sha256,'source coefficients differ');eq(derivatives.arrays.d.raw_sha256,n.d_sha256,'source pad displacement differs');
   must(near(s.finger_J,0)&&near(n.drive_torque_Nm,q.control_torque_Nm,2e-7)&&near(n.finger_N[0],q.plus_force_N,2e-7)&&near(n.finger_N[1],q.minus_force_N,2e-7),'native potential or reaction replay');
   sourceOrigin[k]={index:q.index,theta_deg:q.theta_deg,direction:q.direction,raw_x:n.x_sha256,raw_d:n.d_sha256,
       registered_native:q,raw_field_native:n,original_native_gradient_inf:v.states[k].original_native_gradient_inf,
       same_original_field_on_source:s,shell_projected_inf:v.states[k].complete_shell_gradient_inf,
       source_stationary:v.states[k].same_field_source_stationary,signed_shell_derivative:derivatives};}
 const final=v.final,F=final.finger_N,d=final.finger_travel_mm;
 must(near(final.amplitude_ratio,Math.hypot(final.projected_C_mm,final.projected_S_mm)/Math.abs(C0)),'wrong final amplitude');
 must(d.length===2&&d.every(v=>v===0)&&final.finger_J===0,'wrong imposed displacement or spring potential');
 must(near(final.total_potential_J,final.membrane_J+final.bending_J+final.contact_J+final.finger_J),'wrong units or incomplete potential');
 const stationary=final.projected_inf<=2.e-5&&final.proper_pose&&final.constraint_residual<1.e-7;
 let classification=v.spectrum_head.classification;
 const ref=v.spectrum_switch_refinement;
 if(ref){
   eq(ref.original_full_dimension,621,'different refinement dimension');eq(ref.original_classification,classification,'different refined spectrum');
   eq(ref.original_complete_matrix_lambda,v.spectrum_head.active_side_lowest,'different base eigenvalue');eq(ref.original_tolerance,v.spectrum_head.tolerance,'different spectral threshold');
   if(['resolved_positive_by_same_field_common_lower_bound','resolved_positive_at_refined_same_field_probes'].includes(ref.final_classification)){
     must(ref.lower_bound>v.spectrum_head.tolerance,'unresolved discrete lower bound');classification=ref.final_classification;}}
 const positive=(classification==='resolved_positive'&&v.spectrum_head.active_side_lowest>v.spectrum_head.tolerance)||classification.startsWith('resolved_positive_');
 const fields=['membrane_J','bending_J','shell_J','middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain'];
 const sourcePhysical=[...fields,'drive_torque_Nm','finger_N_0','finger_N_1','C_over_C0','amplitude_ratio','total_potential_J'];
 function adjacent(table,keys){
   let values={},fail=[],zero=[];
   for(const k of keys){const o=table[k];must(o&&Number.isFinite(o.coarse)&&Number.isFinite(o.fine),'missing '+k);
        let delta=Math.abs(o.coarse-o.fine),rel=o.fine===0?null:delta/Math.abs(o.fine);
        must(rel===null?o.relative_to_fine===null:near(rel,o.relative_to_fine),'different fine denominator '+k);
        if(rel===null)zero.push(k);else if(rel>.02)fail.push(k);
        values[k]={coarse:o.coarse,fine:o.fine,absolute_difference:delta,relative_to_fine:rel};}
   return {quantities:values,failed:fail,undefined_fine:zero,pass:!fail.length&&!zero.length};}
 const source={},peaks={};
 for(const k of ['g3t512','g5t256']){const v0=v.independent_source[k];source[k]={projected_inf:v0.projected_inf,stationary:v0.stationary,...adjacent(v0.physics,sourcePhysical)};}
 for(const k of ['radial','angular'])peaks[k]=adjacent(v.fine_peak_axes[k].items,fields);
 return {schema:'q151-thin-fixed-source-actual-force-and-face-peak-reception-v1',source:{...registration,formal_sha256:H(runText),
    summary_sha256:H(headText),detailed_sha256:v.detailed_sha256,parent_plan_sha256:H(planText),artifact_id:artifact.id,
    zip_bytes:artifact.size_in_bytes,zip_sha256:artifact.digest.slice(7),spectrum_sha256:v.spectrum_sha256},original:p.original,
    states:sourceOrigin,solver:v.correction_steps,endpoint:{file:tr.file,state_sha256:tr.state_sha256,x:final.x_sha256,d:final.d_sha256},
    final,body_frame:v.frame,fixed_finger_reactions_N:F,lobe_reference_mm:C0,
    full_allowed_source_stationary:stationary,full_current_spectrum:v.spectrum_head,same_field_switch_refinement:ref,effective_classification:classification,positive_current_discrete_minimum:positive,
    separate_source_axes:source,same_field_peak_axes:peaks,corrected_48x512_face_peaks:v.fine_peaks,
    indentation_and_shape:v.indentation_and_shape,
    scope:'One measured fixed-finger source equilibrium at the material state selected from the original whole-cycle force and surface extrema. The full cycle, neighboring displacement space and the locations of true source-equilibrium extrema remain separate questions. Other signed states have same-field G5 gradients only.'};}

if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href){
  const paths=process.argv.slice(2);
  if(paths.length!==6) throw Error('Expected run.json, summary.json, plan.json, artifact-metadata.json, registration.json, output.json');
  const text=path=>fs.readFileSync(path,'utf8');
  const result=receive(text(paths[0]),text(paths[1]),text(paths[2]),JSON.parse(text(paths[3])),JSON.parse(text(paths[4])));
  fs.writeFileSync(paths[5],JSON.stringify(result,null,2)+'\n');
}
