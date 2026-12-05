import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname,join} from 'node:path';
import {createHash} from 'node:crypto';
function receive(q, run, members) {
    const check = (v, name) => { if (!v) throw Error(name); };
    const start=members['angular_summary.json'], terminal=members['field/terminal.json'];
    const saved=members['field/progress.json'], failure=members['failure_small.json'];
    const before=start.parent_2048, atFirst=start.initial_4096, target=terminal.final;
    const axis=terminal.source_axes.g3t4096, origin=terminal.origin;
    check(run.run_id===q.run && run.case===q.case && run.source_sha===q.source && run.script_sha256===q.producer && run.solver_step==='failure', 'producer');
    check(start.initial_source_traversals===0 && before.source_rule==='g5t2048' && atFirst.source_rule==='g5t4096' &&
          before.x_sha256===atFirst.x_sha256 && before.d_sha256===atFirst.d_sha256 && atFirst.projected_inf>2e-5,'original 2048 state');
    const contract=saved.model_contract, space=contract.physical_parent.physical_parent.physical_parent;
    check(space.physical===2439 && space.allowed_shell===2433 && space.spring_coordinates===2 && terminal.full_allowed===2435 &&
          origin.index===54 && origin.theta_deg===270 && terminal.stage==='real source field' && contract.source==='g5t4096' &&
          contract.source_axes.join(',')==='g3t4096,g5t8192' && target.operator_identity===terminal.operator,'target space');
    check(target.proper_pose && target.projected_inf<=2e-5 && target.source_rule===saved.rule && saved.rule==='g5t4096' &&
          target.x_sha256===saved.x_sha256 && target.d_sha256===saved.d_sha256 && target.constraint_residual<1e-7,'loaded equilibrium');
    const state=run.outputs['field/'+terminal.endpoint];
    check(state.sha256===terminal.endpoint_sha256 && state.sha256===saved.state_sha256 &&
          state.npy_raw_payload_sha256['x.npy']===saved.x_sha256 && state.npy_raw_payload_sha256['d.npy']===saved.d_sha256,'endpoint');
    function array(meta, dir) {
        const entry=run.outputs[dir+meta.path];
        check(entry.sha256===meta.npz_sha256 && entry.npy_raw_payload_sha256['values.npy']===meta.raw_sha256,meta.path);
        return meta;
    }
    const gradients=Object.fromEntries(Object.entries(terminal.gradient_arrays).map(([key,v])=>[key,array(v,'field/')]));
    check(gradients.shell_gradient.shape[0]===2439 && gradients.projected_total.shape[0]===2435 &&
          gradients.contact_travel_gradient.shape[0]===2 && gradients.spring_gradient.shape[0]===2,'gradient dimensions');
    check(axis.stationary && axis.actual.projected_inf<=2e-5 && axis.actual.source_rule==='g3t4096' &&
          axis.actual.x_sha256===target.x_sha256 && axis.actual.d_sha256===target.d_sha256,'independent radial source');
    array(axis.shell_gradient,'field/independent/g3t4096/');
    check(Object.keys(terminal.source_axes).length===1 && failure.type==='TimeoutError' && !terminal.spectrum &&
          !terminal.face && terminal.finger_vectors.checked && terminal.finger_vectors.actual.x_sha256===target.x_sha256,'readback stage');
    const difference={};
    for(const name of ['membrane_J','bending_J','shell_J','total_potential_J','amplitude_ratio']) {
        difference[name]={absolute:Math.abs(target[name]-before[name]),relative_to_4096:Math.abs(target[name]-before[name])/Math.abs(target[name])};
    }
    difference.per_pad_opening_relative_to_4096=target.finger_N.map((force,i)=>Math.abs(force-before.finger_N[i])/Math.abs(force));
    return {schema:'held-source-equilibrium-receipt-v1',producer:q,owner:terminal.origin,space,source_change:{previous:before,at_previous_field_on_target_source:atFirst,
        accepted:target,difference},independent_g3_on_4096:axis,actual_endpoint:state,gradients,hand:terminal.hand,
        measured_pad_resultants:terminal.finger_vectors.actual,pending:['G5 on 8192 azimuths','independent face evaluation at the 4096 equilibrium','deformed tangent spectrum at the 4096 equilibrium'],
        stop:{type:failure.type,message:failure.message}};
}
const [root,plan,output]=process.argv.slice(2);
const q=JSON.parse(readFileSync(plan));
function read(path,meta){ const bytes=readFileSync(path); if(bytes.length!==meta.bytes||createHash('sha256').update(bytes).digest('hex')!==meta.sha256)throw Error(path); return JSON.parse(bytes); }
const path=resolve(root,q.directory,'run.json');
const r=read(path,{bytes:q.manifest_bytes,sha256:q.manifest_sha256});
const data=Object.fromEntries(Object.entries(q.members).map(([key,meta])=>{ if(r.outputs[key].sha256!==meta.sha256)throw Error(key); return [key, read(join(dirname(path),'output',key),meta)]; }));
writeFileSync(output,JSON.stringify(receive(q,r,data),null,2)+'\n');
