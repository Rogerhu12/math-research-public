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
    const entries=Object.fromEntries(Object.entries(p.inputs).map(([key,r])=>[key,checked(r,read)]));
    const {manifest,request,prior,field,terminal,progress}=entries;
    require(manifest.job.name===p.case && manifest.source_sha===p.archive.source_commit &&
        Number(manifest.run_id)===p.archive.run_id && manifest.job.args.includes(p.inputs.request.sha256) &&
        manifest.solver_step==='success' && field.source.plan===p.inputs.request.sha256 &&
        same(request.accepted,[p.inputs.prior.path,p.inputs.prior.sha256]) &&
        request.members['field/'+field.old_field]===field.source.accepted_field,
        'Different signed previous field or displacement-space request');
    for(const key of ['field','terminal','progress']){
        const ref=p.inputs[key],old=manifest.outputs[ref.path.split('/output/')[1]];
        require(old.sha256===ref.sha256 && old.bytes===ref.bytes,'Different numerical member '+key);
    }
    require(same(field.physical_dimensions,[3591,3603]) && same(field.allowed_dimensions,[3584,3596]) &&
        prior.study.control_deg===310 && prior.study.direction==='decreasing' && prior.study.fixture==='fixed/synchronous' &&
        field.source.x===prior.field && field.source.previous_operator===prior.realized_operator &&
        same(field.original_source,prior.realized_source) && same(field.old_face.envelope,prior.common_faces) &&
        field.source.source===progress.rule && progress.rule==='g5t2048' && same(field.old_face.grid,[96,512]) &&
        same(field.current_face.grid,field.old_face.grid) && field.source.added_windows.length===4 &&
        field.new_projected_work.length===12 && field.native_frame.common_native_metric &&
        ['A','W','H0'].every(k=>field.native_frame['original_'+k]===field.source['previous_'+k]),
        'Different measured comparison or augmented frame');
    require(field.stage==='adjacent displacement space measured' && terminal.stage==='real source field' &&
        terminal.full_allowed===3596 && terminal.origin.index===82 && terminal.origin.theta_deg===310 &&
        same(field.current,terminal.final) && same(field.current,progress.observed) &&
        field.operator===field.current.operator_identity && field.current.proper_pose &&
        field.current.projected_inf<=2e-5 && field.current.x_sha256===progress.x_sha256 &&
        field.current.d_sha256===progress.d_sha256 && same(field.current.finger_travel_mm,[0,0]) &&
        field.endpoint===terminal.endpoint_sha256 && field.endpoint===progress.state_sha256 &&
        progress.file===terminal.endpoint && manifest.outputs['peak_field/'+terminal.endpoint].sha256===field.endpoint &&
        field.material_field_moved,'Different final equilibrium or actual comparison point');
    for(const item of Object.values(terminal.gradient_arrays)){
        require(manifest.outputs['peak_field/'+item.path].sha256===item.npz_sha256 &&
                /^[a-f0-9]{64}$/.test(item.raw_sha256),'Different archived material gradient');
    }
    for(const [k,delta] of Object.entries(field.comparison)){
        const isFace=k.endsWith('_max_abs_strain');
        const a=isFace?field.old_face.envelope[k]:field.original_source[k];
        const b=isFace?field.current_face.envelope[k]:field.current[k];
        const each=Array.isArray(delta)?delta:[delta], before=Array.isArray(a)?a:[a], after=Array.isArray(b)?b:[b];
        require(each.length===before.length && each.length===after.length,'Different response rank');
        for(const [i,d] of each.entries()){
            require(d.parent===before[i] && d.current===after[i] && d.absolute_difference===Math.abs(before[i]-after[i]) &&
                (d.relative_to_current===null || (d.relative_to_current===d.absolute_difference/Math.abs(after[i]) &&
                 d.within_two_percent===(d.relative_to_current<=.02))), 'Different adjacent response for '+k);
        }
    }
    return {physical_archive:p.archive,fixture:[.8,'fixed','synchronous'],index:82,theta_deg:310,direction:'decreasing',
        parent_source:field.source,current_endpoint:{member:'peak_field/'+terminal.endpoint,sha256:field.endpoint,
        x:field.current.x_sha256,d:field.current.d_sha256,operator:field.operator},physical_dimensions:field.physical_dimensions,
        allowed_dimensions:field.allowed_dimensions,source:progress.rule,source_residual:field.current.projected_inf,
        material_field_moved:field.material_field_moved,new_projected_work:field.new_projected_work,
        original_face:field.old_face,current_face:field.current_face,original_source:field.original_source,
        current:field.current,adjacent:field.comparison,peak_coverage:field.peak_coverage,natural_frame:field.native_frame,
        archived_new_gradients:terminal.gradient_arrays,previous_field_source_replays:prior.all_source_replays,
        new_field_source_axes:terminal.source_axes,scope:field.source_and_face_scope,
        new_held_history_nodes:0,new_source_integrations:0,new_equilibria:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
