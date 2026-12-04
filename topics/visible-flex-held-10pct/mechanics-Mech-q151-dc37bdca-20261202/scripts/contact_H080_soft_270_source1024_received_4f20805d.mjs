/** Read the original 1024-source held shell, pressure and independent derivative registrations. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

function summarize(q,r,s,p,i){
    const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
    const ck=(a,m)=>{if(!a)throw new Error(m);};
    const f=s.final,c=p.model_contract,sp=s.spectrum_head,z=r.outputs[s.endpoint],axis=s.independent.g5t2048;
    ck(r.run_id===q.run && r.case===q.case && r.source_sha===q.source_sha && r.solver_step==='success' &&
       q.producer_sha256===s.producer_sha256 && r.script_sha256===s.producer_sha256 && q.producer_plan_sha256===s.plan_sha256,
       'Different source job');
    ck(s.stage==='complete' && p.file===s.endpoint && s.endpoint===q.endpoint && q.endpoint_sha256===p.state_sha256 &&
       s.endpoint_sha256===z.sha256 && z.sha256===q.endpoint_sha256 && eq(f,p.observed) && eq(p.origin,s.parent) &&
       s.parent.index===54 && s.parent.theta_deg===270 && s.parent.direction==='increasing' && c.source===f.source_rule &&
       p.rule===f.source_rule && f.source_rule==='g5t1024' && eq(c.spring_indices,[2997,2998]) && eq(c.parent.contact,[96,3072,128]) &&
       c.parent.K===24 && c.parent.M===20 && c.parent.h===.8 && c.parent.spring_stiffness===1 && c.parent.local_basis.length===2 &&
       f.proper_pose && f.constraint_residual<1e-7 && f.projected_inf===q.source_inf && f.projected_inf<=2e-5 && 
       f.finger_travel_mm.every(v=>v>0) && f.x_sha256===q.x_sha256 && f.x_sha256===i.x_sha256 &&
       f.x_sha256===z.npy_raw_payload_sha256['x.npy'] && f.d_sha256===q.d_sha256 && f.d_sha256===i.finger_travel_sha256 &&
       f.d_sha256===z.npy_raw_payload_sha256['d.npy'],'Different held field');
    ck(sp.dimension===2999 && sp.projected_inf===f.projected_inf && s.spectrum_sha256===r.outputs['spectrum1024.json'].sha256
       && s.effective_classification===q.effective_classification && s.independent.g3t1024.stationary &&
       !axis.stationary && axis.observed.projected_inf===q.readback_inf && q.readback_inf>2e-5 &&
       axis.observed.x_sha256===f.x_sha256 && axis.observed.d_sha256===f.d_sha256 && axis.shell_gradient.raw_sha256===q.readback_raw_sha256 &&
       r.outputs['independent_work/g5t2048/'+axis.shell_gradient.path].sha256===axis.shell_gradient.npz_sha256 &&
       r.outputs['independent_work/g5t2048/'+axis.shell_gradient.path].npy_raw_payload_sha256['values.npy']===q.readback_raw_sha256 &&
       eq(s.matched_face_grid,[48,512]),'Different joint spectrum or saved independent derivative');
    const selected=['membrane_J','bending_J','shell_J','total_potential_J','contact_J','amplitude_ratio','finger_N_0','finger_N_1','finger_area_mm2_0','finger_area_mm2_1','drive_torque_Nm'];
    return {source:q,control:c.parent.contact,allowed_dimensions:{shell:2997,springs:2},parent_space:'F15 / K24 M20 / 36 localized Cartesian modes',
        initial_source_inf:s.initial.projected_inf,final:f,head_of_measured_spectrum:sp,effective_classification:s.effective_classification,
        independent:Object.fromEntries(Object.entries(s.independent).map(([k,v])=>[k,{stationary:v.stationary,source_inf:v.observed.projected_inf,signed_shell_gradient:v.shell_gradient}])),
        same_field_gradient_replay_linf:s.old_full_gradient_replay_inf,force:s.fingers.map(v=>({opening_axis_N:v.outward_center_force_N,scalar_pressure_integral_N:v.pressure_normal_force_N,
         positive_weight_area_mm2:v.active_area_mm2,penalty_overlap_mm:v.peak_overlap_mm})),
        source_equilibria:Object.fromEntries(selected.filter(k=>s.adjacent_source_equilibria[k]).map(k=>[k,s.adjacent_source_equilibria[k]])),
        matched_face_grid:s.matched_face_grid,same_grid_peak_comparison:s.face_adjacent,face_sampling:s.face_sampling,
        local_skin:{source_sha256:s.indentation_sha256,definition:i.definition,each_finger_64:i.fingers.map(v=>v.measurements['64']),
             each_finger_32:i.fingers.map(v=>v.measurements['32'])},
        scope:'One soft/free 270-degree endpoint. The 512-to-1024 physical values and the 2048 same-state source residual are independent checks. The official JSON signs the full spectrum and both NPZ gradients. This compact read does not assemble an equilibrium or a spectrum.'};
}

const base=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const [planPath,out]=process.argv.slice(2);
if (!out) throw new Error('Usage: node receiver.mjs continuation-plan.json result.json');
const q=JSON.parse(readFileSync(planPath)).anchor;
function read(path,sha){const b=readFileSync(path);if(createHash('sha256').update(b).digest('hex')!==sha)throw new Error('Different original '+path);return JSON.parse(b);}
const path=resolve(base,q.receipt_path),r=read(path,q.receipt_sha256);
read(resolve(base,q.producer_plan),q.producer_plan_sha256);
function official(k){if(r.outputs[k].sha256!==q.members[k])throw new Error('Different registered member '+k);return read(resolve(dirname(path),'output',k),q.members[k]);}
const result=summarize(q,r,official('angular_summary.json'),official('progress.json'),official('indentation1024.json'));
writeFileSync(out,JSON.stringify(result,null,2)+'\n');
