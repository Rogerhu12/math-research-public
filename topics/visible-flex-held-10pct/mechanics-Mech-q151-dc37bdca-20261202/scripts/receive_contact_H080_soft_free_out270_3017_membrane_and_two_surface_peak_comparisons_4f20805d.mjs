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



const hex=/^[0-9a-f]{64}$/;
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);

export function receive(p,read=readOriginal){
    const v=Object.fromEntries(Object.entries(p.inputs).map(([k,ref])=>[k,checked(ref,read)]));
    const {manifest:m,measurement:r,terminal:t,progress:s,prior:b}=v;
    require(m.job.script===p.producer && m.script_sha256===p.producer_sha256 && m.run_id===String(p.archive.run_id) &&
        m.source_sha===p.archive.source_commit && m.solver_step==='success' && m.source_recovery==='success' &&
        p.archive.archive_name.endsWith('-1-'+m.job.name) && m.job.args.includes(r.source.plan),
        'Different original solver or displacement registration');
    for (const k of ['measurement','terminal','progress']){
        const ref=p.inputs[k],path=ref.path.split('/output/').at(-1);
        require(m.outputs[path].bytes===ref.bytes && m.outputs[path].sha256===ref.sha256,'Different result '+path);
    }
    const g=r.source;
    require(b.history_index===54 && b.theta_deg===270 && b.h_mm===.8 && b.waist==='compliant' && b.lower_pole==='free' &&
        g.accepted_field===b.current_endpoint && g.x===b.x && g.d===b.d && g.previous_operator===b.live_operator &&
        g.source===b.source_rule && g.material_rule.kind==='source' && g.material_rule.nt===4096 &&
        g.material_rule.order===5 && r.native_frame.common_native_metric &&
        r.native_frame.original_W===g.previous_W && r.native_frame.original_A===g.previous_A &&
        r.native_frame.original_H0===g.previous_H0 && r.native_frame.full_natural_HVP_relative.length===2 &&
        r.native_frame.full_natural_HVP_relative.every(x=>x<2e-8) && r.source.new_windows.length===2 &&
        same(r.physical_dimensions,[3015,3021]) && same(r.allowed_dimensions,[3011,3017]) &&
        r.new_projected_work.length===6,'Different retained field or natural operator');
    for (const [k,val] of Object.entries(b.current_held_observables)) {
        require(same(val.current,r.original_source[k]),'Different retained observable '+k);
    }
    require(same(r.old_face.grid,b.matched_grid) && same(r.old_face.coordinates,b.current_extrema) &&
        same(r.current_face.grid,r.old_face.grid) && same(r.current_face.grid,[48,512]) &&
        r.material_field_moved && r.stage==='adjacent displacement space measured' &&
        t.full_allowed===3017 && t.origin.index===54 && t.stage==='real source field' &&
        t.operator===r.operator && r.operator===r.current.operator_identity && s.model_contract.source==='g5t4096' &&
        s.model_contract.parent.x===g.x && s.model_contract.parent.d===g.d &&
        ['A','W','H0'].every(k=>hex.test(s.model_contract[k])) && same(t.final,r.current) && same(s.observed,r.current) &&
        r.endpoint===t.endpoint_sha256 && r.endpoint===s.state_sha256 && t.endpoint===s.file &&
        r.current.x_sha256===s.x_sha256 && r.current.d_sha256===s.d_sha256 &&
        r.current.source_rule==='g5t4096' && r.current.projected_inf<=2e-5 &&
        r.current.proper_pose && r.current.constraint_residual<1e-7,'Different terminal field, source or face grid');
    const e=m.outputs['peak_field/'+s.file];
    require(e.sha256===r.endpoint && e.npy_raw_payload_sha256['x.npy']===s.x_sha256 &&
        e.npy_raw_payload_sha256['d.npy']===s.d_sha256,'Different selected physical displacement');
    const dims={shell_gradient:3021,contact_gradient:3021,contact_travel_gradient:2,spring_gradient:2,projected_total:3017};
    for(const [k,size] of Object.entries(dims)){
        const entry=t.gradient_arrays[k],f=m.outputs['peak_field/'+entry.path];
        require(same(entry.shape,[size]) && entry.npz_sha256===f.sha256 &&
            entry.raw_sha256===f.npy_raw_payload_sha256['values.npy'],'Different measured force '+k);
    }
    function compare(entry,parent,current){
        const abs=Math.abs(current-parent);
        require(Number.isFinite(parent) && Number.isFinite(current) && entry.parent===parent && entry.current===current &&
            entry.absolute_difference===abs,'Different observed physical change');
        if(entry.relative_to_current===null)require(Math.max(Math.abs(parent),Math.abs(current))<1e-12 &&
            entry.within_two_percent===null,'Different zero-reference change');
        else require(entry.relative_to_current===abs/Math.abs(current) && entry.within_two_percent===(entry.relative_to_current<=.02),
            'Different relative change or 2 percent decision');
    }
    for(const [k,c] of Object.entries(r.comparison)){
        if(k.endsWith('_max_abs_strain')){
            const label=k.split('_')[0];
            for(const f of [r.old_face,r.current_face])require(f.envelope[k]===Math.max(
                Math.abs(f.coordinates[label+'_min'].strain),Math.abs(f.coordinates[label+'_max'].strain)),
                'Different signed face extrema '+k);
            compare(c,r.old_face.envelope[k],r.current_face.envelope[k]);
        }else if(Array.isArray(c))c.forEach((item,j)=>compare(item,r.original_source[k][j],r.current[k][j]));
        else compare(c,r.original_source[k],r.current[k]);
    }
    return {fixture:{h_mm:.8,waist:'compliant',lower_pole:'free',history_index:54,theta_deg:270},
        physical_archive:p.archive,original_endpoint:g.accepted_field,endpoint:r.endpoint,x:s.x_sha256,d:s.d_sha256,
        original_operator:g.previous_operator,current_operator:r.operator,
        retained_matrices:{A:r.native_frame.original_A,W:r.native_frame.original_W,H0:r.native_frame.original_H0},
        current_matrices:{A:s.model_contract.A,W:s.model_contract.W,H0:s.model_contract.H0},
        physical_dimensions:r.physical_dimensions,allowed_dimensions:r.allowed_dimensions,real_material_windows:g.new_windows,
        source_rule:r.current.source_rule,reference_action_error:r.native_frame.full_natural_HVP_relative,
        initial_projected_work:r.new_projected_work,current_material_response:r.current,gradient_arrays:t.gradient_arrays,
        current_hand:t.hand,matched_face_grid:r.current_face.grid,current_surface_locations:r.current_face.coordinates,
        previous_surface_locations:r.old_face.coordinates,previous_2999_to_3011:b.adjacent_displacement_space,
        previous_independent_sources:Object.keys(b.source_axes),current_independent_sources:t.source_axes,
        adjacent_3011_to_3017:r.comparison,current_surface_envelope:r.current_face.envelope,
        new_history_nodes:0,new_equilibria:0,new_source_integrations:0};
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
    const p=JSON.parse(readFileSync(process.argv[2],'utf8'));
    process.stdout.write(encode(receive(p)));
}
