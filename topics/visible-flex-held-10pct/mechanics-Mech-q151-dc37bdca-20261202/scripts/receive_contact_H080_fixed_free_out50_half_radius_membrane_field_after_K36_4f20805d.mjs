import { createHash } from 'node:crypto';
import { existsSync, readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const require=(value,message)=>{if(!value)throw Error(message);};
const digest=body=>createHash('sha256').update(body).digest('hex');
const encode=doc=>JSON.stringify(doc,null,2)+'\n';

function checked(ref,read) {
    const body=Buffer.from(read(ref));
    require(body.length===ref.bytes && digest(body)===ref.sha256,'Different original '+ref.path);
    return JSON.parse(body.toString('utf8'));
}

function readOriginal(ref) {
    if(existsSync(ref.path)) {
        const local=readFileSync(ref.path);
        if(local.length===ref.bytes && digest(local)===ref.sha256)return local;
    }
    return execFileSync('git',['show',ref.publication+':./'+ref.path],{maxBuffer:100000});
}



const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);

function verifyMetric(row, before, current) {
    const difference=Math.abs(before-current);
    require(row.parent===before && row.current===current && row.absolute_difference===difference,
        'Different original adjacent field values');
    if (row.relative_to_current!==null)
        require(current!==0 && row.relative_to_current===difference/Math.abs(current) &&
            row.within_two_percent===(row.relative_to_current<=.02),'Different relative-to-current comparison');
}

export function receive(p,read=readOriginal) {
    const {manifest,plan,previous,comparison:r,terminal:t,progress,ring}=Object.fromEntries(
        Object.entries(p.inputs).map(([k,v])=>[k,checked(v,read)]));
    const arc=p.physical_archive;
    require(Number(manifest.run_id)===arc.run_id && manifest.source_sha===arc.source_commit &&
        arc.archive_name.endsWith('-'+manifest.job.name) && manifest.solver_step==='success' &&
        manifest.job.args.includes(p.inputs.plan.sha256) && plan.accepted[1]===p.inputs.previous.sha256 &&
        plan.archive.archive_sha256===previous.physical_archive.archive_sha256,'Different parent or numerical producer');
    for (const [i,k] of ['comparison','terminal','progress','ring'].entries()) {
        const item=manifest.outputs[p.members[i]];
        require(item.sha256===p.inputs[k].sha256 && item.bytes===p.inputs[k].bytes,'Different numerical member '+k);
    }
    const keys=['membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J','amplitude_ratio',
        'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'];
    const faceKeys=['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain'];
    require(equal(previous.fixture,[.8,'fixed','free']) && previous.index===10 && previous.theta_deg===50 &&
        r.source==='g5t512' && r.source===previous.source_rule && r.parent.plan===p.inputs.plan.sha256 &&
        r.parent.endpoint===previous.current_endpoint.sha256 && r.parent.x===previous.current_endpoint.x &&
        r.parent.d===previous.current_endpoint.d && r.parent.operator===previous.current_endpoint.operator &&
        equal(r.physical_dimensions,[1869,1872]) && equal(r.allowed_dimensions,[1863,1866]) &&
        previous.allowed_dimensions.at(-1)===1863 && equal(r.original_face.grid,[48,512]) &&
        equal(r.current_face.grid,r.original_face.grid) && r.material_field_moved && r.stage==='adjacent displacement space measured',
        'Different fixed-free 50 degree section, endpoint or material coordinates');
    const site=r.sites,projection=r.natural_frame;
    require(equal(site.membrane,previous.current_locations.middle_min) &&
        equal(site.new_window,r.parent.material_windows[0]) && site.new_window.radius_mm===site.wide.radius_mm/2 &&
        site.new_window.source_peak.u===site.membrane.u_rad && site.membrane.side===-1 &&
        ring.x===r.parent.x && equal(ring.direct_new_rows,ring.native_new_rows) &&
        projection.original_A===r.parent.A && projection.original_W===r.parent.W && projection.original_H0===r.parent.H0 &&
        projection.full_natural_HVP_relative.length===2 && projection.full_natural_HVP_relative.every(v=>v<=2e-8),
        'Different measured shoulder window, retained ring or natural actions');
    const comp=r.comparison,v=r.current,old=r.original_response;
    require(t.stage==='real source field' && t.origin.index===10 && t.origin.theta_deg===50 && t.full_allowed===1866 &&
        v.projected_inf<=2e-5 && v.proper_pose && t.final.x_sha256===v.x_sha256 && t.final.d_sha256===v.d_sha256 &&
        t.final.operator_identity===v.operator_identity && t.final.projected_inf===v.projected_inf &&
        old.x_sha256===r.parent.x && v.source_rule===r.source && progress.x_sha256===v.x_sha256 &&
        progress.state_sha256===t.endpoint_sha256 && t.endpoint_sha256===r.endpoint &&
        progress.file===t.endpoint && v.d_sha256===r.parent.d,'Different source-stationary terminal');
    const state=manifest.outputs['peak_field/'+t.endpoint];
    require(state.sha256===r.endpoint && state.npy_raw_payload_sha256['x.npy']===v.x_sha256 &&
        state.npy_raw_payload_sha256['d.npy']===v.d_sha256,'Different measured terminal state or fixed gap');
    for (const [name,size] of Object.entries({shell_gradient:1872,contact_gradient:1872,contact_travel_gradient:2,
            fixed_gap_travel:2,projected_total:1866})) {
        const arr=t.gradient_arrays[name],saved=manifest.outputs['peak_field/'+arr.path];
        require(arr.shape.length===1 && arr.shape[0]===size && arr.npz_sha256===saved.sha256 &&
            arr.raw_sha256===saved.npy_raw_payload_sha256['values.npy'],'Different original physical force '+name);
    }
    for (const k of keys) verifyMetric(comp[k],old[k],v[k]);
    for (const [j,f] of v.finger_N.entries()) verifyMetric(comp.finger_N[j],old.finger_N[j],f);
    for (const k of faceKeys) {
        verifyMetric(comp[k],r.original_face.envelope[k],r.current_face.envelope[k]);
        require(r.original_face.envelope[k]===previous.face_envelope[k],'Different earlier field peak '+k);
    }
    return {physical_archive:arc,previous_receipt:p.inputs.previous,fixture:previous.fixture,index:10,theta_deg:50,
        source_rule:r.source,face_grid:r.current_face.grid,shell_dimensions:r.physical_dimensions,
        allowed_dimensions:r.allowed_dimensions,parent_endpoint:previous.current_endpoint,
        current_endpoint:{member:'peak_field/'+t.endpoint,sha256:r.endpoint,x:v.x_sha256,d:v.d_sha256,operator:v.operator_identity},
        source_values:v,source_residual:v.projected_inf,material_field_moved:r.material_field_moved,material_window:site,
        additional_material_work:r.material_virtual_work,added_contact_work:r.contact_virtual_work,
        natural_frame:projection,source_arrays:t.gradient_arrays,face_envelope:r.current_face.envelope,
        current_locations:r.current_face.coordinates,previous_middle:previous.comparisons.middle_max_abs_strain,
        comparisons:comp,source_axes_on_current_field:t.source_axes,scope:r.source_and_face_scope,
        new_held_history_nodes:0,new_equilibria:0,new_source_integrations:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
