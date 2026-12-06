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



const same=(left,right)=>JSON.stringify(left)===JSON.stringify(right);
const hashed=x=>typeof x==='string' && /^[0-9a-f]{64}$/.test(x);

function scoring(pair,a,b,label) {
    const absolute=Math.abs(b-a);
    require(pair.parent===a && pair.current===b && pair.absolute_difference===absolute,'Different '+label);
    if(Math.max(Math.abs(a),Math.abs(b))<1e-12) {
        require(pair.relative_to_current===null && absolute<1e-12,'Different absolute zero comparison');
    } else {
        const relative=absolute/Math.abs(b);
        require(pair.relative_to_current===relative && pair.within_two_percent===(relative<=.02),'Different adjacent comparison '+label);
    }
}

export function receive(p,read=readOriginal) {
    const data=Object.fromEntries(Object.entries(p.inputs).map(([k,ref])=>[k,checked(ref,read)]));
    const {manifest:m,observed:d,terminal:t,progress:q,previous:before,physical:reg}=data;
    const member=(path,sha)=>{const r=m.outputs[path];require(r && r.sha256===sha && r.bytes>0,'Missing original '+path);return r;};
    require(m.run_id===String(p.archive.run_id) && m.source_sha===p.archive.source_commit &&
        m.solver_step==='success' && m.job.name===m.case && p.archive.archive_name.endsWith('-1-'+m.case) &&
        m.job.args.includes(p.inputs.physical.sha256) && reg.receipt[1]===p.inputs.previous.sha256,
        'Different original numerical registration');
    for(const [k,r] of Object.entries(p.inputs))if(r.member)member(r.member,r.sha256);
    require(same(d.physical_dimensions,[651,657]) && same(d.allowed_dimensions,[644,650]) &&
        same(before.current_response,d.original_response) && same(before.current_face,d.original_face) &&
        d.parent.endpoint===before.endpoint && d.parent.x===before.x_sha256 && d.parent.d===before.d_sha256 &&
        d.parent.operator===before.operator && same(d.parent,q.model_contract.parent) && d.parent.plan===p.inputs.physical.sha256 &&
        d.stage==='adjacent displacement space measured' && d.material_field_moved && d.original_response.x_sha256!==d.current.x_sha256,
        'Different original 644-direction parent or 650-direction field');
    require(t.origin.index===123 && Math.abs(t.origin.theta_deg-105)<1e-10 && t.origin.direction==='decreasing' &&
        same(t.origin,before.origin) && t.full_allowed===650 && t.stage==='real source field' &&
        d.endpoint===t.endpoint_sha256 && d.endpoint===q.state_sha256 && t.endpoint===q.file &&
        d.current.x_sha256===q.x_sha256 && d.current.d_sha256===q.d_sha256 && d.current.operator_identity===t.operator &&
        q.rule===d.source && d.source==='g5t512' && d.current.projected_inf<=2e-5 && d.current.proper_pose &&
        d.current.constraint_residual<1e-7 && same(t.final,d.current) && same(q.observed,d.current),
        'Different fixed-gap return field');
    member('peak_field/'+t.endpoint,d.endpoint);
    const dims={shell_gradient:657,contact_gradient:657,contact_travel_gradient:2,fixed_gap_travel:2,projected_total:650};
    for(const [k,size] of Object.entries(dims)){
        const r=t.gradient_arrays[k];member('peak_field/'+r.path,r.npz_sha256);
        require(hashed(r.raw_sha256) && same(r.shape,[size]),'Different source or contact force '+k);
    }
    const measured={};
    for(const [key,row] of Object.entries(d.comparison)){
        if(key==='finger_N'){
            for(let j=0;j<2;j++)scoring(row[j],d.original_response[key][j],d.current[key][j],'finger '+j);
        } else if(key.endsWith('_max_abs_strain')) {
            const name=key.split('_')[0],points=d.current_face.coordinates;
            const v=[points[name+'_min'],points[name+'_max']].sort((a,b)=>Math.abs(b.strain)-Math.abs(a.strain))[0];
            require(Math.abs(v.strain)===d.current_face.envelope[key],'Changed measured strain location');
            measured[name]=v;
            scoring(row,d.original_face.envelope[key],d.current_face.envelope[key],key);
        } else scoring(row,d.original_response[key],d.current[key],key);
    }
    require(same(d.original_face.grid,[48,512]) && same(d.original_face.grid,d.current_face.grid) &&
        same(d.sites.new_curvature_windows,d.parent.material_windows) && d.natural_frame.common_native_metric &&
        same(d.new_projected_work.length,6) && d.natural_frame.full_natural_HVP_relative.every(v=>v<1e-8),
        'Different face grid or material frame');
    const independent={};
    for(const role of ['current_g3t512','current_g5t256','parent_g3t512','parent_g5t256']){
        const [alias,rule]=role.split('_'),axis=data[role],x=alias==='parent'?d.original_response:d.current;
        const id=axis.key;
        require(id.x===x.x_sha256 && id.d===x.d_sha256 && id.operator===x.operator_identity && id.rule===rule &&
            axis.actual.source_rule===rule && axis.actual.x_sha256===id.x && axis.actual.d_sha256===id.d &&
            axis.actual.operator_identity===id.operator && typeof axis.stationary==='boolean' &&
            axis.stationary===(axis.actual.projected_inf<=2e-5 && axis.actual.proper_pose && axis.actual.constraint_residual<1e-7) &&
            hashed(axis.gradient) && hashed(axis.projected_force),'Different source or equilibrium on '+role);
        const file=p.inputs[role].member.replace(/\.json$/,'.npz');
        const array=m.outputs[file];require(array && hashed(array.sha256) && array.bytes>0,'Missing independent source arrays');
        const failed=[];let largest=0;
        function compare(part,label){
            if(Object.hasOwn(part,'absolute_difference')){
                scoring(part,part.parent,part.current,label);
                if(!part.within_two_percent && part.relative_to_current!==null)failed.push(label);
                if(part.relative_to_current!==null)largest=Math.max(largest,part.relative_to_current);
            }else for(const [k,v] of Object.entries(part))compare(v,label+'.'+k);
        }
        compare(axis.comparison,'source');
        independent[role]={identity:id,projected_inf:axis.actual.projected_inf,stationary:axis.stationary,
            maximum_observed_relative_difference:largest,failed_observable_comparisons:failed,
            force_N:axis.actual.finger_N,torques_Nm:[axis.actual.upper_drive_torque_Nm,axis.actual.lower_drive_torque_Nm,axis.actual.drive_torque_Nm],
            gradient:axis.gradient,projected_force:axis.projected_force,source_arrays:{member:file,...array}};
    }
    return {fixture:{thickness_mm:.4,waist:'fixed',lower_pole:'synchronous',control:'return',index:123,theta_deg:t.origin.theta_deg},
        archive:p.archive,previous_field:p.inputs.previous,physical_dimensions:d.physical_dimensions,allowed_dimensions:d.allowed_dimensions,
        endpoint:d.endpoint,x_sha256:q.x_sha256,d_sha256:q.d_sha256,operator:t.operator,physical_frame:q.model_contract,
        source:d.source,current_response:d.current,material_field_moved:d.material_field_moved,source_arrays:t.gradient_arrays,
        face_grid:d.current_face.grid,source_of_faces:d.source_and_face_scope,
        adjacent:d.comparison,peak_locations:measured,all_current_face_extrema:d.current_face.coordinates,
        new_principal_curvature_sites:d.sites.signed_sites,new_material_direction_work:d.new_projected_work,
        independent_sources:independent,current_fingers:d.current_fingers,current_family_fit:d.current_family_fit,
        maximum_native_position_change_mm:d.maximum_native_position_change_mm,new_source_integrations:0,new_equilibria:0,new_held_history_nodes:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
