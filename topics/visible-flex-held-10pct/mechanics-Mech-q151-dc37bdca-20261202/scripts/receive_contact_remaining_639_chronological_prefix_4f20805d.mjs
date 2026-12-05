import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname,join} from 'node:path';
import {createHash} from 'node:crypto';
function prefix(q,r,files){
    const check=(ok,reason)=>{if(!ok)throw Error(reason)};
    const h=files['source_path_progress.json'],model=h.physical_model;
    check(r.case===q.case&&r.run_id===q.run&&r.source_sha===q.source_sha&&r.script_sha256===q.original_script_sha256&&
        h.request_sha256===q.source_registration_sha256&&(model.shape_dimension??model.shell??639)===639&&
        ((model.allowed_shell??q.allowed_shell)===q.allowed_shell)&&[632,633].includes(q.allowed_shell)&&
        model.A===q.control_rows_sha256&&model.W===q.allowed_frame_sha256&&/^[\da-f]{64}$/.test(model.A)&&/^[\da-f]{64}$/.test(model.W)&&model.spring_coordinates===q.springs&&model.source_rule==='g5t512','Different path model');
    const fail=files[q.failure_member];check(r.solver_step==='failure'&&fail.type==='TimeoutError','Different stopping reason');
    function witness(c){
        const ep=r.outputs['path_objects/'+c.state],g=r.outputs['materials/saved_g5_'+c.x_sha256+'.npz'];
        check(ep.npy_raw_payload_sha256['x.npy']===c.x_sha256&&ep.npy_raw_payload_sha256['d.npy']===c.d_sha256&&
              g.npy_raw_payload_sha256['gradient.npy'],'Different chronological field, travel, or material gradient');
        return {state_sha256:ep.sha256,shell_gradient_file:g.sha256,shell_gradient_raw:g.npy_raw_payload_sha256['gradient.npy']};
    }
    const byIndex=Object.keys(h.nodes).map(Number).sort((a,b)=>a-b),accepted=[];
    for(const [j,i] of byIndex.entries()){
        const tail=String(i).padStart(3,'0')+'.json',step=files['source_step_'+tail],obs=step.actual;
        const chosen=h.candidates[i+'/'+step.selected_seed],where=witness(chosen);
        check(i===j&&i===step.index&&step.stationary_on_fine_rule&&step.sampled_stationary_chain_from_declared_anchor&&
              chosen.completed&&chosen.x_sha256===obs.x_sha256&&chosen.d_sha256===obs.d_sha256&&obs.proper_pose&&
              obs.constraint_residual<1e-7&&obs.projected_inf<=2e-5&&obs.source_rule==='g5t512'&&
              (q.springs===2||obs.finger_travel_mm.every(v=>v===0)),'Different accepted stored state');
        if(i){
            const previous=accepted[i-1];
            check(step.source_predecessor===previous.endpoint,'Broken chronological connection');
            if(step.selected_seed==='source_predecessor')check(chosen.seed_x===previous.x&&chosen.seed_d===previous.d,'Wrong selected predecessor');
        }
        const phy=files['physical_'+tail],time=files['node_time_'+tail];
        if(phy)check(phy.endpoint===step.endpoint&&phy.actual.x_sha256===obs.x_sha256&&phy.shell_gradient.npz_sha256===where.shell_gradient_file,
            'Different independent field readback');
        accepted.push({index:i,theta_deg:step.theta_deg,x:obs.x_sha256,d:obs.d_sha256,endpoint:step.endpoint,source_predecessor:step.source_predecessor,
          selected_seed:step.selected_seed,spectrum_classification:step.selected_spectrum_classification,projected_inf:obs.projected_inf,
          shell_membrane_J:obs.membrane_J,shell_bending_J:obs.bending_J,total_potential_J:obs.total_potential_J,drive_Nm:obs.drive_torque_Nm,
          upper_Nm:obs.upper_drive_torque_Nm,lower_Nm:obs.lower_drive_torque_Nm,open_N:obs.finger_N,travel_mm:obs.finger_travel_mm,
          amplitude_ratio:obs.amplitude_ratio,stored:where,
          readback:phy?{source_axes:Object.fromEntries(Object.entries(phy.source_axes??{}).map(([k,v])=>[k,{stationary:v.stationary,inf:v.actual?.projected_inf??v.projected_inf??v.residual_inf}])),
            grid:phy.face?.grid,envelope:phy.face?.fine_envelope,shape:phy.shape}:null,
          measured_timing:time??null});
    }
    check(accepted.length===q.accepted_count,'Different accepted prefix length');
    const nextIndex=accepted.length,latest=accepted.at(-1);
    const unfinished=Object.fromEntries(Object.entries(h.candidates).filter(([key])=>Number(key.split('/')[0])===nextIndex).map(([key,c])=>{
        if(c.name==='source_predecessor')check(c.seed_x===latest.x&&c.seed_d===latest.d,'Different pending predecessor');
        return [key,{selected_for_node:false,completed_candidate:c.completed,x:c.x_sha256,d:c.d_sha256,source_x:c.seed_x,source_d:c.seed_d,...witness(c)}];
    }));
    const stats=Object.fromEntries(Object.entries(files['fixed_geometry_cache.json']??{}).map(([k,v])=>[k,Object.fromEntries(Object.entries(v).filter(([n,val])=>typeof val==='number'||typeof val==='boolean'))]));
    return {producer:q,physical_model:model,accepted,unfinished_at_next_control:unfinished,measured_cache_counters:stats,
        scope:'The accepted chronological prefix starts at the undeformed natural state under the registered actuators. A saved candidate at the next control is not a completed return. Stability status and independent readbacks retain their measured per-node scope.'};
}
const [root,registration,destination]=process.argv.slice(2);
if(!root||!registration||!destination)throw Error('Usage: node script.mjs TASK_ROOT REGISTRATION OUTPUT');
const reg=JSON.parse(readFileSync(registration));
function read(path,hash,bytes){const b=readFileSync(path);if((bytes!==undefined&&b.length!==bytes)||createHash('sha256').update(b).digest('hex')!==hash)throw Error(path);return JSON.parse(b);}
const source=resolve(root,reg.receipt_path),run=read(source,reg.receipt_sha256);
const members=Object.fromEntries(Object.entries(reg.registered_outputs).map(([k,v])=>{if(run.outputs[k].sha256!==v.sha256)throw Error(k);return [k,read(join(dirname(source),'output',k),v.sha256,v.bytes)];}));
writeFileSync(destination,JSON.stringify(prefix(reg,run,members),null,2)+'\n');
