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



const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);

function compareOriginal(row, a, b) {
    require(row.parent===a && row.current===b && row.absolute_difference===Math.abs(b-a),
            'Different adjacent displacement comparison');
    if(row.relative_to_current!==null) {
        require(row.relative_to_current===Math.abs((b-a)/b) &&
                row.within_two_percent===(row.relative_to_current<=0.02),'Different two-percent decision');
    }
}

export function receive(p,read=readOriginal) {
    const data=Object.fromEntries(Object.entries(p.inputs).map(([k,v])=>[k,checked(v,read)]));
    const {manifest:m,report:r,previous:v,terminal:t}=data;
    require(m.run_id.toString()===p.archive.run_id.toString() && m.solver_step==='success' && m.attempt.toString()==='2' &&
        m.source_sha===p.archive.source_commit && m.job.name===m.case && m.job.args.includes(r.parent.plan) &&
        same(v.fixture,[.8,'fixed','free']) && v.index===10 && v.theta_deg===50,'Different archive or physical control');
    for (const [key,name] of Object.entries(p.names)) {
        const input=p.inputs[key],entry=m.outputs[name];
        require(entry.bytes===input.bytes && entry.sha256===input.sha256,'Different published numerical member '+name);
    }
    require(r.stage==='adjacent displacement space measured' && t.stage==='real source field' &&
        same(r.allowed_dimensions,[1866,1869]) && same(r.physical_dimensions,[1872,1875]) &&
        v.allowed_dimensions[1]===1866 && r.source==='g5t512' && r.material_field_moved &&
        r.parent.endpoint===v.current_endpoint.sha256 && r.parent.x===v.current_endpoint.x &&
        r.parent.d===v.current_endpoint.d && r.parent.operator===v.current_endpoint.operator &&
        same(r.original_response,v.source_values) && same(r.original_face.envelope,v.face_envelope) &&
        same(r.current,t.final) && r.endpoint===t.endpoint_sha256 && t.operator===r.current.operator_identity &&
        t.full_allowed===1869 && t.origin.index===10 && t.origin.theta_deg===50 &&
        r.current.projected_inf<=2e-5 && r.current.proper_pose && r.current.constraint_residual<1e-7 &&
        same(r.current_face.grid,[48,512]) && same(r.original_face.grid,[48,512]),'Different restored field');
    const file=m.outputs['peak_field/'+t.endpoint];
    require(file.sha256===r.endpoint && file.npy_raw_payload_sha256['x.npy']===r.current.x_sha256 &&
        file.npy_raw_payload_sha256['d.npy']===r.current.d_sha256,'Different terminal coefficients');
    for (const g of Object.values(t.gradient_arrays)) {
        const ar=m.outputs['peak_field/'+g.path];
        require(ar.sha256===g.npz_sha256 && ar.npy_raw_payload_sha256['values.npy']===g.raw_sha256,'Different source derivative');
    }
    const independent={};
    for (const [label,obs] of Object.entries({parent:r.original_response,current:r.current})) {
        independent[label]={};
        for(const rule of ['g3t512','g5t256']) {
            const key=label+'_'+rule,axis=data[key],own=axis.owner;
            require(own.x===obs.x_sha256 && own.d===obs.d_sha256 && own.operator===obs.operator_identity &&
                own.rule===rule && own.allowed===(label==='current'?1869:1866) && own.physical===own.allowed+6 &&
                axis.actual.x_sha256===own.x && axis.actual.d_sha256===own.d && axis.actual.source_rule===rule &&
                axis.stationary===(axis.actual.projected_inf<=2e-5 && axis.actual.proper_pose && axis.actual.constraint_residual<1e-7) &&
                m.outputs[p.names[key].replace('.json','.npz')].sha256===axis.npz_sha256,'Different independent field');
            if(label==='current')require(same(axis.actual,t.source_axes[rule].actual) &&
                axis.gradient===t.source_axes[rule].gradient,'Different terminal source');
            independent[label][rule]={source:p.inputs[key],owner:own,gradient:axis.gradient,projected:axis.projected,
                projected_inf:axis.actual.projected_inf,stationary:axis.stationary,
                total_potential_J:axis.actual.total_potential_J,source_peaks:Object.fromEntries(['middle','exterior','interior']
                    .map(side=>[side,axis.comparison[side+'_max_abs_strain']]))};
        }
    }
    for (const [name,row] of Object.entries(r.comparison)) {
        const face=name.endsWith('_abs_strain');
        const parent=face?r.original_face.envelope[name]:r.original_response[name];
        const current=face?r.current_face.envelope[name]:r.current[name];
        if(Array.isArray(row))row.forEach((item,i)=>compareOriginal(item,parent[i],current[i]));
        else compareOriginal(row,parent,current);
    }
    for (const side of ['middle','exterior','interior']) {
        const points=r.current_face.coordinates;
        require(Math.max(Math.abs(points[side+'_min'].strain),Math.abs(points[side+'_max'].strain))===
            r.current_face.envelope[side+'_max_abs_strain'],'Different face controlling point');
    }
    return {fixture:v.fixture,index:10,theta_deg:50,physical_archive:p.archive,previous_receipt:p.inputs.previous,
        shell_dimensions:r.physical_dimensions,allowed_dimensions:r.allowed_dimensions,source_rule:r.source,
        parent_endpoint:v.current_endpoint,current_endpoint:{member:'peak_field/'+t.endpoint,sha256:file.sha256,
        x:r.current.x_sha256,d:r.current.d_sha256,operator:t.operator},source_values:r.current,
        material_window:r.sites,additional_material_work:r.material_virtual_work,added_contact_work:r.contact_virtual_work,
        source_arrays:t.gradient_arrays,face_grid:r.current_face.grid,face_envelope:r.current_face.envelope,
        current_locations:r.current_face.coordinates,comparisons:r.comparison,independent_sources:independent,
        source_scope:r.source_and_face_scope,new_held_history_nodes:0,new_source_integrations:0,new_equilibria:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
