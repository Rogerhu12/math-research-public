import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname,join} from 'node:path';
import {createHash} from 'node:crypto';
function readFields(reg,run,old,files){
    const expect=(test,label)=>{if(!test)throw Error(label)};
    const t=files['field/terminal.json'],f=t.final,ptr=files['field/progress.json'],a=files['angular_summary.json'],m=files['separate_fixed75_faces/matched_96_by_512.json'],comparison=files['separate_fixed75_face_status.json'];
    expect(t.stage==='accepted source, independent rules and peaks'&&run.solver_step==='failure'&&files['failure_small.json'].type==='TimeoutError'&&old.stage==='complete'&&old.full_allowed===2435&&t.full_allowed===2435,'Unexpected solver stage');
    expect(t.endpoint_sha256===ptr.state_sha256&&t.operator===f.operator_identity&&f.source_rule==='g5t2048'&&f.x_sha256===ptr.x_sha256&&f.d_sha256===ptr.d_sha256&&JSON.stringify(f)===JSON.stringify(ptr.observed)&&f.proper_pose&&f.projected_inf<=2e-5,'Different 2048-angle field');
    expect(JSON.stringify(a.parent_1024)===JSON.stringify(old.final)&&a.owner[2]===old.endpoint_sha256&&t.origin.index===54&&t.origin.theta_deg===270&&f.finger_travel_mm.length===2,'Different angular predecessor');
    const state=run.outputs['field/'+t.endpoint];
    expect(state.sha256===t.endpoint_sha256&&state.npy_raw_payload_sha256['x.npy']===f.x_sha256&&state.npy_raw_payload_sha256['d.npy']===f.d_sha256,'Different endpoint arrays');
    for(const [k,v] of Object.entries(t.gradient_arrays)){
        const entry=run.outputs['field/'+v.path];
        expect(entry.sha256===v.npz_sha256&&entry.npy_raw_payload_sha256['values.npy']===v.raw_sha256,k);
    }
    for(const [k,v] of Object.entries(t.source_axes)){
        const ref=v.shell_gradient,entry=run.outputs['field/independent/'+k+'/'+ref.path];
        expect(v.actual.source_rule===k&&v.actual.x_sha256===f.x_sha256&&v.actual.d_sha256===f.d_sha256&&entry.sha256===ref.npz_sha256&&entry.npy_raw_payload_sha256['values.npy']===ref.raw_sha256,k);
    }
    expect(t.face.grid.join(',')===old.face.grid.join(',')&&comparison.completed&&m.equilibrium_solves===0&&m.loaded_source_derivative_evaluations===0,'Changed face read');
    const difference=(a,b)=>({previous:a,current:b,absolute:Math.abs(b-a),relative_to_current:b===0?null:Math.abs(b-a)/Math.abs(b)});
    const faces=Object.fromEntries(Object.entries(t.face.envelope).map(([k,v])=>[k,difference(old.face.envelope[k],v)]));
    const loaded=Object.fromEntries(['membrane_J','bending_J','shell_J','total_potential_J','contact_J','finger_J','amplitude_ratio','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'].map(k=>[k,difference(old.final[k],f[k])]));
    return {registration:reg,soft_free_outgoing_270:{source_stage:t.stage,allowed:2435,endpoint:t.endpoint_sha256,old_1024_endpoint:old.endpoint_sha256,initial_2048_residual:a.initial_2048.projected_inf,measured:f,independent_sources:Object.fromEntries(Object.entries(t.source_axes).map(([k,v])=>[k,{stationary:v.stationary,actual:v.actual,shell_gradient:v.shell_gradient}])),fingers:t.finger_vectors.actual,hand:t.hand,face:t.face,adjacent_1024_to_2048:{same_grid:t.face.grid,face:faces,loaded,finger_opening_N:f.finger_N.map((v,i)=>difference(old.final.finger_N[i],v)),finger_travel_mm:f.finger_travel_mm.map((v,i)=>difference(old.final.finger_travel_mm[i],v))},original_1024_spectrum:old.spectrum_head,current_spectrum:'The 2048-angle run stopped while assembling its material tangent. The endpoint, both independent sources and face readback had already been saved.'},fixed_free_outgoing_75:{original_readback_plan:comparison.plan,fields:m.fields,same_grid_M8_to_M12:m.same_grid_M8_to_M12,equilibrium_solves:m.equilibrium_solves,loaded_source_derivative_evaluations:m.loaded_source_derivative_evaluations,scope:m.scope}};
}
const [root,registration,destination]=process.argv.slice(2);
if(!root||!registration||!destination)throw Error('Usage: node script.mjs TASK_ROOT REGISTRATION OUTPUT');
const reg=JSON.parse(readFileSync(registration));
function read(file,h,n){const b=readFileSync(file);if(createHash('sha256').update(b).digest('hex')!==h||(n!==undefined&&b.length!==n))throw Error(file);return JSON.parse(b);}
const path=resolve(root,reg.receipt_path),run=read(path,reg.receipt_sha256);
const files=Object.fromEntries(Object.entries(reg.registered_outputs).map(([k,v])=>{if(run.outputs[k].sha256!==v.sha256)throw Error(k);return [k,read(join(dirname(path),'output',k),v.sha256,v.bytes)];}));
const ref=reg.previous_terminal,previous=read(resolve(root,ref.path),ref.sha256,ref.bytes);
writeFileSync(destination,JSON.stringify(readFields(reg,run,previous,files),null,2)+'\n');
