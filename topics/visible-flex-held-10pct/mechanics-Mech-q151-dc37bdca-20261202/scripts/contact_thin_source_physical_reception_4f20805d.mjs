import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const H=s=>createHash('sha256').update(s).digest('hex');
function consistent(a,b,m='different signed evidence'){const canon=v=>JSON.stringify(v,(k,z)=>z&&typeof z==='object'&&!Array.isArray(z)?Object.fromEntries(Object.entries(z).sort(([a],[b])=>a.localeCompare(b))):z);if(canon(a)!==canon(b))throw Error(m)}
function requireEvidence(q,m){if(!q)throw Error(m)}
const numberKeys=['membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J','drive_torque_Nm','C_over_C0','amplitude_ratio','projected_inf','constraint_residual'];
function scalars(obj){
 const out={};for(const key of numberKeys)if(key in obj)out[key]=obj[key];
 for(const k of ['source_rule','x_sha256','d_sha256','finger_N','finger_travel_mm','finger_area_mm2','projected_C_mm','projected_S_mm','proper_pose','quadrature_strain_extrema'])if(k in obj)out[k]=obj[k];
 return out;
}
function ratios(table,keys){const out={};
 for(const n of keys){let r=table[n];requireEvidence(r&&Number.isFinite(r.coarse)&&Number.isFinite(r.fine),'missing adjacent field '+n);
  let abs=Math.abs(r.coarse-r.fine),v=r.fine===0?null:abs/Math.abs(r.fine);
  requireEvidence((v===null&&r.relative_to_fine===null)||(v!==null&&Math.abs(r.relative_to_fine-v)<=1e-12*Math.max(1,v)),n+' denominator');
  out[n]={coarse:r.coarse,fine:r.fine,absolute:abs,relative_to_fine:v,within_two_percent:v!==null&&v<=.02};}
 return {items:out,failed:Object.keys(out).filter(k=>!out[k].within_two_percent),all_within_two_percent:Object.values(out).every(v=>v.within_two_percent)};
}
function common(input,H){
 const {runText,planText,headText,artifact,registration}=input,r=JSON.parse(runText),s=JSON.parse(headText),p=JSON.parse(planText);
 consistent([r.run_id,r.case,r.source_sha,r.script_sha256],[String(registration.run),registration.case,registration.source,registration.worker_sha256]);
 consistent(artifact.workflow_run.id,+r.run_id);consistent(artifact.workflow_run.head_sha,r.source_sha);
 consistent(H(planText),s.plan_sha256);consistent(r.job.args[r.job.args.indexOf('--plan-sha256')+1],H(planText));consistent(s.producer_sha256,r.script_sha256);
 consistent(H(headText),r.outputs[input.mode==='fixed-k16'?'ritz_summary.json':'soft_history_summary.json'].sha256);
 return {r,s,p,source:{job:registration.job,run:r.run_id,case:r.case,producer:r.source_sha,worker_sha256:r.script_sha256,solver_step:r.solver_step,
   official_receipt_sha256:H(runText),primary_small_summary_sha256:H(headText),producer_plan_sha256:H(planText),
   artifact:artifact.id,archive_bytes:artifact.size_in_bytes,archive_sha256:artifact.digest.slice(7)}};
}
function signedArrays(r,fs,layout,prefix=''){
 for(const [k,shape] of Object.entries(layout)){const a=fs[k],member=prefix+a.path;consistent(a.shape,shape,k+' shape');
 consistent([r.outputs[member].sha256,r.outputs[member].npy_raw_payload_sha256['values.npy']],[a.npz_sha256,a.raw_sha256],k+' original derivative bytes');}
}
const faces=['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain'];
const mainvals=['drive_torque_Nm','finger_N_0','finger_N_1','membrane_J','bending_J','shell_J','total_potential_J','C_over_C0','amplitude_ratio'];
function collectSource(axes,keys){return Object.fromEntries(['g3t512','g5t256'].map(k=>[k,{projected_inf:axes[k].projected_inf,stationary:axes[k].stationary,
     measured:ratios(axes[k].physics,keys)}]));}
