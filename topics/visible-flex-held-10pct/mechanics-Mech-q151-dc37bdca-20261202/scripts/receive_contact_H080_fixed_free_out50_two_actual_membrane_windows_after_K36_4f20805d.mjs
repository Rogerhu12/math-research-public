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



const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);

export function receive(p,read=readOriginal) {
    const src=Object.fromEntries(Object.entries(p.inputs).map(([key,ref])=>[key,checked(ref,read)]));
    const {manifest,prior,field,terminal,progress,equator}=src;
    const m=manifest.outputs;
    require(manifest.job.name===p.case && manifest.source_sha===p.archive.source_commit &&
        Number(manifest.run_id)===p.archive.run_id && manifest.job.args.includes(field.parent.plan),
        'Different held field producer');
    for(const key of ['field','terminal','progress','equator']){
        const file=p.inputs[key], member=file.path.split('/output/')[1];
        require(m[member].sha256===file.sha256 && m[member].bytes===file.bytes, 'Different archived '+key);
    }
    require(same(field.allowed_dimensions,[1857,1863]) && same(field.physical_dimensions,[1863,1869]) &&
        prior.degrees===50 && prior.direction==='increasing' && prior.shell_coordinates===1863 &&
        prior.allowed_with_fixed_fingers===1857 && prior.endpoint.sha256===field.parent.endpoint &&
        prior.endpoint.x===field.parent.x && prior.endpoint.d===field.parent.d &&
        prior.operator===field.parent.operator && same(prior.held,field.original_response) &&
        same(prior.face_envelope,field.original_face.envelope) && same(prior.face_locations,field.original_face.coordinates),
        'Different actual K36 field or face readback');
    require(terminal.stage==='real source field' && field.stage==='adjacent displacement space measured' &&
        field.source===progress.rule && progress.rule==='g5t512' && terminal.full_allowed===1863 &&
        terminal.origin.index===10 && terminal.origin.theta_deg===50 && same(terminal.final,progress.observed) &&
        same(terminal.final,field.current) && field.current.projected_inf<=2e-5 && field.current.proper_pose &&
        field.endpoint===terminal.endpoint_sha256 && progress.state_sha256===field.endpoint &&
        progress.file===terminal.endpoint && m['peak_field/'+terminal.endpoint].sha256===field.endpoint &&
        progress.x_sha256===field.current.x_sha256 && progress.d_sha256===field.current.d_sha256 &&
        field.material_field_moved && field.current.x_sha256!==prior.endpoint.x &&
        field.current.d_sha256===prior.endpoint.d && same(field.current.finger_travel_mm,[0,0]),
        'Different final source, fixed gaps or actual state');
    for(const a of Object.values(terminal.gradient_arrays)){
        require(m['peak_field/'+a.path].sha256===a.npz_sha256 && /^[a-f0-9]{64}$/.test(a.raw_sha256),
            'Different numerical gradient member');
    }
    require(equator.original_endpoint===prior.endpoint.sha256 && equator.x===prior.endpoint.x &&
        equator.operator===prior.operator && Object.values(equator.checks).every(Boolean) &&
        field.natural_frame.common_native_metric && ['A','W','H0'].every(k=>field.natural_frame['original_'+k]===field.parent[k]) &&
        field.new_projected_work.length===6 && field.sites.window_centers.length===2 &&
        same(field.original_face.grid,[48,512]) && same(field.current_face.grid,field.original_face.grid),
        'Different six directions, material rings or face grids');
    for(const [k,delta] of Object.entries(field.comparison)){
        const isFace=k.endsWith('_max_abs_strain');
        const a=isFace?field.original_face.envelope[k]:field.original_response[k];
        const b=isFace?field.current_face.envelope[k]:field.current[k];
        const each=Array.isArray(delta)?delta:[delta], before=Array.isArray(a)?a:[a], after=Array.isArray(b)?b:[b];
        require(each.length===before.length && each.length===after.length,'Different response rank');
        for(const [i,d] of each.entries()){
            require(d.parent===before[i] && d.current===after[i] && d.absolute_difference===Math.abs(before[i]-after[i]) &&
                (d.relative_to_current===null || (d.relative_to_current===d.absolute_difference/Math.abs(after[i]) &&
                 d.within_two_percent===(d.relative_to_current<=.02))), 'Different adjacent response for '+k);
        }
    }
    const out={physical_archive:p.archive,parent_endpoint:prior.endpoint,current_endpoint:{
        member:'peak_field/'+terminal.endpoint,sha256:field.endpoint,x:field.current.x_sha256,d:field.current.d_sha256,
        operator:field.current.operator_identity},fixture:[.8,'fixed','free'],index:10,theta_deg:50,
        shell_dimensions:field.physical_dimensions,allowed_dimensions:field.allowed_dimensions,
        source_rule:field.source,face_grid:field.current_face.grid,material_field_moved:field.material_field_moved,
        source_residual:field.current.projected_inf,previous_K32_to_K36_middle:prior.adjacent_common_surface.middle_max_abs_strain,
        old_locations:field.original_face.coordinates,current_locations:field.current_face.coordinates,window_sites:field.sites,
        comparisons:field.comparison,natural_frame:field.natural_frame,source_values:field.current,
        face_envelope:field.current_face.envelope,source_arrays:terminal.gradient_arrays,
        source_axes_on_current_field:terminal.source_axes,scope:field.source_and_face_scope,new_held_history_nodes:0,
        new_equilibria:0,new_source_integrations:0};
    return out;
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
