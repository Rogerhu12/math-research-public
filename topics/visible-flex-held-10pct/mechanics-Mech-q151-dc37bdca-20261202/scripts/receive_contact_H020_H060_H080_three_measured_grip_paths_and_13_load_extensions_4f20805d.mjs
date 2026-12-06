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



const columns=['index','theta_deg','endpoint_sha256','opening_0_N','opening_1_N','upper_Nm','lower_Nm','total_Nm',
    'amplitude_ratio','membrane_J','bending_J','total_potential_J','middle_abs','exterior_abs','interior_abs'];
const endpoint=sha=>'path_objects/'+sha+'.npz';
const digestPattern=/^[0-9a-f]{64}$/;
const same=(left,right)=>JSON.stringify(left)===JSON.stringify(right);

function ownedPath(cfg,path,counts,prior,manifest,reference) {
    const source=path.physical_archive,n=path.accepted_count,first=prior.accepted_controls,last=path.last_accepted;
    const key=cfg.key;
    require(manifest.outputs[key+'_signed_path.json'].sha256===reference.sha256 &&
        manifest.outputs[key+'_checked_sources.zip'].sha256===counts.compact_audit.sha256 &&
        manifest.outputs[key+'_checked_sources.zip'].bytes===counts.compact_audit.bytes &&
        source.run_id===cfg.archive.run_id && source.job_id===cfg.archive.job_id &&
        source.archive_id===cfg.archive.archive_id && source.archive_bytes===cfg.archive.archive_bytes &&
        source.archive_sha256===cfg.archive.archive_sha256 && source.source_commit===cfg.archive.source_commit,
        'Different physical or compact archive for '+key);
    require(path.previously_published_controls===first && path.old_published_last.index===first-1 &&
        path.old_published_last.endpoint===prior.current_endpoint && path.received_input_controls>=first &&
        path.received_input_controls<=n && n===counts.accepted && n<=145 && path.new_accepted_count===n-first &&
        n>=first && last.index===n-1 && last.endpoint===counts.endpoint &&
        path.first_return_reached===(n===145 && last.theta_deg===0) && path.first_return_reached===counts.first_return &&
        path.new_equilibria===0 && path.new_source_integrations===0,
        'Different owned chronological extension for '+key);
    require(same(path.added_columns,columns) && path.added_controls.length===n-first &&
        digestPattern.test(path.original_pointer.sha256 ?? path.original_pointer) &&
        same(path.original_pointer,counts.chronological_pointer),'Different source pointer or engineering columns');
    let next=0;
    for(const part of path.checked_original_parts) {
        require(part.first===next && part.stop>next && digestPattern.test(part.sha256) && part.bytes>0,
            'Different source-part coverage');
        next=part.stop;
    }
    require(next===n,'Incomplete original source-part coverage');
    for(const [j,row] of path.added_controls.entries()) {
        const i=first+j;
        require(row.length===columns.length && row[0]===i && digestPattern.test(row[2]) &&
            row.slice(3).every(Number.isFinite) && Math.abs(row[1]-5*Math.min(i,144-i))<1e-9,
            'Different actual control or engineering response');
    }
    require(last.projected_inf<=2e-5 && digestPattern.test(last.material_gradient) &&
        counts.index===last.index && counts.theta_deg===last.theta_deg &&
        same(counts.opening,last.observed.finger_N) && counts.total_Nm===last.observed.drive_torque_Nm,
        'Different final accepted state or loads');
    if(n>first) {
        const row=path.added_controls.at(-1);
        require(endpoint(row[2])===last.endpoint && same(row.slice(3,5),last.observed.finger_N) &&
            row[5]===last.observed.upper_drive_torque_Nm && row[6]===last.observed.lower_drive_torque_Nm &&
            row[7]===last.observed.drive_torque_Nm,'Different final source control');
    }
    const keys=[['plus_open_N','finger1_N'],['minus_open_N','finger2_N'],['upper_torque_Nm','upper_Nm'],
        ['lower_torque_Nm','lower_Nm'],['total_torque_Nm','total_Nm']];
    for(const [j,[oldKey,key]] of keys.entries()) {
        const old=prior.absolute_load_bounds[oldKey];
        let index=old.first_index,signed=old.signed_first_value,member=old.first_endpoint;
        for(const row of path.added_controls) {
            if(Math.abs(row[3+j])>Math.abs(signed)) {
                index=row[0];signed=row[3+j];member=endpoint(row[2]);
            }
        }
        const actual=path.interval_extrema[key];
        require(actual.index===index && actual.signed===signed && actual.endpoint===member,
            'Different extremum from the old and new measured loads for '+key);
    }
    return {thickness_mm:prior.thickness_mm,waist:prior.waist,lower_pole:prior.lower_pole,
        previous_count:first,accepted_count:n,added:n-first,previous_endpoint:prior.current_endpoint,
        current_index:last.index,current_theta_deg:last.theta_deg,current_endpoint:last.endpoint,
        original_archive:source,checked_original_parts:path.checked_original_parts,compact_source:reference,
        verified_original_pointer:path.original_pointer,material_gradient:last.material_gradient,last_observed:last.observed,
        projected_inf:last.projected_inf,sampled_extrema:path.interval_extrema,first_return_reached:path.first_return_reached,
        matched_angles:path.matched_out_and_return_angles,largest_same_control_differences:path.largest_same_control_differences,
        selected_controls:path.selected_controls,original_source_at_selected_controls:path.source_and_shape,
        next_candidates:path.next_actual_candidates,observed_stops:path.observed_stops};
}

