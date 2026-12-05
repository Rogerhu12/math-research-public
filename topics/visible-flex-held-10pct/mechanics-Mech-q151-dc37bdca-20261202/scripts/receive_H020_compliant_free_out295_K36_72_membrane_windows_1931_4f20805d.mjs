import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
function receive(r,q,docs){
    const require=(ok,msg)=>{if(!ok)throw new Error(msg)};
    const s=docs['pressure_summary.json'],t=docs['field/terminal.json'],p=docs['field/progress.json'],v=docs['same_state.json'],e=docs['field/spectrum.json'];
    require(r.run_id===q.run&&r.case===q.case&&r.source_sha===q.source&&r.script_sha256===q.producer&&r.solver_step==='success'&&s.stage===t.stage&&t.stage==='complete','Different source or stopping point');
    require(s.anchor.h_mm===.2&&s.anchor.theta_deg===295&&s.anchor.index===59&&s.anchor.direction==='increasing'&&s.anchor.endpoint_sha256===t.origin.endpoint_sha256&&s.frame.physical===1935&&s.frame.allowed_shell===1929&&s.frame.spring_coordinates===2&&s.frame.patches.length===4,'Different source field or coordinates');
    const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
    require(same(p.model_contract,s.frame)&&same(s.final,t.final)&&same(t.final,p.observed)&&same(s.frame,p.model_contract)&&t.full_allowed===1931&&t.endpoint_sha256===p.state_sha256&&s.endpoint_sha256===p.state_sha256,'Different equilibrium record');
    const ar=r.outputs['field/'+t.endpoint];
    require(ar.sha256===t.endpoint_sha256&&ar.npy_raw_payload_sha256['x.npy']===s.final.x_sha256&&ar.npy_raw_payload_sha256['d.npy']===s.final.d_sha256&&t.final.proper_pose&&t.final.projected_inf<=2e-5&&t.final.constraint_residual<1e-7,'Different material equilibrium or controls');
    for(const [key,x] of Object.entries(t.gradient_arrays)){
        const a=r.outputs['field/'+x.path];require(a.sha256===x.npz_sha256&&a.npy_raw_payload_sha256['values.npy']===x.raw_sha256,'Different derivative '+key);
    }
    require(v.old_shell_gradient_reused&&v.added_shell_gradient_recomputed&&v.new_work.length===72&&v.original_residual_inf<2e-5&&Math.max(...v.new_work.map(Math.abs))===s.added_residual,'Different added virtual works');
    const eig=e.spectrum.sorted_eigenvalues;
    require(eig.length===1931&&eig.every((x,i)=>Number.isFinite(x)&&(!i||x>=eig[i-1]))&&e.spectrum.dimension===1931&&eig[0]===t.spectrum_head.active_side_lowest&&t.spectrum_sha256===r.outputs['field/spectrum.json'].sha256&&s.terminal_sha256===r.outputs['field/terminal.json'].sha256&&same(e.owner,[s.final.x_sha256,s.final.d_sha256,t.operator]),'Different spectrum');
    const source_axes={};
    for(const name of ['g3t512','g5t256']){
        const a=t.source_axes[name],f=a.actual,b=r.outputs['field/independent/'+name+'/'+a.shell_gradient.path];
        require(f.source_rule===name&&f.x_sha256===t.final.x_sha256&&f.d_sha256===t.final.d_sha256&&b.sha256===a.shell_gradient.npz_sha256&&b.npy_raw_payload_sha256['values.npy']===a.shell_gradient.raw_sha256&&a.stationary===(f.projected_inf<=2e-5&&f.proper_pose&&f.constraint_residual<1e-7),'Different independent source');
        source_axes[name]={stationary:a.stationary,residual_inf:f.projected_inf,shell_J:f.shell_J,gradient:a.shell_gradient.raw_sha256};
    }
    require(t.face.grid.join(',')==='48,512'&&s.material_locations.x_sha256===s.final.x_sha256&&t.finger_vectors.checked&&t.finger_vectors.actual.x_sha256===s.final.x_sha256,'Different face coordinates or fingertip forces');
    const L=s.material_locations; const peaks={};for(const [label,rows] of Object.entries(L.controlling))peaks[label]=rows.map(name=>({quantity:name,...L.signed_principal_extrema[name]}));
    return {source:q,field:{h_mm:.2,theta_deg:295,native_index:59,direction:'increasing',gap:'compliant',lower:'free',shell_coordinates:1935,allowed_shell:1929,spring_coordinates:2,nested_patches:s.frame.patches,old_x:s.anchor.x_sha256,x:s.final.x_sha256,d:s.final.d_sha256,endpoint:s.endpoint_sha256},
        embedded_field:{old_residual_inf:v.original_residual_inf,added_72_inf_Nmm:s.added_residual,finite_difference:v.central_shell_action.central_shell_action_Nmm,common_native_metric:s.common_native_metric,natural_metric_scope:v.natural_metric.scope},
        primary:s.final,adjacent_sources:source_axes,current_spectrum:{...t.spectrum_head,effective_classification:t.effective_classification,full_sorted_values_sha256:t.spectrum_sha256},
        forces:t.finger_vectors.actual,registered_face_grid:t.face.grid,space_change_on_same_face_grid:s.same_48_by_512,held_changes:s.held_quantities,
        face_grid_agreement:Object.fromEntries(['radial','angular'].map(k=>[k,{passes:s.face_axes[k].passes,failed:s.face_axes[k].failed}])),controlling_material_locations:peaks};
}
const [base, registration, destination] = process.argv.slice(2);
const q=JSON.parse(readFileSync(registration));
function read(path,length,hash){
    const data=readFileSync(path);
    if(data.length!==length||createHash('sha256').update(data).digest('hex')!==hash)throw Error(path);
    return JSON.parse(data);
}
const root=join(base,q.directory),run=read(join(root,'run.json'),q.manifest_bytes,q.manifest_sha256);
const docs=Object.fromEntries(Object.entries(q.members).map(([name,m])=>{
    if(run.outputs[name].sha256!==m.sha256)throw Error(name);
    return [name,read(join(root,'output',name),m.bytes,m.sha256)];
}));
writeFileSync(destination,JSON.stringify(receive(run,q,docs),null,2)+'\n');
