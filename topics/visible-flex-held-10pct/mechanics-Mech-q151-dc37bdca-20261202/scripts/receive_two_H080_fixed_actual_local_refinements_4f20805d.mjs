import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
function receive(q,r,z){
    const require=(ok,text)=>{if(!ok)throw Error(text)};
    const t=z['field/terminal.json'],s=z[q.summary],x=t.final.x_sha256,d=t.final.d_sha256;
    require(String(r.run_id)===q.run&&r.case===q.case&&r.source_sha===q.source_sha&&r.solver_step==='success'&&r.script_sha256===q.producer_sha256,'Different original job');
    const endpoint='field/'+t.endpoint,ep=r.outputs[endpoint];
    require(ep.sha256===t.endpoint_sha256&&ep.npy_raw_payload_sha256['x.npy']===x&&ep.npy_raw_payload_sha256['d.npy']===d&&
        t.final.proper_pose&&t.final.projected_inf<=2e-5&&t.final.constraint_residual<1e-7&&t.final.finger_travel_mm.every(v=>v===0),'Different held endpoint');
    require(t.origin.index===q.index&&t.origin.theta_deg===q.degree&&t.origin.direction===q.direction&&t.operator===t.final.operator_identity&&
        t.full_allowed===q.allowed&&t.spectrum_head.dimension===q.allowed&&r.outputs['field/spectrum.json'].sha256===t.spectrum_sha256,'Different control or endpoint spectrum');
    for(const rec of Object.values(t.gradient_arrays)){
        const member=r.outputs['field/'+rec.path];
        require(member.sha256===rec.npz_sha256&&Object.values(member.npy_raw_payload_sha256).includes(rec.raw_sha256),'Different terminal derivative');
    }
    const axes={};
    for(const [name,a] of Object.entries(t.source_axes)){
        require(a.actual.x_sha256===x&&a.actual.d_sha256===d&&a.actual.source_rule===name,'Different independent physical state');
        if(a.shell_gradient){
            const m=r.outputs['field/independent/'+name+'/'+a.shell_gradient.path];
            require(m.sha256===a.shell_gradient.npz_sha256&&Object.values(m.npy_raw_payload_sha256).includes(a.shell_gradient.raw_sha256),'Different independent material derivative');
        }
        axes[name]={stationary:a.stationary,actual_residual_inf:a.actual.projected_inf,shell_gradient:a.shell_gradient??null};
    }
    const measured=t.finger_vectors.actual;
    require(measured.x_sha256===x&&measured.d_sha256===d&&t.finger_vectors.checked&&
        Math.abs(t.final.upper_drive_torque_Nm+t.final.lower_drive_torque_Nm-t.final.drive_torque_Nm)<1e-10,'Different force or end moments');
    const spectrum=z['field/spectrum.json']?.spectrum;
    if(spectrum){
        const eig=spectrum.sorted_eigenvalues;
        require(eig.length===q.allowed&&eig[0]===t.spectrum_head.active_side_lowest&&eig.every((v,i)=>Number.isFinite(v)&&(!i||v>=eig[i-1])),'Different ordered spectrum');
    }
    require(s.stage==='complete'&&s.final.x_sha256===x&&s.final.d_sha256===d&&s.spectrum_head.dimension===t.full_allowed,'Different stage summary');
    return {producer:q,endpoint:{member:endpoint,sha256:t.endpoint_sha256,x,d},degrees:q.degree,direction:q.direction,
        shell_coordinates:t.gradient_arrays.shell_gradient.shape[0],allowed_with_fixed_fingers:t.full_allowed,operator:t.operator,
        terminal_gradient_arrays:t.gradient_arrays,held:t.final,finger_forces:measured,area_weighted_family_fit:t.hand.fit,
        spectrum:{...t.spectrum_head,file:'field/spectrum.json',sha256:t.spectrum_sha256,member_bytes:r.outputs['field/spectrum.json'].bytes,
            full_sorted_eigenvalues_rechecked_in_this_reader:Boolean(spectrum)},
        independent_source_rules:axes,matched_surface_grid:t.face.grid,face_envelope:t.face.envelope,face_locations:t.face.coordinates,
        face_sampling:{radial:t.face.radial,angular:t.face.angular},adjacent_held:s.angular_quantities_512_to_1024??s.physics,
        adjacent_common_surface:s.angular_face_512_to_1024??s.faces,scope:q.scope};
}
const [registration,runFile,folder,destination]=process.argv.slice(2);
if(!destination)throw Error('node receive_two_H080_fixed_actual_local_refinements_4f20805d.mjs registration.json run.json output_folder result.json');
const sha=b=>createHash('sha256').update(b).digest('hex');
const q=JSON.parse(readFileSync(registration)),rb=readFileSync(runFile);
if(rb.length!==q.receipt_bytes||sha(rb)!==q.receipt_sha256)throw Error('Different run manifest');
const r=JSON.parse(rb),z={};
for(const [n,v] of Object.entries(q.text_inputs)){
    const b=readFileSync(join(folder,n));
    if(b.length!==v.bytes||sha(b)!==v.sha256||r.outputs[n].sha256!==v.sha256)throw Error('Different member '+n);
    z[n]=JSON.parse(b);
}
writeFileSync(destination,JSON.stringify(receive(q,r,z),null,2)+'\n');
