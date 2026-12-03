import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
import {receive} from './receive_actual_source_wall_points_4f20805d.mjs';

const [spec,base,out]=process.argv.slice(2);
const sha=s=>createHash('sha256').update(s).digest('hex');
const read=n=>readFileSync(join(base,n),'utf8');
const need=(ok,msg)=>{if(!ok)throw Error(msg)};
const p=JSON.parse(readFileSync(spec)),raw=read(p.path+'/run.json');
need(sha(raw)===p.manifest_sha256&&Buffer.byteLength(raw)===p.manifest_bytes,'Changed original producer');
const m=JSON.parse(raw),dir=p.path+'/output/';
need(m.solver_step==='success'&&Number(m.run_id)===Number(p.run)&&m.case===p.case&&m.source_sha===p.source_revision&&
    m.script_sha256===p.source_script_sha256,'Changed physical source');
const member=n=>{const s=read(dir+n);need(sha(s)===m.outputs[n].sha256,'Different '+n);return JSON.parse(s)};
const w=member('wall_results.json'),finished=member('stage_completion.json'),stages=member('continuation_attempts.json');
need(w.previous_common_h_mm===p.parent_h_mm&&w.actual_h_mm===p.physical_h_mm&&w.actual_parent===p.actual_parent&&
    finished.common_wall_pair_both_rules&&m.outputs['wall_results.json'].sha256===p.wall_results_sha256,'Different branch continuation');
const r=JSON.parse(receive(p,read,sha));
for(const [role,levels]of Object.entries(w.points))for(const [rule,j]of Object.entries(levels)){
 const state=m.outputs[j.state],pr=member(j.state.split('/').slice(0,-2).join('/')+'/progress.json');
 need(state.sha256===j.npz_sha256&&state.npy_raw_payload_sha256['x.npy']===j.x_sha256&&
      pr.x_sha256===j.x_sha256&&pr.checkpoint_sha256===j.npz_sha256&&pr.mode==='reaction_root'&&
      pr.latest_observation.radial_type===role&&Object.values(stages).some(t=>t.h_mm===p.physical_h_mm&&t.target_role===role&&
        t.levels[rule].x_sha256===j.x_sha256&&t.levels[rule].status==='solved'),'Wrong physical root or parent');
}
r.actual_continuation=Object.values(stages).map(t=>({h_mm:t.h_mm,from_h_mm:t.from_h_mm,parent_x_sha256:t.actual_parent_x_sha256,target_role:t.target_role,levels:t.levels}));
if(p.ring_comparison){
 const a=member(p.ring_comparison),b=member('ring_stage.json').result;
 need(b.status==='observed'&&b.sha256===m.outputs[p.ring_comparison].sha256&&a.h_mm===w.center_h_mm&&
   a.new_source_blocks===0&&a.new_equilibria===0&&!a.new_critical_thickness_at_changed_measuring_ring&&
   !a.cross_angle_common_ring_or_azimuthal_convergence_assumed,'Wrong independent original center diagnostic');
 const comparisons={};
 for(const rule of ['G3','G5']){
   const lo=a.physical_derivatives[rule]['48'],hi=a.physical_derivatives[rule]['64'];
   for(const key of ['physical_H_sha256','physical_gradient_sha256','physical_bending_gradient_sha256'])
      need(lo[key]===hi[key],'Different saved center derivative');
   const group={physical_H_sha256:hi.physical_H_sha256,physical_gradient_sha256:hi.physical_gradient_sha256};
   for(const n of ['48','64']){
     const z=a.physical_derivatives[rule][n];
     need(z.complete_fixed_dimension===33*p.K+7&&z.negative===0&&z.near_zero===0&&z.Schur_resolved,'Unresolved observation');
     group[n]={projected_inf:z.projected_inf,lambda_min:z.lambda_min,
       C_S_Schur_complement_N_per_mm:z.C_S_Schur_complement_N_per_mm,
       effective_C_S_reaction_N:z.effective_C_S_reaction_N,
       effective_C_S_reaction_wall_derivative_N_per_mm:z.effective_C_S_reaction_wall_derivative_N_per_mm};
   }
   comparisons[rule]=group;
 }
 r.same_center_ring_diagnostic={source_sha256:b.sha256,x_sha256:a.x_sha256,h_mm:a.h_mm,rings:a.ring_evaluation,comparisons,
  additional_equilibria:0,new_critical_h_at_alternate_ring:false};
}
writeFileSync(out,JSON.stringify(r,null,2)+'\n');
