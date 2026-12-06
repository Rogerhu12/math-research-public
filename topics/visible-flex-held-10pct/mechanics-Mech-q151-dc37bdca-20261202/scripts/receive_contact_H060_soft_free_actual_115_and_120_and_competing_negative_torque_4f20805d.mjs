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
    const docs=Object.fromEntries(Object.entries(p.inputs).map(([k,r])=>[k,checked(r,read)]));
    const {manifest,counts,prior,registration,window}=docs;
    const key='H060_soft_free',cfg=registration.cases[0];
    require(registration.cases.length===1 && cfg.key===key && manifest.job.name===p.case &&
        manifest.source_sha===p.reader_source && manifest.job.args.includes(p.inputs.registration.sha256) &&
        manifest.outputs['measured_grip_counts_and_stops.json'].sha256===p.inputs.counts.sha256 &&
        manifest.outputs['actual_110_115_120_response.json'].sha256===p.inputs.window.sha256 &&
        window.original_archive.archive_sha256===cfg.archive.archive_sha256 &&
        window.new_equilibria===0 && window.new_source_integrations===0,'Different signed interval reception');
    const previous=prior.cases.find(c=>c.thickness_mm===.6 && c.waist==='compliant' && c.lower_pole==='free_yaw');
    require(previous.accepted_controls===23 && same(window.prior_bound,previous),'Different 110-degree parent');
    const path=docs[key];
    const branch=ownedPath(cfg,path,counts[key],previous,manifest,p.inputs[key]);
    require(branch.accepted_count<=25 && window.received.length===branch.accepted_count-22,'Different bounded chronological range');
    const actual=window.received.map((r,j)=>{
        const i=22+j,obs=r.observation,old=j===0,values=old?null:path.added_controls[j-1];
        require(r.index===i && r.theta_deg===i*5 && digestPattern.test(r.step.sha256) &&
            obs.source_rule==='g5t512' && obs.proper_pose && obs.projected_inf<=2e-5 &&
            digestPattern.test(obs.x_sha256) && digestPattern.test(obs.d_sha256) && digestPattern.test(obs.operator_identity) &&
            (old || same(obs.finger_N,values.slice(3,5)) && values[5]===obs.upper_drive_torque_Nm &&
            values[6]===obs.lower_drive_torque_Nm && values[7]===obs.drive_torque_Nm && values[8]===obs.amplitude_ratio) &&
            obs.lower_drive_torque_Nm===0,'Different same-control engineering values');
        return {index:i,theta_deg:r.theta_deg,endpoint:old?previous.current_endpoint:endpoint(values[2]),
            step:r.step,selected_branch:r.signed_node,operator:obs.operator_identity,x:obs.x_sha256,d:obs.d_sha256,
            finger_N:obs.finger_N,upper_Nm:obs.upper_drive_torque_Nm,lower_Nm:obs.lower_drive_torque_Nm,
            total_Nm:obs.drive_torque_Nm,amplitude_ratio:obs.amplitude_ratio,C_mm:obs.projected_C_mm,S_mm:obs.projected_S_mm,
            membrane_J:obs.membrane_J,bending_J:obs.bending_J,total_potential_J:obs.total_potential_J,
            independent_sources_at_selected_control:path.source_and_shape?.[String(i)]??null,
            G5_quadrature_strain_extrema:obs.quadrature_strain_extrema,projected_inf:obs.projected_inf};
    });
    const oldPeak=previous.absolute_load_bounds.total_torque_Nm;
    const negative=actual.reduce((a,b)=>a.total_Nm<b.total_Nm?a:b);
    return {actual_reader_archive:p.archive,cases:[branch],actual_window:actual,
        previous_observed_absolute_torque_peak_Nm:oldPeak,window_minimum_signed_torque_Nm:negative.total_Nm,
        window_minimum_signed_torque_index:negative.index,window_minimum_signed_torque_theta_deg:negative.theta_deg,
        most_negative_window_value_exceeds_prior_absolute_torque_peak:Math.abs(Math.min(0,negative.total_Nm))>oldPeak.absolute_load,
        reached_target_120:branch.accepted_count===25,added_controls:branch.added,
        new_equilibria:0,new_source_integrations:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
