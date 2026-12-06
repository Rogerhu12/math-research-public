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

export function receive(p,read=readOriginal) {
    const docs=Object.fromEntries(Object.entries(p.inputs).map(([name,reference])=>[name,checked(reference,read)]));
    const {manifest,counts,path,baseline}=docs;
    const prior=baseline.cases.find(c=>c.thickness_mm===.8 && c.waist==='compliant' && c.lower_pole==='free_yaw');
    const source=path.physical_archive,n=path.accepted_count,first=prior.accepted_controls,last=path.last_accepted;
    const results=manifest.outputs;
    require(manifest.job.name===p.case && manifest.source_sha===p.reader_source &&
        results['accepted_controls_and_first_return.json'].sha256===p.inputs.counts.sha256 &&
        results['H080_soft_free_signed_path.json'].sha256===p.inputs.path.sha256 &&
        results['verified_held_sources.zip'].sha256===counts.compact_audit.sha256 &&
        results['verified_held_sources.zip'].bytes===counts.compact_audit.bytes,'Different compact path receipt');
    require(source.archive_sha256===p.original_archive.archive_sha256 && source.archive_id===p.original_archive.archive_id &&
        first===21 && path.previously_published_controls===first && path.old_published_last.index===first-1 &&
        path.old_published_last.endpoint===prior.current_endpoint && path.received_input_controls>=first &&
        path.received_input_controls<=n && n===counts.accepted && n<=145 && path.new_accepted_count===n-first &&
        n>=first && last.index===n-1 && last.endpoint===counts.endpoint &&
        (n===145)===path.first_return_reached && path.first_return_reached===counts.first_return &&
        path.new_equilibria===0 && path.new_source_integrations===0,'Different owned chronological extent');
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
    const item={thickness_mm:.8,waist:'compliant',lower_pole:'free_yaw',previous_count:first,accepted_count:n,
        previous_endpoint:prior.current_endpoint,archive_id:source.archive_id,sha256:source.archive_sha256,
        compact_source:p.inputs.path,physically_verified_parts:path.checked_original_parts,
        added_columns:columns,verified_added_controls:n-first,first_new_control:path.added_controls[0] || null,
        last_new_control:path.added_controls.at(-1) || null,sampled_extrema:path.interval_extrema,
        current_endpoint:last.endpoint,current_index:last.index,current_theta_deg:last.theta_deg,
        material_gradient:last.material_gradient,first_return_reached:path.first_return_reached,
        matched_out_and_return_angles:path.matched_out_and_return_angles,
        largest_same_control_differences:path.largest_same_control_differences,
        independently_measured_shape_indices:Object.keys(path.source_and_shape).map(Number),
        selected_controls:path.selected_controls,local_physical_observations:path.source_and_shape,observed_stops:path.observed_stops};
    const local=docs.independent_out270;
    require(local.history_index===54 && local.theta_deg===270 && local.h_mm===.8 &&
        local.waist==='compliant' && local.lower_pole==='free' && local.total_allowed===3011 &&
        local.source_rule==='g5t4096' && local.matched_grid[0]===48 && local.matched_grid[1]===512,
        'Different independently measured 270-degree grip');
    if(n>54) {
        const control=path.added_controls.find(r=>r[0]===54),obs=local.current_held_observables;
        require(control[1]===270,'Different outgoing 270-degree source');
        function difference(before,after,reportRelative=true) {
            const abs=Math.abs(before-after);
            return {chronological:before,local:after,absolute_difference:abs,
                relative_to_local:reportRelative && after!==0?abs/Math.abs(after):null};
        }
        const compare={};
        for(const [j,key] of [[0,'opening_0_N'],[1,'opening_1_N']])
            compare[key]=difference(control[3+j],obs.finger_N.current[j]);
        for(const [j,key,quantity] of [[5,'upper_Nm','upper_drive_torque_Nm'],[6,'lower_Nm','lower_drive_torque_Nm'],
                [7,'total_Nm','drive_torque_Nm'],[8,'amplitude_ratio','amplitude_ratio'],[9,'membrane_J','membrane_J'],
                [10,'bending_J','bending_J'],[11,'total_potential_J','total_potential_J']])
            compare[key]=difference(control[j],obs[quantity].current,!key.endsWith('_Nm'));
        const actual=path.source_and_shape['54'];
        require(actual && same(actual.face_grid,local.matched_grid) &&
            actual.shape.projected_amplitude_ratio===control[8], 'Different chronological 270-degree face or amplitude');
        const peaks={};
        for(const [j,face] of ['middle','exterior','interior'].entries()) {
            const key=face+'_max_abs_strain',axis=local.source_axes.g5t8192.observables[key];
            peaks[face]={source_quadrature:difference(control[12+j],axis.fine),
                local_G5_8192_source:axis.coarse,local_48_by_512_face:local.adjacent_displacement_space[key].current,
                on_matching_48_by_512_face:difference(actual.absolute_strains[face],local.adjacent_displacement_space[key].current),
                adjacent_local_displacement_space:local.adjacent_displacement_space[key]};
        }
        item.independent_outgoing_270={source:p.inputs.independent_out270,chronological_index:54,
            chronological_endpoint:endpoint(control[2]),local_endpoint_sha256:local.current_endpoint,
            chronological_dimensions:{shell:639,allowed_shell:633,springs:2,source:'g5t512'},
            local_dimensions:{shell:local.shell_size,allowed_shell:local.shell_allowed,springs:2,source:local.source_rule},
            quantities:compare,strain_peaks:peaks,
            comparison_scope:'The two stationary fields use different displacement spaces and source grids. Face-grid strains are reported separately. The local torques at this control are near zero. Their comparisons retain signed values and absolute differences.'};
    }
    return {compact_archive:p.archive,previously_published_controls:first,added_controls:n-first,cases:[item],
        new_equilibria:0,new_source_integrations:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
    const input=JSON.parse(readFileSync(process.argv[2] || 'parameters/contact_H080_soft_free_measured_chronological_path_extension_4f20805d.json','utf8'));
    process.stdout.write(encode(receive(input)));
}
