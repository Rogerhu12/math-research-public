import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';

export function receive(p,read,sha) {
    const g=p.return_parent;
    const [run,attempt,id]=g.producer.split('/');
    const prefix='results/runs/'+run+'/extension-'+attempt+'-'+id+'/';
    const checked=(path,hash)=>{
        const text=read(path);
        if(sha(text)!==hash)throw Error('Different signed content '+path);
        return JSON.parse(text);
    };
    const ok=(statement,message)=>{if(!statement)throw Error(message)};
    const m=checked(prefix+'run.json',g.manifest_sha256);
    const member=(name,hash)=>{ok(m.outputs[name].sha256===hash,'Wrong signed member '+name);return checked(prefix+'output/'+name,hash);};
    ok(m.source_sha===g.source_sha&&m.script_sha256===g.script_sha256&&m.case===id&&m.solver_step==='success','Wrong producer');
    const ss=member('phase_summary.json',g.summary_sha256);
    const original=member('actual_180_to_A.json',g.actual180_to_A_sha256);
    const raw=[];
    let last=p.signed_180;
    for(const [i,r] of ss.states.entries()){
        const doc=member(r.point,r.sha256);
        const x=r.field.x_sha256;
        ok(doc.field.x_sha256===x&&doc.field.npz_sha256===r.field.npz_sha256&&
            m.outputs[r.field.member].npy_raw_payload_sha256['x.npy']===x&&
            m.outputs[r.field.member].sha256===r.field.npz_sha256&&r.degree===175-i*5&&doc.degree===r.degree&&
            r.incoming.x_sha256===last.x_sha256&&doc.incoming.x_sha256===last.x_sha256&&
            doc.signed_start.x_sha256===p.signed_180.x_sha256,'Wrong return shape, predecessor or original turning point');
        for(const l of ['G3','G5']){
            const ptr=doc[l+'_force'];const member=m.outputs[ptr.member];
            ok(member.sha256===ptr.npz_sha256&&member.npy_raw_payload_sha256['g.npy']===ptr.g_payload_sha256,'Wrong original gradient member');
            const o=doc[l];
            ok(o.stationarity_pass&&o.projected_inf<=2e-5&&o.old_L1_reference_projected_inf<=2e-5&&
                o.constraint_pose_pass&&o.registration_min_eigen_mm2>0&&o.min_area_ratio>0,'Unqualified original source state');
        }
        const c=doc.source_quadrature;
        ok(doc.source_qualified&&c.energy_force_amplitude_2pct&&c.membrane_and_cross_surface_peak_2pct&&
            Object.values(c.each_physical_face_2pct).every(x=>x===true)&&r.stationary_prefix&&r.relative_observables_prefix,
            'Wrong source coverage');
        const hi=doc.G5;
        raw.push({degree:r.degree,C_mm:hi.C_mm,S_mm:hi.S_mm,torque_Nm:hi.torque_Nm,U_J:hi.total_J,Um_J:hi.membrane_J,
            Ub_J:hi.bending_J,mid_abs:hi.quadrature_mid_abs,exterior_abs:hi.quadrature_exterior_abs,
            interior_abs:hi.quadrature_interior_abs,maximum_surface_abs:hi.maximum_surface_abs,
            registered_vs_outgoing_mm:r.registered_same_angle_distance_mm,
            registered_vs_incoming_mm:doc.G5_displacements.versus_incoming.registered_RMS_mm,
            G3_full_inf:doc.G3.projected_inf,G3_retained_inf:doc.G3.old_L1_reference_projected_inf,
            G5_full_inf:hi.projected_inf,G5_retained_inf:hi.old_L1_reference_projected_inf,
            radial_reaction_N:hi.boundary_reaction_N,x_sha256:x,parent_x_sha256:last.x_sha256,source_document_sha256:r.sha256});
        last=r.field;
    }
    ok(raw.length===9&&ss.source_stationary_through_135&&ss.relative_source_observables_through_135&&
        last.x_sha256===g.field.x_sha256&&original.physical_180.x_sha256===p.signed_180.x_sha256&&
        !original.analytic_start_replacement,'Wrong end or reset of the history');
    const columns=Object.keys(raw[0]);
    const csv=[columns.join(','),...raw.map(r=>columns.map(k=>r[k]??'').join(','))].join('\n')+'\n';
    const max=k=>Math.max(...raw.map(r=>r[k]));
    return {csv,json:JSON.stringify({actual_source:g,actual_180:p.signed_180,actual_135:g.field,
        signed_true_history_degrees:[180,...raw.map(r=>r.degree)],material:{shell:'H150',h_mm:.6,original_grid:[48,128],K:57,M:5,local_space:'L2',dimension:2985},original_180_vs_A:original,
        accepted_source_stationarity_states:raw.length,accepted_source_observable_states:raw.length,
        maxima:Object.fromEntries(['registered_vs_outgoing_mm','G3_full_inf','G5_full_inf','G3_retained_inf','G5_retained_inf'].map(k=>[k,max(k)])),
        final_measured_135:raw.at(-1),compiled_G5_csv_sha256:sha(csv),archives_reopened_in_this_summary:false,
        return_below_135_verified:false,all_deformed_tangents_or_displacement_or_angle_steps_qualified:false},null,2)+'\n'};
}

if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
    const [plan,base,out]=process.argv.slice(2);
    const p=JSON.parse(readFileSync(plan,'utf8'));
    const {csv,json}=receive(p,n=>readFileSync(join(base,n),'utf8'),s=>createHash('sha256').update(s).digest('hex'));
    mkdirSync(out,{recursive:true});
    for(const [ext,data] of [['json',json],['csv',csv]])writeFileSync(join(out,'free_shell_H060_L2_actual_return_180_to135_4f20805d.'+ext),data);
}
