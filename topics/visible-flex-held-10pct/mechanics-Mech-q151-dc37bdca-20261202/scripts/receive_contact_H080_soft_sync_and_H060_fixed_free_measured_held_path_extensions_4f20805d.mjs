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



const cases=[
    ['H080_soft_sync','baseline_H8',.8,'compliant','synchronous',19],
    ['H060_fixed_free','baseline_H6',.6,'fixed','free_yaw',14]
];
const columns=['index','theta_deg','endpoint_sha256','opening_0_N','opening_1_N','upper_Nm','lower_Nm','total_Nm',
    'amplitude_ratio','membrane_J','bending_J','total_potential_J','middle_abs','exterior_abs','interior_abs'];
const endpoint=sha=>'path_objects/'+sha+'.npz';
const digestPattern=/^[0-9a-f]{64}$/;
const same=(left,right)=>JSON.stringify(left)===JSON.stringify(right);

export function receive(p,read=readOriginal) {
    const documents=Object.fromEntries(Object.entries(p.inputs).map(([k,v])=>[k,checked(v,read)]));
    const {manifest,counts}=documents;
    require(manifest.job.name===p.case && manifest.source_sha===p.reader_source &&
        manifest.outputs['first_return_counts_and_endpoints.json'].sha256===p.inputs.counts.sha256,'Different compact readback');
    const result=[];
    for(const [key,baseline,h,waist,lower,first] of cases) {
        const doc=documents[key],brief=counts[key],old=documents[baseline].accepted;
        const end=doc.last_accepted,n=doc.accepted_count,base=doc.old_published_last;
        require(manifest.outputs[key+'_signed_path.json'].sha256===p.inputs[key].sha256 &&
            doc.new_source_integrations===0 && doc.new_equilibria===0 &&
            n>=first && n<=145 && n===brief.accepted &&
            doc.first_return_reached===(n===145) && brief.first_return===doc.first_return_reached &&
            old.length===first && doc.previously_published_controls===first && base.index===first-1 &&
            ['index','endpoint','x','d'].every(k=>base[k]===old[first-1][k]) &&
            same(doc.added_columns,columns) && doc.added_controls.length===n-first &&
            doc.new_accepted_count===n-first && doc.checked_original_parts.length>0,'Different original path');
        let cursor=0;
        for(const part of doc.checked_original_parts) {
            require(part.first===cursor && part.stop>part.first && digestPattern.test(part.sha256),'Different verified chronological source part');
            cursor=part.stop;
        }
        require(cursor===n,'Incomplete original chronological source parts');
        for(const [j,r] of doc.added_controls.entries()) {
            const i=first+j;
            require(r.length===columns.length && r[0]===i && Math.abs(r[1]-5*Math.min(i,144-i))<1e-9 &&
                digestPattern.test(r[2]) && r.slice(3).every(Number.isFinite),'Different measured chronological response');
        }
        const last=doc.added_controls.at(-1);
        require(end.index===n-1 && end.endpoint===brief.endpoint && end.index===brief.index &&
            (last ? endpoint(last[2])===end.endpoint && last[3]===end.observed.finger_N[0] &&
                    last[4]===end.observed.finger_N[1] && last[7]===end.observed.drive_torque_Nm : base.endpoint===end.endpoint)
            && end.projected_inf<=2e-5 && digestPattern.test(end.material_gradient),'Different actual last equilibrium');
        const amounts=['finger1_N','finger2_N','upper_Nm','lower_Nm','total_Nm'];
        const oldLoads=old.map(r=>r.observed
            ? [...r.observed.finger_N,r.observed.upper_drive_torque_Nm,r.observed.lower_drive_torque_Nm,r.observed.drive_torque_Nm]
            : [...r.open_N,r.upper_Nm,r.lower_Nm,r.drive_Nm]);
        const loads=oldLoads.concat(doc.added_controls.map(r=>r.slice(3,8)));
        for(const [j,name] of amounts.entries()) {
            const m=doc.interval_extrema[name];
            const i=m.index;
            require(Number.isInteger(i) && i>=0 && i<n && Number.isFinite(m.signed),'Different sampled load extreme');
            const measured=loads.reduce((winner,row,idx)=>Math.abs(row[j])>Math.abs(loads[winner][j])?idx:winner,0);
            require(i===measured && m.signed===loads[i][j],'Different sampled maximum from the accepted chronology');
            if(i>=first) {
                const row=doc.added_controls[i-first];
                require(endpoint(row[2])===m.endpoint && row[3+j]===m.signed,'Different signed load at its sampled extreme');
            } else {
                require(old[i].endpoint===m.endpoint,'Different earlier extreme control');
            }
        }
        result.push({thickness_mm:h,waist,lower_pole:lower,previous_count:first,accepted_count:n,
            previous_endpoint:base.endpoint,archive_id:doc.physical_archive.archive_id,sha256:doc.physical_archive.archive_sha256,
            compact_source:p.inputs[key],physically_verified_parts:doc.checked_original_parts,
            added_columns:columns,added_controls:doc.added_controls,sampled_extrema:doc.interval_extrema,
            current_endpoint:end.endpoint,current_index:end.index,current_theta_deg:end.theta_deg,
            material_gradient:end.material_gradient,first_return_reached:doc.first_return_reached,
            matched_out_and_return_angles:doc.matched_out_and_return_angles,
            largest_same_control_differences:doc.largest_same_control_differences,
            independently_measured_shape_indices:Object.keys(doc.source_and_shape).map(Number),
            observed_stops:doc.observed_stops});
    }
    return {compact_archive:p.archive,previously_published_controls:33,added_controls:result.reduce((s,v)=>s+v.accepted_count-v.previous_count,0),
        cases:result,new_equilibria:0,new_source_integrations:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
    const input=JSON.parse(readFileSync(process.argv[2] || 'parameters/contact_H080_soft_sync_and_H060_fixed_free_measured_held_path_extensions_4f20805d.json','utf8'));
    process.stdout.write(encode(receive(input)));
}
