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
        added_controls:path.added_controls, last_source_step:last.source_step_sha256,
        next_candidates:path.next_actual_candidates,observed_stops:path.observed_stops};
}

export function receive(p,read=readOriginal) {
    const docs=Object.fromEntries(Object.entries(p.inputs).map(([key,ref])=>[key,checked(ref,read)]));
    const cases=[];
    require(docs.prior.accepted_case_control_pairs===572 && docs.prior.cases.length===16,'Different previous inventory');
    for (const reader of p.readers) {
        const i=reader.index,m=docs['manifest'+i],registration=p.inputs['registration'+i];
        require(m.case===reader.name && Number(m.run_id)===reader.run && m.source_sha===reader.source_commit
            && m.job.args.includes(registration.sha256),'Different numerical reader');
    }
    for(const [key,ref] of [['fixed_free_request','sub0'],['soft_sync_request','sub1']]) {
        require(docs.registration1[key][1]===p.inputs[ref].sha256,'Different 0.4-mm component registration');
    }
    for(const item of p.cases) {
        const {key,folder,fixture}=item,manifest=docs['manifest'+item.reader];
        const original=docs.prior.cases.find(c=>same([c.thickness_mm,c.waist,c.lower_pole],fixture));
        const cfg=docs[item.registration].cases.find(c=>c.key===key);
        const outputs=Object.fromEntries(Object.entries(manifest.outputs).filter(([n])=>n.startsWith(folder))
            .map(([n,v])=>[n.slice(folder.length),v]));
        require(outputs['measured_grip_counts_and_stops.json'].sha256===p.inputs[item.count].sha256 && cfg && original,
            'Different grip or count report');
        const path=docs[key],count=docs[item.count][key];
        const received=ownedPath(cfg,path,count,original,{outputs},p.inputs[key]);
        const extras=Object.values(path.next_actual_candidates);
        require(extras.every(c=>c.index===received.accepted_count && digestPattern.test(c.x_sha256) &&
                digestPattern.test(c.d_sha256) && digestPattern.test(c.operator_identity)),
                'Different unfinished next-control candidate');
        cases.push(received);
    }
    const path=docs.H040_soft_sync,extra=docs.observations;
    require(extra.original_archive.archive_sha256===path.physical_archive.archive_sha256 &&
        extra.new_equilibria===0 && extra.new_source_integrations===0 &&
        extra.received.length===path.added_controls.length+1 && extra.received[0].index===path.old_published_last.index,
        'Different 0.4-mm synchronous window');
    for(const [i,row] of path.added_controls.entries()) {
        const r=extra.received[i+1],v=r.observation;
        require(row[0]===r.index && Math.abs(row[1]-r.theta_deg)<1e-9 && same(row.slice(3,5),v.finger_N) &&
                same(row.slice(5,8),[v.upper_drive_torque_Nm,v.lower_drive_torque_Nm,v.drive_torque_Nm]) &&
                v.source_rule==='g5t512' && v.projected_inf<=2e-5 && digestPattern.test(r.step.sha256),
                'Different synchronous load at the accepted control');
    }
    const added=cases.reduce((n,c)=>n+c.added,0);
    return {reader_archives:p.readers,previous_inventory:p.inputs.prior,previous_accepted_controls:572,
        newly_received_controls:added,combined_accepted_controls:572+added,columns,cases,
        new_equilibria:0,new_source_integrations:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
