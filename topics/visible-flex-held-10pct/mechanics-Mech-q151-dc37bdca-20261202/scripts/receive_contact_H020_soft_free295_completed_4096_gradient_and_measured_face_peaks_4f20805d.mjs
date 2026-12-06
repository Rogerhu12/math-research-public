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
    if(existsSync(ref.path))return readFileSync(ref.path);
    return execFileSync('git',['show',ref.publication+':./'+ref.path],{maxBuffer:100000});
}


export function receive(p,read=readOriginal) {
    const {manifest,terminal:t,pointer,previous,stop}=Object.fromEntries(Object.entries(p.inputs).map(([k,v])=>[k,checked(v,read)]));
    const f=t.final,axes=t.source_axes;
    require(+manifest.run_id===p.archive.run_id && manifest.source_sha===p.archive.source_commit &&
        manifest.job.name===p.case && manifest.script_sha256===p.producer &&
        manifest.outputs['field/terminal.json'].sha256===p.inputs.terminal.sha256 &&
        manifest.outputs['field/progress.json'].sha256===p.inputs.pointer.sha256 &&
        manifest.outputs['failure_small.json'].sha256===p.inputs.stop.sha256 &&
        stop.type==='TimeoutError' && stop.traceback.includes('in spectrum'),'Different original producer or stopping point');
    require(t.stage==='accepted source, independent rules and peaks' && previous.endpoint===t.endpoint_sha256 &&
        t.endpoint_sha256===pointer.state_sha256 && pointer.file===t.endpoint && pointer.rule===f.source_rule &&
        encode(previous.source2048)===encode(f) && encode(pointer.observed)===encode(f) &&
        previous.operator===t.operator && t.operator===f.operator_identity &&
        manifest.outputs['field/'+pointer.file].sha256===t.endpoint_sha256 && t.full_allowed===1931 &&
        t.origin.index===59 && t.origin.theta_deg===295 && t.origin.h_mm===.2 &&
        Object.keys(axes).sort().join(',')==='g3t2048,g5t4096','Different accepted 2048 source or coefficients');
    const rules={};
    for(const [rule,v] of Object.entries(axes)) {
        const second=v.actual;
        require(second.source_rule===rule && second.operator_identity===t.operator && second.x_sha256===f.x_sha256 &&
            second.d_sha256===f.d_sha256 && second.proper_pose && second.constraint_residual<1e-7 &&
            v.shell_gradient.shape.join(',')==='1935' &&
            manifest.outputs['field/independent/'+rule+'/'+v.shell_gradient.path].sha256===v.shell_gradient.npz_sha256 &&
            v.stationary===(second.projected_inf<=2e-5),'Independent source does not describe this physical state');
        rules[rule]={stationary:v.stationary,actual:second,gradient:v.shell_gradient,differences:v.source_difference_at_final};
    }
    require(rules.g3t2048.stationary && !rules.g5t4096.stationary &&
        rules.g5t4096.actual.projected_inf===2.0588997147388704e-5 &&
        t.face.grid.join(',')==='48,512' && ['radial','angular'].every(k=>t.face[k].passes &&
            t.face[k].failed.length===0 && Object.keys(t.face[k].items).length===11),'Different 4096 residual or resolved face sampling');
    return {archive:p.archive,original_terminal:p.inputs.terminal,earlier_source:p.inputs.previous,
        origin:previous.origin,endpoint:t.endpoint_sha256,operator:t.operator,source2048:f,
        independent_sources:rules,stationarity_gate:2e-5,positive_excess:rules.g5t4096.actual.projected_inf-2e-5,
        corresponding_face_on_accepted_2048_field:t.face,original_source_forces:t.gradient_arrays,
        current_spectrum:{available:false,stop:stop.type,at:'current tangent',source:p.inputs.stop},
        new_equilibria:0,new_source_integrations:0,new_history_nodes:0};
}

if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
    const p=JSON.parse(readFileSync(process.argv[2] || 'parameters/contact_H020_soft_free295_completed_4096_gradient_and_measured_face_peaks_4f20805d.json','utf8'));
    process.stdout.write(encode(receive(p)));
}
