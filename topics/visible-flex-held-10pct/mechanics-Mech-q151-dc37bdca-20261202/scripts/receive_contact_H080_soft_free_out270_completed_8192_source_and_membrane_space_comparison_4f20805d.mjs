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
    if(existsSync(ref.path))return readFileSync(ref.path);
    return execFileSync('git',['show',ref.publication+':./'+ref.path],{maxBuffer:100000});
}


export function receive(p,read=readOriginal) {
    const docs=Object.fromEntries(Object.entries(p.inputs).map(([k,v])=>[k,checked(v,read)]));
    const {manifest,terminal:t,pointer,stop,previous}=docs;
    const f=t.final,face=t.face;
    require(String(manifest.run_id)===String(p.archive.run_id) && manifest.source_sha===p.archive.source_commit &&
        manifest.job.name===p.case && manifest.script_sha256===p.producer &&
        manifest.outputs['field/terminal.json'].sha256===p.inputs.terminal.sha256 &&
        manifest.outputs['field/progress.json'].sha256===p.inputs.pointer.sha256 &&
        manifest.outputs['failure_small.json'].sha256===p.inputs.stop.sha256,'Different actual 8192 source');
    require(stop.error==='TimeoutError' && stop.trace.includes('ctrl.spectrum(high,x,d,guard)') &&
        t.stage==='accepted source, independent rules and peaks' && t.origin.index===54 && t.full_allowed===3011 &&
        pointer.state_sha256===t.endpoint_sha256 && pointer.file===t.endpoint && pointer.rule==='g5t4096' &&
        encode(f)===encode(pointer.observed) && pointer.model_contract.h===.8 && pointer.model_contract.history_index===54 &&
        t.operator===f.operator_identity && manifest.outputs['field/'+pointer.file].sha256===pointer.state_sha256 &&
        Object.keys(t.source_axes).sort().join(',')==='g3t4096,g5t8192','Different actual shape or completed source');
    require(previous.endpoint_sha256===t.origin.donor && encode(previous.matched_face_grid)===encode(face.grid) &&
        encode(face.grid)===encode([48,512]) && previous.final.source_rule==='g5t4096' &&
        previous.final.x_sha256===t.origin.x && previous.final.d_sha256===t.origin.d &&
        pointer.model_contract.allowed.join(',')==='2999,3011','Different adjacent held field or face grids');
    const axes={};
    for(const [rule,v] of Object.entries(t.source_axes)) {
        require(v.stationary && v.actual.source_rule===rule && v.actual.x_sha256===f.x_sha256 &&
            v.actual.d_sha256===f.d_sha256 && v.actual.operator_identity===t.operator && v.actual.projected_inf<=2e-5 &&
            v.shell_gradient.shape.join(',')==='3015' && manifest.outputs['field/independent/'+rule+'/'+v.shell_gradient.path].sha256===v.shell_gradient.npz_sha256,
            'Different independent actual material force '+rule);
        axes[rule]={projected_inf:v.actual.projected_inf,operator:v.actual.operator_identity,x:v.actual.x_sha256,
            d:v.actual.d_sha256,shell_gradient:v.shell_gradient,observables:v.source_difference_at_final};
    }
    require(f.projected_inf<=2e-5 && f.proper_pose && f.constraint_residual<1e-7 &&
        ['radial','angular'].every(k=>face[k].passes && face[k].failed.length===0 &&
            Object.keys(face[k].items).length===11 && Object.values(face[k].items).every(v=>v.within_two_percent)),
        'Different source stationarity or sampling convergence');
    const joined={};
    for(const [k,value] of Object.entries(face.envelope)) {
        const before=previous.face_adjacent[k].fine;
        const absolute=Math.abs(before-value);
        joined[k]={previous:before,current:value,absolute,relative_to_current:value!==0?absolute/Math.abs(value):null,
            within_two_percent:value!==0?absolute/Math.abs(value)<=.02:absolute===0};
    }
    const values={};
    for(const k of ['finger_N','finger_travel_mm','finger_area_mm2','amplitude_ratio','C_over_C0','shell_J','membrane_J',
        'bending_J','contact_J','finger_J','total_potential_J','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm']) {
        values[k]={previous:previous.final[k],current:f[k]};
    }
    return {own_archive:p.archive,original_terminal:p.inputs.terminal,prior_matched_face:p.inputs.previous,
        history_index:54,theta_deg:270,h_mm:.8,waist:'compliant',lower_pole:'free',source_rule:f.source_rule,
        live_operator:t.operator,previous_endpoint:previous.endpoint_sha256,current_endpoint:t.endpoint_sha256,
        shell_size:3015,shell_allowed:3009,spring_coordinates:2,total_allowed:3011,
        x:f.x_sha256,d:f.d_sha256,current_projected_inf:f.projected_inf,source_axes:axes,
        current_held_observables:values,matched_grid:face.grid,previous_extrema:previous.peak_coordinates,
        current_extrema:face.coordinates,adjacent_displacement_space:joined,
        source_mesh_checks:{radial:face.radial,angular:face.angular},current_fingers:t.hand.fingers,
        spectrum:{available:false,stop:stop.error,stage:'current loaded material tangent',source:p.inputs.stop},
        new_equilibria:0,new_source_integrations:0,new_history_nodes:0};
}

if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
    const input=JSON.parse(readFileSync(process.argv[2] || 'parameters/contact_H080_soft_free_out270_completed_8192_source_and_membrane_space_comparison_4f20805d.json','utf8'));
    process.stdout.write(encode(receive(input)));
}
