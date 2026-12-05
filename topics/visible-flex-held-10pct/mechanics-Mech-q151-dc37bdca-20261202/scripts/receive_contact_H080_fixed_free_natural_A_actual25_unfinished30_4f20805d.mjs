import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname,join} from 'node:path';
import {createHash} from 'node:crypto';
function prefix(reg,run,files){
    const ensure=(x,why)=>{if(!x)throw Error(why)};
    const pointer=files['source_path_progress.json'],failure=files['failure_execute.json'],frame=pointer.physical_model;
    ensure(run.solver_step==='failure'&&failure.type==='TimeoutError'&&pointer.request_sha256===reg.source_registration_sha256,'Different original path');
    ensure(frame.fixture==='H080-fixed-free'&&frame.shape_dimension===639&&frame.allowed_shell===633&&frame.spring_coordinates===0&&frame.pad[2]===256,'Different fixed fixture');
    const nodes=Object.keys(pointer.nodes).map(Number).sort((a,b)=>a-b).map(i=>{
        const suffix=String(i).padStart(3,'0')+'.json',step=files['source_step_'+suffix],field=step.actual;
        const choice=pointer.candidates[i+'/'+step.selected_seed],state=run.outputs['path_objects/'+choice.state],gradient=run.outputs['materials/saved_g5_'+choice.x_sha256+'.npz'];
        ensure(choice.completed&&choice.x_sha256===field.x_sha256&&choice.d_sha256===field.d_sha256&&state.npy_raw_payload_sha256['x.npy']===field.x_sha256&&state.npy_raw_payload_sha256['d.npy']===field.d_sha256&&gradient.npy_raw_payload_sha256['gradient.npy'],'Changed accepted endpoint');
        ensure(step.stationary_on_fine_rule&&step.sampled_stationary_chain_from_declared_anchor&&field.proper_pose&&field.projected_inf<=2e-5&&field.finger_travel_mm.every(v=>v===0),'Changed field or constrained travel');
        const physical=files['physical_'+suffix];
        if(physical)ensure(physical.endpoint===step.endpoint&&physical.actual.x_sha256===field.x_sha256&&physical.shell_gradient.npz_sha256===gradient.sha256,'Different measured field');
        return {index:i,theta_deg:step.theta_deg,source_predecessor:step.source_predecessor,selected_seed:step.selected_seed,predecessor_x:choice.seed_x,predecessor_d:choice.seed_d,endpoint:step.endpoint,actual:field,material_gradient:gradient,stability:step.selected_spectrum_classification,readback:physical?{source_axes:physical.source_axes,face_grid:physical.face.grid,face_envelope:physical.face.fine_envelope,face_coordinates:physical.face.peak_coordinates,finger_vectors:physical.hand,shape:physical.shape}:null};
    });
    ensure(nodes.length===6&&nodes.every((row,i)=>i===row.index&&Math.abs(row.theta_deg-5*i)<1e-9&&(i===0||row.source_predecessor===nodes[i-1].endpoint&&row.predecessor_x===nodes[i-1].actual.x_sha256&&row.predecessor_d===nodes[i-1].actual.d_sha256)),'Original six consecutive control states');
    const next=pointer.candidates['6/source_predecessor'],state=run.outputs['path_objects/'+next.state],gradient=run.outputs['materials/saved_g5_'+next.x_sha256+'.npz'];
    ensure(!next.completed&&next.seed_x===nodes[5].actual.x_sha256&&next.seed_d===nodes[5].actual.d_sha256&&state.npy_raw_payload_sha256['x.npy']===next.x_sha256&&state.npy_raw_payload_sha256['d.npy']===next.d_sha256&&gradient.npy_raw_payload_sha256['gradient.npy'],'Different pending 30-degree state');
    const timing=Object.fromEntries(Object.entries(files['fixed_geometry_cache.json']).map(([k,v])=>[k,Object.fromEntries(Object.entries(v).filter(([name])=>!['context','examples','rule'].includes(name)))]));
    return {source:reg,physical_model:frame,accepted:nodes,unfinished:{index:6,theta_deg:30,candidate:next,state,material_gradient:gradient},measured_cache_counters:timing,scope:'Chronological 0 to 25 degrees in the actual 633-coordinate H080 chart. Independent shell integration and face envelopes are included at the measured 0 and 20 degree stations. Ordinary stability classifications follow the original selection. The independent 50-degree benchmark remains outside this prefix.'};
}
const [root,registration,destination]=process.argv.slice(2);
if(!root||!registration||!destination)throw Error('Usage: node script.mjs TASK_ROOT REGISTRATION OUTPUT');
const reg=JSON.parse(readFileSync(registration));
function read(path,hash,bytes){const b=readFileSync(path);if((bytes!==undefined&&b.length!==bytes)||createHash('sha256').update(b).digest('hex')!==hash)throw Error(path);return JSON.parse(b);}
const source=resolve(root,reg.receipt_path),run=read(source,reg.receipt_sha256);
const members=Object.fromEntries(Object.entries(reg.registered_outputs).map(([k,v])=>{if(run.outputs[k].sha256!==v.sha256)throw Error(k);return [k,read(join(dirname(source),'output',k),v.sha256,v.bytes)];}));
writeFileSync(destination,JSON.stringify(prefix(reg,run,members),null,2)+'\n');
