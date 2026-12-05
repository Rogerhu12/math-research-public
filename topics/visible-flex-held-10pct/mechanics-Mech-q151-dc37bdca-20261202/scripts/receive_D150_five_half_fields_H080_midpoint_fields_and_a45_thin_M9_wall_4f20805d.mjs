import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
function receive(p,docs){
    const check=(value,message)=>{if(!value)throw new Error(message);};
    const hash=v=>typeof v==='string' && /^[a-f0-9]{64}$/.test(v);
    const measures=['total_J','membrane_J','bending_J','C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
    const tags=['G3','G5'];
    const verify=(key,sourceKey=key)=>{
        const manifest=docs[key+'_manifest'];
        const input=p.sources[sourceKey],archive=p.archives[key];
        const name=input.path.split('/output/')[1], entry=manifest.outputs[name];
        check(entry.bytes===input.bytes && entry.sha256===input.sha256 && Number(manifest.run_id)===archive.run_id &&
            manifest.source_sha===archive.head && manifest.solver_step==='success' && archive.archive_name.endsWith('-'+manifest.case),'Source registration '+sourceKey);
    };
    for(const key of ['diameter','height','wall'])verify(key);
    verify('height','height_embedded');
    function compare(table,second,first){
        let passed=0;
        const failed={},relative={};
        check(Object.keys(table).length===measures.length,'Incomplete response table');
        for(const key of measures){
            const row=table[key], abs=Math.abs(row.first-row.second),zero=row.second===0;
            const fraction=zero?null:abs/Math.abs(row.second);
            check(row.second===second[key] && (!first || row.first===first[key]) &&
                Number.isFinite(abs) && abs===row.abs_difference && row.relative_to_second===fraction &&
                row.zero_denominator===zero && (zero?row.passes_2pct===null:row.passes_2pct===(fraction<=.02)),'Response comparison '+key);
            relative[key]=fraction;
            if(row.passes_2pct)passed++; else failed[key]=row;
        }
        return {passed,compared:measures.length,relative_to_finer:relative,exceptions:failed};
    }
    const d=docs.diameter,h=docs.height,e=docs.height_embedded,w=docs.wall;
    check(d.source.case.startsWith('D150-') && d.source.archive_id===15944055450 && hash(d.source.archive_sha256) &&
        d.all_five_stationary && !d.finite_deformed_stability_assessed && !Object.keys(d.pending).length &&
        Object.keys(d.outputs).join(',')==='0,30,45,60,90','D150 source and five fields');
    const diameter={};
    for(const [angle,f] of Object.entries(d.outputs)){
        check(f.source_stationarity && f.target.degree===Number(angle) && f.target.target_mm===3.711266967102887 &&
              hash(f.original_document_sha256) && hash(f.parent.point_sha256),'D150 parent and half amplitude');
        const source={};
        for(const tag of tags){
            const s=f.source[tag],a=s.archive;
            check(a.field_sha256===f.field.x_sha256 && a.blocks===(tag==='G3'?328:556) && s.allowed &&
                  hash(a.joined_gradient_sha256) && hash(a.sha256),'D150 equilibrium read '+angle+' '+tag);
            source[tag]={x_sha256:a.field_sha256,force_sha256:a.joined_gradient_sha256,blocks:a.blocks,values:f.response_by_rule[tag],projected_inf:s.projections};
        }
        diameter[angle]={field:f.field,parent:f.parent,source,
            rule_comparison:compare(f.source_comparison,source.G5.values,source.G3.values),
            displacement_comparison:compare(f.material_comparison,source.G5.values)};
    }
    check(h.contract===e.contract && h.h_mm===.8 && e.h_mm===h.h_mm && h.measured_degrees.join(',')==='0,90' &&
          h.natural_chart.fixed_C_S.rank===36 && h.fixed_directions===3037 &&
          Number.isFinite(h.complete_natural_action_relative),'H080 own natural chart');
    const height={};
    for(const [angle,f] of Object.entries(h.responses)){
        check(f.degree===Number(angle) && f.h_mm===h.h_mm && f.physical_coefficients===3045 && f.measured_fixed_directions===3037 &&
            f.full_3037_source_stationarity && f.source_stationarity && f.original_field_reused && f.correction_iterations===0,
            'H080 fixed section and field');
        const field=docs.height_manifest.outputs['angles/'+angle+'/'+f.actual_field.member];
        check(field.sha256===f.actual_field.sha256 && field.npy_raw_payload_sha256['x.npy']===f.actual_field.x_sha256,'H080 accepted field');
        const source={};
        for(const tag of tags){
            const s=f.measured_sources[tag],work=s.current_force_provenance,shared=work.shared_sweep;
            check(s.archive.field_sha256===e.original_fields[angle] && s.all_three_stationarity_pass && s.qualified &&
                work.old_gradient===s.archive.joined_gradient_sha256 && h.source_fields[tag].sha256===shared.sha256 &&
                docs.height_manifest.outputs[shared.member].sha256===shared.sha256 && shared.block_count===(tag==='G3'?328:556),
                'H080 same-field material work');
            const values=Object.fromEntries(measures.map(k=>[k,s[k]]));
            source[tag]={values,retained_force_sha256:work.old_gradient,added_work_archive_sha256:shared.sha256,blocks:shared.block_count,
                projected_inf:s.projected_inf,retained_projected_inf:s.legacy_L2_retained_projected_inf,canonical_projected_inf:s.canonical_fixed_projected_inf};
        }
        height[angle]={field:f.actual_field,embedded_parent:e.original_fields[angle],fixed_directions:f.measured_fixed_directions,
            correction_iterations:f.correction_iterations,source,rule_comparison:compare(f.between_two_integrations,source.G5.values,source.G3.values),
            displacement_comparison:compare(f.held_and_midpoint_comparison.G5,source.G5.values)};
    }
    const c=w.controls,parent=w.original_center,minimum=w.measured_minimum,lo=w.flanks.lower_C,hi=w.flanks.upper_C;
    check(w.status==='connected_negative_minimum_and_two_measured_positive_flanks' && c.degree===45 && c.physical_columns===3744 &&
        c.fixed_C_and_S_directions===3736 && c.ratio===.99 && c.h_mm===parent.h_mm*c.ratio &&
        w.field_registration.actual_parent===parent.state_sha256 && w.field_registration.original_natural_h_mm===.034 &&
        !w.displacement_space_qualified && !w.global_minimum_certified,'M9 thickness and original parent');
    check(lo.C_mm<minimum.C_mm && minimum.C_mm<hi.C_mm && minimum.measured_force_interval_N[1]<0 &&
        lo.measured_force_interval_N[0]>0 && hi.measured_force_interval_N[0]>0 &&
        lo.measured_slope_interval_N_per_mm[1]<0 && hi.measured_slope_interval_N_per_mm[0]>0,
        'Two positive flanks around the negative minimum');
    const sections={};
    for(const [name,record] of Object.entries({lower:lo,minimum:w.local_sections.at(-1),upper:hi})){
        check(record.h_mm===c.h_mm && (name!=='minimum' || record.C_mm===minimum.C_mm),'Same physical wall');
        for(const tag of tags){
            const q=record.by_rule[tag];
            check(q.source_blocks===(tag==='G3'?328:556) && q.fixed_section_positive && hash(q.source_index_sha256) &&
                hash(q.x_sha256) && q.state.endsWith(q.state_sha256+'.npz'),'Fixed-amplitude section');
        }
        for(const [key,row] of Object.entries(record.physical_response)){
            const a=record.by_rule.G3.source_observables[key],b=record.by_rule.G5.source_observables[key];
            check(row.G3===a && row.G5===b && row.absolute_difference===Math.abs(a-b) &&
                row.relative_to_G5===Math.abs(a-b)/Math.abs(b) && row.passes_2pct===(row.relative_to_G5<=.02),'Wall observable '+key);
        }
        sections[name]=record;
    }
    function counts(fields,table){const rows=Object.values(fields).map(f=>f[table]);return {passed:rows.reduce((a,v)=>a+v.passed,0),total:rows.reduce((a,v)=>a+v.compared,0)};}
    return {sources:p.sources,readback_archives:p.archives,
        D150:{h_mm:.6,diameter_mm:150,retained_and_joined_dimensions:[2985,3009],fixed_C_S_directions:3001,original_archive:d.source,
              rule_comparison:counts(diameter,'rule_comparison'),displacement_comparison:counts(diameter,'displacement_comparison'),by_degree:diameter,
              finite_deformed_stability_assessed:d.finite_deformed_stability_assessed},
        H080:{h_mm:h.h_mm,retained_and_joined_dimensions:[3009,3045],resolved_added_directions:h.natural_chart.fixed_C_S.rank,
              complete_natural_action_relative:h.complete_natural_action_relative,rule_comparison:counts(height,'rule_comparison'),
              displacement_comparison:counts(height,'displacement_comparison'),by_degree:height},
        a45_M9:{source:w.producer,controls:c,original_center:parent,status:w.status,minimum,sections,
                displacement_space_qualified:w.displacement_space_qualified,global_minimum_certified:w.global_minimum_certified}};
}
const base=process.argv[2] || '.';
const spec=JSON.parse(fs.readFileSync(path.join(base,'parameters/D150_five_half_fields_H080_midpoint_fields_and_a45_thin_M9_wall_4f20805d.json'),'utf8'));
const docs={};
for(const [key,src] of Object.entries(spec.sources)){
    const file=path.join(base,src.path);
    const bytes=fs.existsSync(file)?fs.readFileSync(file):execFileSync('git',['-C',base,'show',src.ref+':./'+src.path],{maxBuffer:100000});
    if(bytes.length!==src.bytes || createHash('sha256').update(bytes).digest('hex')!==src.sha256)throw Error('Changed input '+src.path);
    docs[key]=JSON.parse(bytes);
}
process.stdout.write(JSON.stringify(receive(spec,docs),null,2)+'\n');
