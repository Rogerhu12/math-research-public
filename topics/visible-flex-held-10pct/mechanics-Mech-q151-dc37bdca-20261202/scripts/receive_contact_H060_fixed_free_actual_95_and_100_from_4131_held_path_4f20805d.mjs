import { createHash } from 'node:crypto';
import { existsSync, readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const require=(value,message)=>{if(!value)throw Error(message);};
const digest=body=>createHash('sha256').update(body).digest('hex');
const encode=doc=>JSON.stringify(doc)+'\n';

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



const validDigest = value => /^[0-9a-f]{64}$/.test(value);
const finite = Number.isFinite;

export function receive(p,read=readOriginal) {
    const data=Object.fromEntries(Object.entries(p.inputs).map(([key,ref])=>[key,checked(ref,read)]));
    const {manifest,header,reader,previous,worker_registration}=data;
    const rows=data.rows||[];
    const a=header.archive,arc=p.reader_archive,prior=previous.cases[0],old=prior.accepted.at(-1);
    require(manifest.solver_step==='success' && Number(manifest.run_id)===arc.run &&
        manifest.source_sha===arc.source && manifest.job.args.includes(p.inputs.reader.sha256) &&
        Object.entries(a).every(([k,v])=>reader.physical.archive[k]===v) &&
        reader.physical.registration[1]===p.inputs.worker_registration.sha256 &&
        worker_registration.measured_90_and_pending_95[1]===p.inputs.previous.sha256 &&
        worker_registration.through_index===header.through_index && header.through_index===24 &&
        prior.accepted_count===19 && old.index===18 && old.theta_deg===90 && old.endpoint===header.previous_endpoint &&
        prior.physical_model===header.physical_model && JSON.stringify(prior.coordinates)===JSON.stringify(header.coordinates) &&
        header.previously_published_controls===19 && header.window_restart.bytes>0 && validDigest(header.window_restart.sha256),
        'Different 95-degree parent, material space or signed reader');
    for(const key of ['header',...(p.inputs.rows?['rows']:[])]) {
        const ref=p.inputs[key],name=ref.path.split('/').at(-1),entry=manifest.outputs[name];
        require(entry.sha256===ref.sha256 && entry.bytes===ref.bytes,'Different restored member '+name);
    }
    const n=header.accepted_count;
    require(n>=19 && n<=25 && rows.length===header.added_count && n===19+rows.length &&
        header.new_equilibria===0 && header.new_source_integrations===0 && !header.first_return_reached &&
        header.completed_requested_window===(n===25) && header.newly_received_parts.length===(rows.length?1:0),
        'Different bounded window or number of new controls');
    if(rows.length) {
        const part=header.newly_received_parts[0];
        require(part.first===19 && part.stop===n && part.sha256===p.inputs.rows.sha256 &&
            part.bytes===p.inputs.rows.bytes,'Different accepted controls file');
    }
    let parent=old.endpoint;
    for(const [j,r] of rows.entries()) {
        require(r.index===19+j && r.theta_deg===5*r.index && r.source_predecessor===parent &&
            /^path_objects\/[0-9a-f]{64}\.npz$/.test(r.endpoint) &&
            ['x','d','operator','source_step_sha256','material_gradient'].every(key=>validDigest(r[key])) &&
            r.d===old.d && r.projected_inf<=2e-5 && [r.amplitude_ratio,r.membrane_J,r.bending_J,r.contact_J,
            r.total_potential_J,...Object.values(r.source_quadrature_peaks),...r.observed.finger_N,
            r.observed.upper_drive_torque_Nm,r.observed.lower_drive_torque_Nm,r.observed.drive_torque_Nm].every(finite),
            'Different chronological endpoint or 4131-coordinate gradient');
        parent=r.endpoint;
    }
    const last=rows.at(-1)||old;
    require(header.last_accepted.index===n-1 && header.last_accepted.endpoint===last.endpoint &&
        header.last_accepted.material_gradient===last.material_gradient,'Different terminal source');
    return {schema:p.schema,actual_reader_archive:arc,previous_receipt:p.inputs.previous,
        cases:[{thickness_mm:.6,waist:'fixed',lower_pole:'free_yaw',previous_count:19,accepted_count:n,
          previous_endpoint:old.endpoint,archive_id:a.archive_id,sha256:a.archive_sha256,archive_sha256:a.archive_sha256,
          original_archive:a,physical_model:header.physical_model,coordinates:header.coordinates,added:rows.length,
          accepted:rows,original_pointer:header.original_pointer,received_count:header.received_count,
          received_archive:header.received_archive,checked_original_parts:header.newly_received_parts,
          interval_extrema:header.interval_extrema,last_accepted:header.last_accepted,next_candidates:header.next_candidates,
          existing_search:header.existing_search,original_stops:header.original_stops,window_restart:header.window_restart,
          completed_requested_window:header.completed_requested_window,first_return_reached:false}],
        added_controls:rows.length,new_equilibria:0,new_source_integrations:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
