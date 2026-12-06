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
    const {manifest,plan,previous,comparison:r,terminal:t,progress,retained,ring}=Object.fromEntries(
        Object.entries(p.inputs).map(([k,v])=>[k,checked(v,read)]));
    const arc=p.physical_archive;
    require(Number(manifest.run_id)===arc.run_id && manifest.source_sha===arc.source_commit &&
        arc.archive_name.endsWith('-'+manifest.job.name) && manifest.solver_step==='success' &&
        manifest.job.args.includes(p.inputs.plan.sha256) && plan.receipt[1]===p.inputs.previous.sha256 &&
        plan.archive.archive_sha256===previous.physical_archive.archive_sha256,'Different producer or previous equilibrium');
    for (const [i,k] of ['comparison','terminal','progress','retained','ring'].entries()) {
        const item=manifest.outputs[p.members[i]];
        require(item.sha256===p.inputs[k].sha256 && item.bytes===p.inputs[k].bytes,'Different original member '+k);
    }
    const f=r.current,cmp=r.comparison,sh=r.sites;
    require(t.origin.index===123 && Math.abs(t.origin.theta_deg-105)<1e-12 && t.origin.direction==='decreasing' &&
        previous.origin.index===123 && previous.origin.theta_deg===t.origin.theta_deg && r.parent.operator===previous.operator &&
        r.parent.endpoint===previous.endpoint && r.parent.x===previous.x_sha256 && r.parent.d===previous.d_sha256 &&
        r.parent.plan===p.inputs.plan.sha256 && previous.allowed_dimensions.at(-1)===638 && equal(r.allowed_dimensions,[638,644]) &&
        equal(r.physical_dimensions,[645,651]) && equal(r.original_face.grid,[48,512]) && equal(r.current_face.grid,r.original_face.grid) &&
        r.source===previous.source_rule && r.source==='g5t512' && r.material_field_moved,'Different observed return control');
    require(retained.old_work_and_frame_recomputed===false && retained.parent.material_windows.length===2 &&
        equal(sh.exterior,previous.current_face.coordinates.exterior_min) && equal(sh.interior,previous.current_face.coordinates.interior_max) &&
        equal(sh.new_windows,r.parent.material_windows) && sh.new_windows.every((s,i)=>s.radius_mm===sh.retained_windows[i].radius_mm/2) &&
        Object.values(ring.checks).every(v=>v===true) && ring.original_endpoint===previous.endpoint &&
        equal(ring.independent_new_rows,ring.rebuilt_new_rows) && r.natural_frame.full_natural_HVP_relative.every(v=>v<2e-8),
        'Different measured surface windows or retained constraints');
    require(r.stage==='adjacent displacement space measured' && t.stage==='real source field' && t.full_allowed===644 &&
        t.final.x_sha256===f.x_sha256 && t.final.d_sha256===f.d_sha256 && f.proper_pose && f.projected_inf<=2e-5 &&
        progress.x_sha256===f.x_sha256 && progress.state_sha256===t.endpoint_sha256 && t.endpoint_sha256===r.endpoint &&
        progress.file===t.endpoint && f.d_sha256===r.parent.d && f.operator_identity===t.operator,'Different source equilibrium');
    const state=manifest.outputs['peak_field/'+t.endpoint];
    require(state.sha256===r.endpoint && state.npy_raw_payload_sha256['x.npy']===f.x_sha256 &&
        state.npy_raw_payload_sha256['d.npy']===f.d_sha256,'Different terminal numerical arrays');
    for(const [k,size] of Object.entries({shell_gradient:651,contact_gradient:651,contact_travel_gradient:2,fixed_gap_travel:2,projected_total:644})) {
        const a=t.gradient_arrays[k],stored=manifest.outputs['peak_field/'+a.path];
        require(equal(a.shape,[size]) && a.npz_sha256===stored.sha256 && a.raw_sha256===stored.npy_raw_payload_sha256['values.npy'],
            'Different force member '+k);
    }
    for (const key of ['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain']) {
        verifyMetric(cmp[key],r.original_face.envelope[key],r.current_face.envelope[key]);
        require(previous.current_face.envelope[key]===cmp[key].parent,'Different earlier face extremum '+key);
    }
    for (const k of ['membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J','amplitude_ratio',
            'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm']) {
        require(previous.current_response[k]===r.original_response[k],'Different earlier source response '+k);
        verifyMetric(cmp[k],r.original_response[k],f[k]);
    }
    for(const [i,v] of f.finger_N.entries()) {
        require(v===r.current_fingers[i].outward_center_force_N,'Different finger response');
        verifyMetric(cmp.finger_N[i],previous.current_response.finger_N[i],v);
    }
    return {physical_archive:arc,previous_receipt:p.inputs.previous,origin:t.origin,physical_dimensions:r.physical_dimensions,
        allowed_dimensions:r.allowed_dimensions,source_rule:r.source,face_grid:r.current_face.grid,
        current_endpoint:{member:'peak_field/'+t.endpoint,sha256:r.endpoint,x:f.x_sha256,d:f.d_sha256,operator:f.operator_identity},
        source_values:f,source_residual:f.projected_inf,material_field_moved:r.material_field_moved,source_arrays:t.gradient_arrays,
        endpoint:r.endpoint,x_sha256:f.x_sha256,d_sha256:f.d_sha256,operator:t.operator,projected_inf:f.projected_inf,
        current_response:f,face_envelope:r.current_face.envelope,current_locations:r.current_face.coordinates,
        original_face:r.original_face,current_face:r.current_face,original_fingers:r.original_fingers,current_fingers:r.current_fingers,
        current_vectors:r.current_vectors,current_family_fit:r.current_family_fit,coordinate_change_l2:r.coordinate_change_l2,
        maximum_native_position_change_mm:r.maximum_native_position_change_mm,previous_adjacent:previous.adjacent,
        adjacent:cmp,material_windows:sh,natural_frame:r.natural_frame,original_window_check:retained,
        ring_checks:ring.checks,source_axes_on_current_field:t.source_axes,scope:r.source_and_face_scope,
        new_held_history_nodes:0,new_source_integrations:0,new_equilibria:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
