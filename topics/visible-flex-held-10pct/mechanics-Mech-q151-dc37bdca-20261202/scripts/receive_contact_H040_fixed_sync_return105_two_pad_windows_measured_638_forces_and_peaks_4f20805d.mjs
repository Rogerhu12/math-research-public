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



const quantities=['membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J',
    'amplitude_ratio','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'];
const surfaces=['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain'];

function checkChange(c, before, after, moment=false) {
    const delta=Math.abs(after-before);
    const small=moment && Math.max(Math.abs(before),Math.abs(after))<1e-12;
    const ratio=after===0 || small?null:delta/Math.abs(after);
    const passed=small?null:ratio===null?delta===0:ratio<=.02;
    require(Number.isFinite(before) && Number.isFinite(after) && c.parent===before && c.current===after &&
        c.absolute_difference===delta && c.relative_to_current===ratio && c.within_two_percent===passed,
        'Different adjacent displacement-level measurement');
}
function member(r,name) {
    const actual=r.members[name];
    require(actual && actual.bytes>0 && /^[0-9a-f]{64}$/.test(actual.sha256),'Missing original archive member '+name);
    return actual;
}
export function receive(p,read=readOriginal) {
    const {manifest,measured,request,source,prior}=Object.fromEntries(
        Object.entries(p.inputs).map(([key,r])=>[key,checked(r,read)]));
    const r=measured;
    require(manifest.source_sha===p.archive.source_commit && manifest.job.name===p.case &&
        manifest.job.args[3]===p.inputs.request.sha256 &&
        manifest.outputs['received_H040_fixed_sync_return105_actual_pressure_space.json'].sha256===p.inputs.measured.sha256 &&
        r.new_held_history_nodes===0 && r.new_equilibria===0 && r.new_source_integrations===0 &&
        r.archive.archive_id===15986889742 && r.archive.archive_sha256===request.archive.archive_sha256 &&
        r.archive.run_id===request.archive.run_id && r.archive.job_id===request.archive.job_id &&
        source.formal[0]===p.inputs.prior.path && source.formal[1]===p.inputs.prior.sha256 &&
        request.original_plan[1]===p.inputs.source.sha256 && r.original_632_receipt[1]===p.inputs.prior.sha256 &&
        r.producer[1]===p.inputs.source.sha256,'Different source archive or original 632-coordinate equilibrium');
    const origin=r.origin;
    require(origin.index===123 && origin.direction==='decreasing' && Math.abs(origin.theta_deg-105)<1e-10 &&
        prior.origin.control_sha256===origin.control_sha256 && r.source==='g5t512' &&
        r.allowed_dimensions.join(',')==='632,638' && r.physical_dimensions.join(',')==='639,645' &&
        prior.allowed_shape_dimension===632 && prior.spring_coordinates===0 &&
        r.current.x_sha256===r.x && r.current.d_sha256===r.fixed_travel &&
        r.current.finger_travel_mm.every(v=>v===0) && r.current_fingers.length===2 &&
        r.projected_inf<=2e-5 && Math.abs(r.projected_inf-r.current.projected_inf)<=2e-8 &&
        r.current_face.grid.join(',')==='48,512' && r.original_face.grid.join(',')==='48,512' &&
        r.new_projected_work.length===6 && Object.values(r.ring_checks).every(v=>v===true),
        'Different controlled geometry, recorded reactions or stationary branch');
    for(const k of quantities){
        require(r.original[k]===prior.current_equilibrium[k],'Different reaction at the previous equilibrium');
        checkChange(r.adjacent[k],r.original[k],r.current[k],k.endsWith('_Nm'));
    }
    for(let i=0;i<2;i++){
        require(r.original.finger_N[i]===prior.current_equilibrium.finger_N[i],'Different original finger reaction');
        checkChange(r.adjacent.finger_N[i],r.original.finger_N[i],r.current.finger_N[i]);
    }
    for(const k of surfaces){
        require(r.original_face.envelope[k]===prior.face_envelope[k],'Different original face peak');
        checkChange(r.adjacent[k],r.original_face.envelope[k],r.current_face.envelope[k]);
    }
    for(const name of ['actual_105_pressure_displacement_comparison.json','peak_field/progress.json',
            'peak_field/terminal.json','return105_two_ring_cartesian_observations.json'])member(r,name);
    return {reader_archive:p.archive,physical_archive:r.archive,original_physical_members:r.members,
        original_632_receipt:p.inputs.prior,measured_source:p.inputs.measured,origin,
        physical_dimensions:r.physical_dimensions,allowed_dimensions:r.allowed_dimensions,source_rule:r.source,
        face_grid:r.current_face.grid,endpoint:r.endpoint,x_sha256:r.x,d_sha256:r.fixed_travel,
        projected_inf:r.projected_inf,operator:r.operator,original_response:r.original,current_response:r.current,
        adjacent:r.adjacent,original_face:r.original_face,current_face:r.current_face,
        original_fingers:r.original_fingers,current_fingers:r.current_fingers,
        original_family_fit:r.original_family_fit,current_family_fit:r.current_family_fit,
        current_vectors:r.current_vectors,field_moved:r.material_field_moved,
        maximum_native_position_change_mm:r.maximum_native_position_change_mm,coordinate_change_l2:r.coordinate_change_l2,
        virtual_work_of_added_directions:r.new_projected_work,ring_checks:r.ring_checks,
        source_axes:r.source_axes,source_and_face_scope:r.source_and_face_grid,
        new_held_history_nodes:0,new_source_integrations:0,new_equilibria:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