export function receive(p,read=readOriginal) {
    const entries=Object.fromEntries(Object.entries(p.inputs).map(([k,r])=>[k,checked(r,read)]));
    const {manifest,counts,prior,registration}=entries;
    require(manifest.job.name===p.case && manifest.source_sha===p.reader_source &&
        manifest.job.args.includes(p.inputs.registration.sha256) &&
        manifest.outputs['measured_grip_counts_and_stops.json'].sha256===p.inputs.counts.sha256 &&
        registration.cases.length===3 && Object.keys(counts).length===3,'Different three-case reception');
    const cases=[];
    for(const cfg of registration.cases) {
        const key=cfg.key; const grips={H060_soft_sync:[.6,'compliant','synchronous'],H080_fixed_free:[.8,'fixed','free_yaw'],H020_soft_sync:[.2,'compliant','synchronous']};
        const grip=grips[key],original=prior.cases.find(c=>grip && c.thickness_mm===grip[0] && c.waist===grip[1] && c.lower_pole===grip[2]);
        require(original,'Missing previously published source for '+key);
        const count=counts[key];
        if(count.status==='chronological_pointer_absent') {
            cases.push({thickness_mm:original.thickness_mm,waist:original.waist,lower_pole:original.lower_pole,
                previous_count:original.accepted_controls,accepted_count:original.accepted_controls,added:0,
                original_archive:cfg.archive,compact_audit:count.compact_audit,observed_stop:count});
            continue;
        }
        cases.push(ownedPath(cfg,entries[key],count,original,manifest,p.inputs[key]));
    }
    const diagnostics=entries.diagnostics;
    require(manifest.outputs['H020_soft_sync_original_search_diagnostics.json'].sha256===p.inputs.diagnostics.sha256,
        'Different original thin-wall search diagnostics');
    const spring=diagnostics['native65_fixed_shell_travel.json'].document;
    const profile=diagnostics['G5_material_reference_geometry_time.json'].document.reads;
    require(spring.index===13 && spring.theta_deg===65 && spring.initial.x===spring.after.x &&
        spring.additional_material_traversals===0 && profile.every(r=>r.physical_size===639 && r.h_mm===.2 &&
        r.reference_tiles===r.source_tiles && r.completed && r.source_rule.order===5 && r.source_rule.nt===512),
        'Different fixed-travel search or material timing');
    return {actual_reader_archive:p.archive,cases,added_controls:cases.reduce((n,c)=>n+c.added,0),
        thin_spring_travel:{source:p.inputs.diagnostics,elapsed_seconds:spring.elapsed_seconds,
            added_material_traversals:spring.additional_material_traversals,accepted_steps:spring.accepted_travel_steps,
            original_full_residual:spring.initial.projected_inf,current_full_residual:spring.after.projected_inf,
            initial_spring_gradient_N:spring.initial.travel_gradient_N,final_spring_gradient_N:spring.after.travel_gradient_N,
            measured_rule_calls:profile.map(r=>({x:r.x_sha256,source_seconds:r.full_source_seconds,
                natural_reference_seconds:r.reference_geometry_seconds,tiles:r.source_tiles}))},
        new_equilibria:0,new_source_integrations:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
