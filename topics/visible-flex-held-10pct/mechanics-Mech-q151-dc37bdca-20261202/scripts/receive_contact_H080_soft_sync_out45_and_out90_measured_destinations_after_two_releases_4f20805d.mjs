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
    if(existsSync(ref.path)){
        const body=readFileSync(ref.path);
        if(body.length===ref.bytes && digest(body)===ref.sha256)return body;
    }
    return execFileSync('git',['show',ref.publication+':./'+ref.path],{maxBuffer:100000});
}
function pick(a,names){return Object.fromEntries(names.map(k=>[k,a[k]]));}

export function receive(p,read=readOriginal){
    const manifest=checked(p.manifest,read), prefix=checked(p.held_prefix,read);
    require(String(p.archive.run)===manifest.run_id && manifest.source_sha===p.archive.source &&
        manifest.solver_step==='success' && prefix.physical_model.fixture==='H080-compliant-sync' &&
        prefix.physical_model.allowed_shell===632 && prefix.physical_model.spring_coordinates===2 &&
        prefix.accepted.length===19,'Different registered material or reader');
    const cases=[];
    for(const c of p.cases){
        function get(role){
            const ref=c[role], member=manifest.outputs[ref.member];
            require(member.bytes===ref.bytes && member.sha256===ref.sha256,'Different signed result '+role);
            return checked(ref,read);
        }
        const r=get('result'), h=prefix.accepted[r.index], o=r.held_observations;
        require(r.status==='original_release_records_read' && r.degree===c.degree && h.theta_deg===r.degree &&
            r.index*5===r.degree && Object.keys(r.original_stops).length===0 &&
            r.new_held_controls===0 && r.new_source_integrations===0 &&
            ['endpoint','source_predecessor','x','d'].every(k=>r.held[k]===h[k]) &&
            r.held.material_gradient===h.stored.shell_gradient_raw &&
            o.x_sha256===h.x && o.d_sha256===h.d && o.operator_identity===r.held.operator,
            'Different actual loaded predecessor');
        const releases={};
        for(const hand of ['waist','polar']){
            const q=get(hand), record=r.releases[hand], s=q.spectrum, contact=q.contact, shape=q.shape;
            require(q.complete && record.complete && q.stage===record.stage && q.stage==='complete' &&
                q.progress_sha256===record.progress_sha256 && record.result_sha256===c[hand].sha256 &&
                q.chosen==='from_loaded' && q.initial.x_sha256===h.x && q.initial.shell_J===o.shell_J &&
                q.initial_gradient_inf===q.initial.projected_inf && q.stationary && q.observed.proper_pose &&
                q.observed.x_sha256===q.fields.x && q.observed.extra_sha256===q.fields.extra &&
                q.observed.amplitude_ratio===shape.projected_amplitude_ratio &&
                s.stationary_projected_inf===q.observed.projected_inf && q.dimension===s.dimension &&
                q.dimension===(hand==='waist'?632:641) && q.counts.negative+q.counts.zero_band+q.counts.positive===q.dimension,
                'Different release end state or spectrum');
            const probes={};
            for(const [key,rule] of [['radial_probe','g3t512'],['angular_probe','g5t256']]){
                const a=q.source_axes[key];
                require(a.rule===rule && typeof a.stationary==='boolean','Different independent rule');
                probes[rule]=pick(a,['stationary','projected_inf']);
            }
            releases[hand]={chosen:q.chosen,state:q.state,fields:q.fields,original_progress:q.progress_sha256,
                full_gradient_at_release:q.initial_gradient_sha256,initial_residual:q.initial_gradient_inf,
                initial_potential_J:q.initial.total_potential_J,
                released_potential_J:q.observed.total_potential_J,stationary:q.stationary,
                projected_inf:q.observed.projected_inf,independent_sources:probes,material_shape:shape,
                laboratory_pose_and_contact:pick(contact,['pose_translation_mm','pose_rotation_rad','finger_N','finger_travel_mm','contact_J','finger_J']),
                active_material_nodes:s.current_boundary.active_material_nodes,faces:q.face_grid,
                face_envelope:pick(q.fine_faces,['middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain']),
                spectrum:{...pick(s,['dimension','classification','smallest','tolerance','shell_coordinates','finger_coordinates','pose_coordinates','inactive_contact_exact_block','mode_checks']),
                    counts:q.counts,original_eigenvalues_sha256:q.original_eigenvalues_sha256}};
        }
        cases.push({degree:r.degree,index:r.index,held_source:r.held,archive_id:r.archive_id,
            archive_sha256:r.archive_sha256,held_stability:r.held_stability,held:pick(o,['amplitude_ratio','C_over_C0','projected_C_mm','projected_S_mm','total_potential_J','projected_inf','finger_N','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm']),
            releases});
    }
    return {schema:'original-H080-soft-synchronous-held-and-released-states',
        reader_archive:p.archive,physical:{thickness_mm:.8,waist:'compliant',lower_pole:'synchronous',spring_coordinates:2},
        cases,new_held_controls:0,new_equilibria:0,new_source_integrations:0};
}

if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const plan=JSON.parse(readFileSync(process.argv[2] || 'parameters/contact_H080_soft_sync_out45_and_out90_measured_destinations_after_two_releases_4f20805d.json','utf8'));
    process.stdout.write(encode(receive(plan)));
}
