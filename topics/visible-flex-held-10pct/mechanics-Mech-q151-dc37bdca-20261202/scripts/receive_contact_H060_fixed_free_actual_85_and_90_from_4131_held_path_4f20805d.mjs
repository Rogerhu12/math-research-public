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



const validDigest = value => /^[0-9a-f]{64}$/.test(value);
const finite = Number.isFinite;

export function receive(p,read=readOriginal) {
    const {manifest,header,rows,reader,previous,bridge}=Object.fromEntries(
        Object.entries(p.inputs).map(([key,ref])=>[key,checked(ref,read)]));
    const archive=p.reader_archive;
    const prior=previous.cases.find(c=>c.thickness_mm===.6 && c.waist==='fixed' && c.lower_pole==='free_yaw');
    const members=manifest.outputs;
    require(archive.run===Number(manifest.run_id) && archive.source===manifest.source_sha &&
        manifest.solver_step==='success' && manifest.job.args.includes(p.inputs.reader.sha256),'Different reader run');
    for (const name of ['header','rows']) {
        const key=p.inputs[name].path.split('/').at(-1);
        require(members[key].sha256===p.inputs[name].sha256 && members[key].bytes===p.inputs[name].bytes,'Different original reader member '+key);
    }
    const first=header.previously_published_controls;
    const a=header.archive;
    require(reader.previous_inventory[1]===p.inputs.previous.sha256 && reader.previous_same_control[1]===p.inputs.bridge.sha256 &&
        previous.accepted_case_control_pairs===568 && first===17 && prior.accepted_controls===first &&
        prior.current_endpoint===bridge.chronological.endpoint && prior.current_endpoint===header.previous_endpoint &&
        Object.entries(a).every(([k,v])=>reader.physical.archive[k]===v),'Different previous branch or physical source');
    const model=header.coordinates;
    require(model.shell===4131 && model.allowed_shell===4125 && model.polar_gauge_rows===6 && model.equatorial_finger_travel===0 &&
        model.material_rule==='g5t512' && header.accepted_count===first+rows.length && header.added_count===rows.length &&
        header.new_equilibria===0 && header.new_source_integrations===0 && !header.first_return_reached,'Different held model or interval');
    const part=header.newly_received_parts[0];
    require(rows.length===2 && header.newly_received_parts.length===1 && part.first===first && part.stop===first+rows.length &&
        part.sha256===p.inputs.rows.sha256 && part.bytes===p.inputs.rows.bytes,'Different node shard');
    let parent=prior.current_endpoint;
    for (const [offset,r] of rows.entries()) {
        require(r.index===first+offset && r.theta_deg===5*r.index && r.source_predecessor===parent &&
            /^path_objects\/[0-9a-f]{64}\.npz$/.test(r.endpoint) &&
            ['x','d','operator','source_step_sha256','material_gradient'].every(k=>validDigest(r[k])) &&
            r.d===bridge.chronological.d && r.selected==='source_predecessor' && r.projected_inf<=2e-5 &&
            [r.amplitude_ratio,r.membrane_J,r.bending_J,r.contact_J,r.total_potential_J,...Object.values(r.source_quadrature_peaks),
             ...r.observed.finger_N,r.observed.upper_drive_torque_Nm,r.observed.lower_drive_torque_Nm,r.observed.drive_torque_Nm].every(finite),
            'Different accepted source or adjacent parent');
        parent=r.endpoint;
    }
    const last=rows.at(-1),pending=header.next_candidates['19/source_predecessor'];
    require(last.endpoint===header.last_accepted.endpoint && pending.index===19 && pending.seed_x===last.x && !pending.completed &&
        validDigest(pending.x_sha256) && validDigest(pending.actual_material.gradient_sha256) &&
        header.original_stops['failure_small.json'].diagnostic.type==='TimeoutError','Different final accepted node or pending state');
    return {schema:p.schema,actual_reader_archive:archive,previous_receipt:p.inputs.previous,
        cases:[{thickness_mm:.6,waist:'fixed',lower_pole:'free_yaw',previous_count:first,accepted_count:header.accepted_count,
            previous_endpoint:prior.current_endpoint,archive_id:a.archive_id,sha256:a.archive_sha256,archive_sha256:a.archive_sha256,
            original_archive:a,physical_model:header.physical_model,coordinates:model,added:rows.length,accepted:rows,
            original_pointer:header.original_pointer,received_archive:header.received_archive,received_count:header.received_count,
            checked_original_parts:header.newly_received_parts,interval_extrema:header.interval_extrema,next_candidates:header.next_candidates,
            original_stops:header.original_stops,existing_search:header.existing_search,first_return_reached:header.first_return_reached}],
        added_controls:rows.length,new_equilibria:0,new_source_integrations:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
