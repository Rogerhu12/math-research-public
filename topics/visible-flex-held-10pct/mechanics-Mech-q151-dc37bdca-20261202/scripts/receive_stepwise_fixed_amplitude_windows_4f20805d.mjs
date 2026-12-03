import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';

export function receive(p,read,sha) {
    const need=(v,why)=>{if(!v)throw Error(why)};
    const signed=(file,hash)=>{
        const text=read(file);
        need(sha(text)===hash,'Different input '+file);
        return JSON.parse(text);
    };
    const [run,attempt,job]=p.producer.split('/');
    const b='results/runs/'+run+'/extension-'+attempt+'-'+job+'/';
    const m=signed(b+'run.json',p.manifest_sha256);
    const out=(file,hash)=>{need(m.outputs[file].sha256===hash,'Wrong official member '+file);return signed(b+'output/'+file,hash)};
    const request=signed(p.physical_plan,p.physical_plan_sha256);
    const original=signed(request.original_anchor_plan,request.original_anchor_plan_sha256);
    need(m.source_sha===p.source_sha&&m.script_sha256===p.script_sha256&&m.case===job&&String(m.run_id)===run&&
        m.job.args[m.job.args.indexOf('--plan')+1]===p.physical_plan&&m.job.args[m.job.args.indexOf('--plan-sha')+1]===p.physical_plan_sha256,
        'Wrong curve production');
    const summary=out('path_summary.json',p.summary_sha256);
    const valueKeys=['C_mm','S_mm','C_reaction_N','torque_Nm','total_J','membrane_J','bending_J','quadrature_mid_abs',
        'quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs','B_registered_rms_mm'];
    const raw=[],routes=[];
    for(const name of request.case_labels){
        const c=original.cases.find(z=>z.case_label===name);
        need(c&&c.h_mm>0&&['H150','D150'].includes(c.size),'Undefined physical body');
        for(const degree of request.degrees){
            let parent=null,last=null,qualifiedThrough=request.indices[0]-1,quantityThrough=qualifiedThrough;
            let reachable=true,allQuantities=true;
            const first=request.indices[0];
            const parentName=name+'-a'+degree+'-i'+String(first-1).padStart(2,'0');
            const analytical=first===1&&degree===0;
            if(!analytical)parent=request.incoming[parentName].field.x_sha256;
            const values=[];
            for(const i of request.indices){
                const label=name+'-a'+degree+'-i'+String(i).padStart(2,'0');
                if(!summary.states[label]){reachable=false;allQuantities=false;continue}
                const item=summary.states[label],d=out(item.result,item.result_sha256),f=d.field;
                need(!last||d.index===last+1,'Disconnected control indices');
                const pred=d.actual_previous_parent.field;
                const member=m.outputs[f.member];
                need(d.contract===summary.contract&&d.h_mm===c.h_mm&&d.size===c.size&&d.scale===c.scale&&d.degree===degree&&
                    d.index===i&&d.n_coeff===2985&&d.label===label&&Number.isFinite(d.C0_mm)&&
                    Math.abs(d.control.target_mm-d.C0_mm*(24-i)/24)<=1e-11&&
                    item.field.x_sha256===f.x_sha256&&item.field.npz_sha256===f.npz_sha256&&member.sha256===f.npz_sha256&&
                    member.npy_raw_payload_sha256['x.npy']===f.x_sha256,'Different original control or field '+label);
                need((i===first&&analytical)?pred.analytic_undeformed_A===true&&pred.natural_energy_J===0:pred.x_sha256===parent,
                    'Wrong incoming physical state '+label);
                const gates=['G3','G5'].every(k=>d[k].stationarity_pass&&d[k].projected_inf<=2e-5&&
                    d[k].old_L1_reference_projected_inf<=2e-5&&d[k].constraint_pose_pass&&d[k].registration_min_eigen_mm2>0&&d[k].min_area_ratio>0);
                need(item.chain_source_qualified===d.chain_source_qualified&&d.chain_source_qualified===d.source_stationarity_both,
                    'Inconsistent qualified source status');
                if(d.chain_source_qualified)need(gates,'A claimed source equilibrium failed its complete or retained projection');
                const q=d.quadrature;
                const quantities=q.energy_force_amplitude_2pct&&q.membrane_and_cross_surface_peak_2pct&&
                    Object.values(q.each_physical_face_2pct).every(z=>z===true);
                need(item.rule_2pct===q.energy_force_amplitude_2pct&&item.mid_and_both_2pct===q.membrane_and_cross_surface_peak_2pct&&
                    Object.keys(q.each_physical_face_2pct).every(k=>q.each_physical_face_2pct[k]===item.each_surface_2pct[k]),
                    'A stage summary differs from the separate physical comparisons');
                reachable=reachable&&d.chain_source_qualified;
                allQuantities=allQuantities&&reachable&&quantities;
                if(reachable)qualifiedThrough=i;
                if(allQuantities)quantityThrough=i;
                for(const k of valueKeys)need(Number.isFinite(d.G5[k]),'Missing signed G5 observable '+k);
                values.push(d.G5.C_reaction_N);
                raw.push({size:c.size,h_mm:c.h_mm,scale:c.scale,degree,index:i,C_over_C0:d.G5.C_mm/d.C0_mm,
                    ...Object.fromEntries(valueKeys.map(k=>[k,d.G5[k]])),G3_full_inf:d.G3.projected_inf,G5_full_inf:d.G5.projected_inf,
                    G3_retained_inf:d.G3.old_L1_reference_projected_inf,G5_retained_inf:d.G5.old_L1_reference_projected_inf,
                    stationarity_both:d.chain_source_qualified,energy_force_amplitude_2pct:q.energy_force_amplitude_2pct,
                    mid_and_cross_face_2pct:q.membrane_and_cross_surface_peak_2pct,exterior_2pct:q.each_physical_face_2pct.quadrature_exterior_abs,
                    interior_2pct:q.each_physical_face_2pct.quadrature_interior_abs,G3_status:item.G3_status,x_sha256:f.x_sha256,
                    incoming_x_sha256:pred.x_sha256,source_sha256:item.result_sha256});
                last=i;parent=f.x_sha256;
            }
            routes.push({size:c.size,h_mm:c.h_mm,degree,first,states_seen:values.length,stationarity_prefix_last_index:qualifiedThrough,
                source_quantities_prefix_last_index:quantityThrough,last_received_x_sha256:last===null?null:parent,
                minimum_sampled_G5_C_reaction_N:values.length?Math.min(...values):null,maximum_sampled_G5_C_reaction_N:values.length?Math.max(...values):null});
        }
    }
    need(raw.length===Object.keys(summary.states).length,'Unexpected curve or thickness in the source table');
    const csv=raw.length?[Object.keys(raw[0]).join(','),...raw.map(r=>Object.values(r).map(x=>x??'').join(','))].join('\n')+'\n':'';
    const doc={source:p,requested:summary.requested,actual_states:raw.length,source_stationary:raw.filter(z=>z.stationarity_both).length,
        all_listed_G3_G5_comparisons_passed:raw.filter(z=>z.stationarity_both&&z.energy_force_amplitude_2pct&&z.mid_and_cross_face_2pct&&z.exterior_2pct&&z.interior_2pct).length,
        routes,actual_source_table_sha256:sha(csv),source_job_complete:summary.complete,displacement_or_complete_spectrum_verified:false,
        reopened_binary_fields:false};
    return {json:JSON.stringify(doc,null,2)+'\n',csv};
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
 const [input,base,out]=process.argv.slice(2),p=JSON.parse(readFileSync(input,'utf8'));
 const data=receive(p,n=>readFileSync(join(base,n),'utf8'),s=>createHash('sha256').update(s).digest('hex'));
 mkdirSync(out,{recursive:true});for(const [k,v] of Object.entries(data))writeFileSync(join(out,p.result_basename+'.'+k),v);
}
