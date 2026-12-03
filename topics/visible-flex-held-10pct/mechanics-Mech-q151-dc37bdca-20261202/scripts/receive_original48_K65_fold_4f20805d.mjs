import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {resolve,join} from 'node:path';
import {pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';
export function receive(p,read,hash){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 const source=s=>{
   const text=read(s.path+'/run.json');ok(hash(text)===s.manifest_sha256,'Changed official manifest');
   const mf=JSON.parse(text);ok(mf.case===s.case&&String(mf.run_id)===s.run&&mf.solver_step==='success','Different run or solver');
   const get=n=>{const v=mf.outputs[n];ok(v.bytes<100000,'Not a small report');const t=read(s.path+'/output/'+n);
     ok(hash(t)===v.sha256,'Changed reported member '+n);return JSON.parse(t)};
   const field=f=>{const v=mf.outputs[f.member];ok(v.sha256===f.npz_sha256&&v.npy_raw_payload_sha256['x.npy']===f.x_sha256,'Different signed coefficients')};
   ok(mf.outputs[s.report].sha256===s.report_sha256,'Changed summary');
   return {mf,get,field,sm:get(s.report),source:{...s,producer:mf.source_sha,script_sha256:mf.script_sha256}};
 };
 const fold=source(p.source),pair=fold.sm,ff={};
 for(const [name,rec] of Object.entries(pair.centers)){
   const o=rec.observation;
   fold.field({member:rec.checkpoint_file,npz_sha256:rec.checkpoint_sha256,x_sha256:rec.x_sha256});
   ok(rec.status==='solved'&&o.all_fixed_coefficients===2152&&o.fixed_section_minimum_resolved&&o.negative===0&&o.near_zero===0&&
     Math.abs(o.force_N)<1e-7&&Math.abs(o.k_N_per_mm)<3e-6&&o.projected_inf<=1e-8&&o.directional_condition.fold_rank_resolved,
     'Incomplete original-ring K65 fold');
   ff[name]={field:rec.checkpoint_file,npz_sha256:rec.checkpoint_sha256,x_sha256:rec.x_sha256,progress_sha256:rec.progress_sha256,
     h_mm:rec.h_mm,C_mm:rec.C_mm,section: Object.fromEntries(['energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs',
     'projected_inf','force_N','relaxed_radial_force_N','k_N_per_mm','direct_schur_N_per_mm','fixed_section_lambda_min','fixed_section_lambda_max',
     'all_fixed_coefficients','physical_coefficients','negative','near_zero','directional_condition'].map(k=>[k,o[k]]))};
 }
 const fd=pair.same_ring_K49_K65.h_mm;
 ok(pair.angle_deg===p.degree&&pair.original_control_grid.join(',')==='48,128,21,5'&&Math.abs(fd.relative_to_abs_fine-Math.abs(fd.coarse-fd.fine)/Math.abs(fd.fine))<1e-14&&fd.passes_2pct===(fd.relative_to_abs_fine<=.02)&&pair.source_center_h_adjacent_2pct,'Wrong meridian or source comparison');
 const central={source:fold.source,angle_deg:p.degree,original_native_ring:[48,128],M:5,target_K:65,states:ff,
     old_and_fine_h_mm:fd,source_rule:pair.G3_G5,other_observables_at_changing_critical_h:pair.same_ring_K49_K65,
     complete_fixed_amplitude_sections:true,critical_h_meridian_2pct:fd.passes_2pct,source_side_brackets_verified:false,
     M_or_source_angular_axis_closed:false,reopened_binary_arrays:false};
 return JSON.stringify(central,null,2)+'\n';
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
 const [parameter,base,out]=process.argv.slice(2);
 const p=JSON.parse(readFileSync(parameter,'utf8'));
 const result=receive(p,n=>readFileSync(join(base,n),'utf8'),s=>createHash('sha256').update(s).digest('hex'));
 mkdirSync(out,{recursive:true});writeFileSync(join(out,p.output_name),result);
}
