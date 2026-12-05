import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
function receive(p, docs) {
    const {a30,a90,saddle,brackets,thin,thick,curve}=docs;
    function check(v,message){if(!v)throw new Error(message);}
    function equal(a,b){return JSON.stringify(a)===JSON.stringify(b);}
    for(const k of ['a30','a90']){
        const s=p.sources[k], m=docs[k+'_manifest'], member=m.outputs[s.path.split('/').pop()];
        check(m.source_recovery==='success' && m.solver_step==='success' && m.run_id==='47550075227' &&
            member.bytes===s.bytes && member.sha256===s.sha256,'Changed reader member '+k);
    }
    const w=a30.continued_minimum, b=a30.paired_barrier, wr=w.qualified_root, sr=saddle.qualified_root;
    check(w.role==='minimum' && saddle.role==='saddle' && w.degree===30 && w.h_mm===brackets.h_mm &&
        brackets.K===81 && brackets.M===9 && w.physical_dimension===4656 && w.fixed_section_dimension===4648 &&
        w.original_wall_receipt[1]===p.sources.brackets.sha256 && a30.accepted_saddle[1]===p.sources.saddle.sha256,
        'Different branch source');
    for(const [k,v] of Object.entries(b.common_parent))
        check(equal(v,w[k]) && equal(v,saddle[k]),'Different middle section '+k);
    check(wr.state_sha256===b.well_state && sr.state_sha256===b.saddle_state &&
        sr.C_mm<w.common_middle_C_mm && w.common_middle_C_mm<wr.C_mm &&
        sr.k_interval_N_per_mm[1]<0 && wr.k_interval_N_per_mm[0]>0,'Changed root states or radial inertia');
    const own=curve.find(x=>x.alpha_deg===30), family=curve.reduce((a,c)=>a.Ub_Nmm>c.Ub_Nmm?a:c);
    check(b.reference_h_mm===0.6 && family.alpha_deg===b.whole_family_reference_degree,'Changed bending reference');
    for(const [tag,n] of [['G3',328],['G5',556]]){
        const s=sr.by_rule[tag], t=wr.by_rule[tag], z=b.by_rule[tag];
        for(const v of [s,t])
            check(v.source_blocks===n && v.fixed_section_positive && v.fixed_section_dimensions===4648 &&
                v.h_mm===w.h_mm && v.status==='solved','Incomplete physical section '+tag);
        const av=s.source_observables,bv=t.source_observables;
        const du=av.energy_J-bv.energy_J, dm=av.membrane_J-bv.membrane_J, db=av.bending_J-bv.bending_J;
        check(equal(z.saddle,av) && equal(z.well,bv) && du===z.delta_U_J && dm===z.delta_Um_J &&
            db===z.delta_Ub_J && du>0 && s.k_N_per_mm===z.saddle_k_N_per_mm && t.k_N_per_mm===z.well_k_N_per_mm,
            'Changed saddle-to-minimum difference '+tag);
        for(const [key,ref] of [['same_angle',own],['whole_family',family]]){
            const scale=.001*((w.h_mm/b.reference_h_mm)**3)*ref.Ub_Nmm, x=z.normalized[key];
            check(Math.abs(scale-x.reference_J)<=2e-15*scale && x.R===du/x.reference_J &&
                x.dR_d_log_h===-2*dm/x.reference_J,'Changed reference or local derivative '+key);
        }
    }
    const c=a90.original_center,m=a90.negative_minimum,l=a90.lower_positive_flank,u=a90.upper_positive_flank;
    check(a90.earlier_accepted_readback[1]===p.sources.thin.sha256 && equal(c,thin.original_center) &&
        equal(c,thick.center) && equal(m,thin.measured_minimum) && equal(l,thin.flanks.lower_C) &&
        equal(a90.controls,thin.controls) && a90.controls.degree===90 && a90.controls.physical_columns===3744 &&
        a90.controls.fixed_C_and_S_directions===3736 && a90.controls.h_mm===c.h_mm*.99 &&
        thick.controls.h_mm===c.h_mm*1.01 && thick.controls.physical_columns===3744 &&
        thick.controls.fixed_C_and_S_directions===3736,'Different center or physical space');
    check([l,m,u].every(row=>row.h_mm===a90.controls.h_mm) && l.C_mm<m.C_mm && m.C_mm<u.C_mm &&
        l.measured_force_interval_N[0]>0 && m.measured_force_interval_N[1]<0 && u.measured_force_interval_N[0]>0 &&
        l.measured_slope_interval_N_per_mm[1]<0 && u.measured_slope_interval_N_per_mm[0]>0 &&
        thick.local_reaction_interval_N[0]>0 && a90.both_wings_positive_on_this_finite_wall,
        'The measured intervals do not resolve the local wall responses');
    for(const [tag,n] of [['G3',328],['G5',556]])
        check([l,u].every(v=>v.by_rule[tag].source_blocks===n && v.by_rule[tag].fixed_section_positive),
            'Incomplete thin-wall flank '+tag);
    function flank(v){return {C_mm:v.C_mm,r_N:v.measured_force_interval_N,k_N_per_mm:v.measured_slope_interval_N_per_mm};}
    const rel=Math.abs(b.by_rule.G3.delta_U_J-b.by_rule.G5.delta_U_J)/b.by_rule.G5.delta_U_J;
    return {inputs:p,a30:{K:brackets.K,M:brackets.M,saddle_request_contract:saddle.control_contract,
        minimum_request_contract:w.control_contract,connected_pair:b,barrier_G3_to_G5_relative:rel,
        barrier_G3_to_G5_pass_2pct:rel<=.02},
        a90:{K:65,M:9,added_material_directions:24,physical:3744,fixed_section:3736,center:c,
        thin_h_mm:m.h_mm,lower_flank:flank(l),local_minimum:m,upper_flank:flank(u),
        retained_partial:a90.physical_93_block_recovery,thick_h_mm:thick.controls.h_mm,
        thick_C_mm:thick.C_at_local_reaction_minimum_mm,thick_minimum_r_N:thick.local_reaction_interval_N,
        both_fractional_sides_measured:true,adjacent_displacement_space_pass:a90.displacement_space_qualified,
        scope:'The two thicknesses and their reaction intervals refer to the connected high-amplitude branch in the stated finite displacement space.'}};
}

const base=process.argv[2] || '.';
const spec=JSON.parse(fs.readFileSync(path.join(base,'parameters/a30_connected_pair_and_a90_both_neighbor_walls_4f20805d.json'),'utf8'));
const docs={};
for(const [key,src] of Object.entries(spec.sources)){
    const file=path.join(base,src.path);
    const bytes=fs.existsSync(file)?fs.readFileSync(file):execFileSync('git',['-C',base,'show',src.ref+':./'+src.path],{maxBuffer:100000});
    if(bytes.length!==src.bytes || createHash('sha256').update(bytes).digest('hex')!==src.sha256)throw Error('Changed input '+src.path);
    docs[key]=JSON.parse(bytes);
}
process.stdout.write(JSON.stringify(receive(spec,docs),null,2)+'\n');