function collectFaces(ax){return Object.fromEntries(['radial','angular'].map(k=>[k,ratios(ax[k].items,['membrane_J','bending_J','shell_J',...faces])]));}
function receiveSoft(inp,H){
 const {r,s,p,source}=common(inp,H);consistent(s.original,p.original);const result={schema:'q151-thin-compliant-history-source-physical-reception-v1',source,
     thickness_mm:p.thickness_mm,original:s.original,run_stage:s.stage,registered_chart:s.frame,histories:{},terminal_branches:{},geometry_sharing:s.geometry_sharing};
 consistent([s.frame.shell_allowed,s.frame.free_fingers,s.frame.complete_allowed],[621,2,623]);signedArrays(r,s.reference_arrays,{A:[6,627],W:[627,621],H0:[627,627]});
 for(const [name,h] of Object.entries(s.histories)){
   const o=p.states[name];consistent(h.origin,o);consistent(h.native.x_sha256,o.x_sha256);consistent(h.native.finger_travel_mm,o.finger_travel_mm);
   const d=h.signed_source_fields; signedArrays(r,d.files,{x:[627],d:[2],shell_gradient:[627]},d.directory+'/');
   consistent(d.files.x.raw_sha256,o.x_sha256);consistent(d.files.d.raw_sha256,h.native.d_sha256);
   result.histories[name]={index:o.index,theta_deg:o.theta_deg,direction:o.direction,origin:o,
       native:scalars(h.native),same_x_on_G5:scalars(h.same_original_field_on_G5),native_gradient_inf:h.original_native_gradient_inf,
       source_stationary:h.source_stationary,shell_part_inf:h.complete_shell_inf,finger_force_balance_N:h.net_spring_residual_N};
 }
 for(const [name,text] of Object.entries(inp.branchTexts)){
   const b=JSON.parse(text),br=s.branches[name],prefix='branches/'+name+'/';
   consistent(H(text),br.summary_sha256);consistent(H(text),r.outputs[prefix+'branch_summary.json'].sha256);
   consistent(b.detailed_sha256,br.detailed_sha256);consistent(b.detailed_sha256,r.outputs[prefix+'branch_details.json'].sha256);consistent(b.stage,br.stage);
   consistent(b.name,name);consistent(b.origin,p.states[name]);consistent(b.producer_sha256,r.script_sha256);
   const rec={stage:b.stage,origin:b.origin,registered_summary_sha256:H(text),detailed_sha256:b.detailed_sha256};
   if(b.stage!=='complete'){result.terminal_branches[name]={...rec,last_field:b.last_field??null};continue;}
   const f=b.final,t=b.terminal_arrays,h=b.spectrum_head,ptr=prefix+b.last_field.file,ar=r.outputs[ptr];
   consistent([ar.sha256,ar.npy_raw_payload_sha256['x.npy'],ar.npy_raw_payload_sha256['d.npy']],[b.last_field.state_sha256,f.x_sha256,f.d_sha256]);
   consistent([t.x_sha256,t.d_sha256,t.files.spring_gradient.raw_sha256],[f.x_sha256,f.d_sha256,f.d_sha256]);
   consistent([h.dimension,h.projected_inf<=2e-5,f.proper_pose,f.constraint_residual<1e-7],[623,true,true,true]);
   consistent(b.spectrum_sha256,r.outputs[prefix+'spectrum.json'].sha256);
   const specText=inp.spectrumTexts[name],spectrum=JSON.parse(specText);consistent(H(specText),b.spectrum_sha256);
   for(const [key,val] of Object.entries(h))consistent(spectrum.spectrum[key],val);
   const eigen=spectrum.spectrum.sorted_eigenvalues;consistent(eigen.length,623);consistent(eigen[0],h.active_side_lowest);
   requireEvidence(eigen.every((val,i)=>Number.isFinite(val)&&(!i||val>=eigen[i-1])),'physical spectrum ordering');
   consistent([spectrum.owner.x_sha256,spectrum.owner.d_sha256,spectrum.owner.contract_id,spectrum.owner.operator,spectrum.owner.rule],
              [f.x_sha256,f.d_sha256,b.contract_id,f.operator_identity,'g5t512']);
   signedArrays(r,t.files,{shell_gradient:[627],contact_gradient:[627],contact_travel_gradient:[2],spring_gradient:[2],projected_total:[623]},prefix);
   requireEvidence(Math.abs(f.finger_J-.0005*f.finger_travel_mm.reduce((a,d)=>a+d*d,0))<2e-12,'actual spring energy');
   requireEvidence(Math.abs(f.total_potential_J-f.finger_J-f.contact_J-f.membrane_J-f.bending_J)<2e-12,'physical energy components');
   const keys=[...mainvals,'finger_J','finger_travel_mm_0','finger_travel_mm_1',...faces];
   result.terminal_branches[name]={...rec,endpoint:ptr,endpoint_sha256:ar.sha256,physical:scalars(f),stationary_on_G5:f.projected_inf<=2e-5,
      spring_outward_force_minus_kd_N:f.finger_N.map((v,i)=>v-f.finger_travel_mm[i]),independent_source:collectSource(b.independent_source,keys),
      fine_physical_peaks:b.surface,physical_face_readbacks:collectFaces(b.face_sampling),measured_native_to_source:ratios(b.native_to_corrected,keys),
      terminal_spectrum:h,verified_eigenvalue_count:eigen.length,maximum_eigenvalue:eigen[eigen.length-1],spectrum_sha256:b.spectrum_sha256,same_field_switch:b.same_field_switch_refinement,
      measured_fingers:b.hand.fingers,phase_fit:b.hand.fit,corrector:b.correction_steps};
 }
 if(s.same_control_corrected_pair){const pair=s.same_control_corrected_pair;consistent([pair.theta_deg,pair.out_index,pair.return_index],[295,59,85]);
   let a=result.terminal_branches.out295,b=result.terminal_branches.return295;consistent(pair.exact_same_x,a.physical.x_sha256===b.physical.x_sha256);
   consistent(pair.exact_same_travel,a.physical.d_sha256===b.physical.d_sha256);result.actual_same_control_pair=pair;}
 return result;
}
function receiveFixed(inp,H){
 const {r,s,p,source}=common(inp,H);consistent(s.parent,p.anchor);consistent([s.old_K,s.target_K,s.fixed_M,s.old_full_allowed,s.fine_full_allowed],[12,16,8,621,825]);
 const out={schema:'q151-thin-fixed-radial-neighbor-reception-v1',source,run_stage:s.stage,parent:p.anchor,timing_seconds:s.timing_s};
 if(s.stage!=='complete')return {...out,last_field:s.last_field??null,initial:s.initial??null};
 const t=s.terminal_arrays,f=s.final,ar=r.outputs[s.endpoint],sp=s.spectrum_head;
 consistent([ar.npy_raw_payload_sha256['x.npy'],ar.npy_raw_payload_sha256['d.npy']],[f.x_sha256,f.d_sha256]);consistent([t.x_sha256,t.d_sha256],[f.x_sha256,f.d_sha256]);
 consistent([s.inclusion.old_allowed,s.inclusion.fine_allowed,s.inclusion.added,s.inclusion.old_columns_retained_exact],[621,825,204,true]);
 consistent([sp.dimension,f.proper_pose,f.constraint_residual<1e-7],[825,true,true]);consistent(f.finger_travel_mm,[0,0]);
 consistent(s.detailed_sha256,r.outputs['ritz_result.json'].sha256);consistent(s.spectrum_sha256,r.outputs['current_fixed_spectrum.json'].sha256);
 signedArrays(r,t.files,{A:[6,831],shell_gradient:[831],contact_gradient:[831],projected_total:[825]});
 const specText=inp.spectrumTexts.fixed,spec=JSON.parse(specText).spectrum;consistent(H(specText),s.spectrum_sha256);
 for(const [k,val] of Object.entries(sp))consistent(spec[k],val);
 const eigen=spec.sorted_eigenvalues;consistent(eigen.length,825);consistent(eigen[0],sp.active_side_lowest);
 requireEvidence(eigen.every((value,i)=>Number.isFinite(value)&&(!i||value>=eigen[i-1])),'all 825 current modes');
 const axes=collectSource(s.source_axes,[...mainvals,...faces]),surface=collectFaces(s.face_sampling);
 let m=inp.groupText?JSON.parse(inp.groupText):null;
 if(s.grouped_material_tangent_sha256){consistent(H(inp.groupText),s.grouped_material_tangent_sha256);consistent(H(inp.groupText),r.outputs['grouped_material_tangent_actual.json'].sha256);consistent([m.x_sha256,m.W_sha256,m.source_rule],[f.x_sha256,s.target_frame_identity.W_sha256,'g5t512']);}
 return {...out,endpoint:s.endpoint,endpoint_sha256:ar.sha256,initial:s.initial,old_spectrum:s.old_spectrum,nesting:s.inclusion,
  final:scalars(f),required_shell_hand:ratios(s.quantities_adjacent,mainvals),required_surface:ratios(s.face_adjacent,faces),source_axes:axes,
  physical_face_readbacks:surface,spectrum:sp,verified_eigenvalue_count:eigen.length,maximum_eigenvalue:eigen[eigen.length-1],spectrum_sha256:s.spectrum_sha256,refinement:s.spectrum_refinement??s.spectrum_switch_refinement??null,
  independent_peak_grid:s.face_comparison_grid??s.face_comparison_sampling??null,actual_hand:s.current_hand,registered_detailed_sha256:s.detailed_sha256,
  grouped_material_tangent:m};
}

// Descriptor contains mode, run, plan, head, artifact and registration, plus branch and spectrum file mappings and optional group event file.
const [descriptor,out]=process.argv.slice(2);const d=JSON.parse(readFileSync(descriptor,'utf8'));const txt=(p)=>readFileSync(p,'utf8');
const mapped=o=>Object.fromEntries(Object.entries(o??{}).map(([k,f])=>[k,txt(f)]));
const inp={mode:d.mode,runText:txt(d.run),planText:txt(d.plan),headText:txt(d.head),artifact:JSON.parse(txt(d.artifact)),registration:d.registration,branchTexts:mapped(d.branches),spectrumTexts:mapped(d.spectra),groupText:d.group?txt(d.group):null};
if(!['fixed-k16','soft-source'].includes(inp.mode))throw Error('Unknown registered result form');
const result=inp.mode==='fixed-k16'?receiveFixed(inp,H):receiveSoft(inp,H);writeFileSync(out,JSON.stringify(result,null,2)+'\n');
