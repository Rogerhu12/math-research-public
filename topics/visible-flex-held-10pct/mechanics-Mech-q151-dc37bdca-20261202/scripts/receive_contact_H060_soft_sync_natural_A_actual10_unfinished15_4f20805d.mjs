import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname,join} from 'node:path';
import {createHash} from 'node:crypto';
function readPrefix(reg,run,files){
    const progress=files['source_path_progress.json'];
    const ensure=(test,label)=>{if(!test)throw Error(label)};
    ensure(run.solver_step==='failure'&&files['failure_execute.json'].type==='TimeoutError','Time budget');
    ensure(progress.physical_model.fixture==='H060-compliant-sync'&&progress.request_sha256===reg.source_registration_sha256,'Original path');
    const rows=Object.keys(progress.nodes).map(Number).sort((a,b)=>a-b).map(index=>{
        const suffix=String(index).padStart(3,'0')+'.json';
        const physical=files['physical_'+suffix],time=files['node_time_'+suffix],step=files['source_step_'+suffix],selected=progress.candidates[index+'/'+step.selected_seed],field=physical.actual;
        const state=run.outputs['path_objects/'+selected.state],gradient=run.outputs[physical.shell_gradient.file];
        ensure(selected.completed&&physical.index===index&&physical.endpoint===step.endpoint&&physical.theta===5*index,'Endpoint');
        ensure(state.npy_raw_payload_sha256['x.npy']===field.x_sha256&&state.npy_raw_payload_sha256['d.npy']===field.d_sha256&&time.accepted_x===field.x_sha256&&time.accepted_d===field.d_sha256&&gradient.sha256===physical.shell_gradient.npz_sha256&&gradient.npy_raw_payload_sha256['gradient.npy']===physical.shell_gradient.raw_sha256,'Field and material gradient');
        return {index,theta_deg:physical.theta,endpoint:physical.endpoint,source_predecessor:step.source_predecessor,initial_seed:step.selected_seed,physical_operator:step.operator_identity,actual:field,source_axes:physical.source_axes,stability:step.selected_spectrum_classification,face:{grid:physical.face.grid,envelope:physical.face.fine_envelope},fingers:physical.hand.fingers,shape_fit:physical.shape,material_gradient:physical.shell_gradient,timing:time};
    });
    ensure(rows.length===3&&rows.every((row,i)=>row.index===i&&row.actual.proper_pose&&row.actual.projected_inf<=2e-5),'Accepted 0, 5 and 10 degrees');
    const iterate=progress.candidates['3/source_predecessor'],state=run.outputs['path_objects/'+iterate.state],gradient=run.outputs['materials/saved_g5_'+iterate.x_sha256+'.npz'];
    ensure(!iterate.completed&&iterate.seed_x===rows[2].actual.x_sha256&&iterate.seed_d===rows[2].actual.d_sha256&&state.npy_raw_payload_sha256['x.npy']===iterate.x_sha256&&state.npy_raw_payload_sha256['d.npy']===iterate.d_sha256&&gradient.npy_raw_payload_sha256['gradient.npy'],'Actual 15-degree iterate from 10 degrees');
    const timings=Object.fromEntries(Object.entries(files['fixed_geometry_cache.json']).map(([rule,stats])=>[rule,Object.fromEntries(Object.entries(stats).filter(([key])=>key!=='examples'))]));
    return {source:reg,fixture:progress.physical_model.fixture,held_dimensions:{shell_coefficients:639,polar_controls:7,allowed_shell:632,finger_springs:2},accepted:rows,unfinished:{index:3,theta_deg:15,candidate:iterate,state,material_gradient:gradient},cache_counters:timings,scope:'The path starts from the natural state at zero. The accepted chronological prefix reaches 10 degrees. The 15-degree iterate retains its own predecessor and complete material derivative for continuation to the first return. Each ordinary node carries its recorded stability classification.'};
}
const [root,registration,destination]=process.argv.slice(2);
if(!root||!registration||!destination)throw Error('Usage: node script.mjs TASK_ROOT REGISTRATION_JSON OUTPUT_JSON');
const reg=JSON.parse(readFileSync(registration));
function verified(path,hash,bytes){const b=readFileSync(path);if((bytes!==undefined&&b.length!==bytes)||createHash('sha256').update(b).digest('hex')!==hash)throw Error('Changed file '+path);return JSON.parse(b);}
const rp=resolve(root,reg.receipt_path),run=verified(rp,reg.receipt_sha256);
const files=Object.fromEntries(Object.entries(reg.registered_outputs).map(([name,v])=>{if(run.outputs[name].sha256!==v.sha256)throw Error(name);return [name,verified(join(dirname(rp),'output',name),v.sha256,v.bytes)];}));
writeFileSync(destination,JSON.stringify(readPrefix(reg,run,files),null,2)+'\n');
