import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';

export function compare(config,read,sha) {
    const verify=(ok,why)=>{if(!ok)throw Error(why)};
    const sources=config.sources.map(s=>{
        const txt=read(s.path);
        verify(sha(txt)===s.sha256,'Changed common-wall receipt '+s.path);
        const a=JSON.parse(txt);
        verify(a.source.K===s.K&&a.source.degree===90&&a.source.kind==='common_thin_wall'&&
            a.real_pair_both_rules&&a.physical_h_mm===config.h_mm&&a.common_absolute_wall.barrier_source_2pct,
            'Different wall or unverified signed pair at K'+s.K);
        for(const rule of ['G3','G5']){
            const p=a.points,mode=(r,v)=>v.mode==='reaction_root'&&v.status==='solved'&&v.radial_type===r&&
                v.h_mm===config.h_mm&&v.all_fixed_coefficients===33*s.K+7&&v.fixed_section_lambda_min>1e-7;
            verify(mode('saddle',p.saddle[rule])&&mode('minimum',p.minimum[rule])&&
                 p.saddle[rule].C_mm<p.minimum[rule].C_mm&&p.saddle[rule].k_N_per_mm<0&&p.minimum[rule].k_N_per_mm>0,
                 'The two measured branches are unresolved');
        }
        return a;
    });
    verify(config.sources[0].K<config.sources[1].K,'Wrong ordering of displacement spaces');
    const obs=(lo,hi)=>{
        verify(Number.isFinite(lo)&&Number.isFinite(hi),'Nonfinite physical observation');
        const abs=Math.abs(hi-lo),rel=hi?abs/Math.abs(hi):null;
        return {coarse:lo,fine:hi,absolute_difference:abs,relative_to_abs_fine:rel,adjacent_2pct:rel===null?null:rel<=.02};
    };
    const result={};
    for(const rule of ['G3','G5']){
        const [a,b]=sources.map(v=>v.common_absolute_wall.levels[rule]);
        verify(a.prescribed_bending_J===b.prescribed_bending_J,'Different prescribed bending comparison');
        const roots={};
        for(const role of ['saddle','minimum']){
            const [x,y]=sources.map(v=>v.points[role][rule]);
            roots[role]={x_sha256:[x.x_sha256,y.x_sha256]};
            for(const key of ['C_mm','energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs']){
                roots[role][key]=obs(x[key],y[key]);
            }
            roots[role].maximum_both_faces=obs(Math.max(x.exterior_abs,x.interior_abs),Math.max(y.exterior_abs,y.interior_abs));
        }
        result[rule]={roots,barrier_J:obs(a.barrier_J,b.barrier_J),ratio_to_prescribed:obs(a.barrier_over_prescribed,b.barrier_over_prescribed),
            local_barrier_slope_J_per_mm:obs(a.stationary_barrier_slope_J_per_mm,b.stationary_barrier_slope_J_per_mm),
            local_ratio_slope_per_mm:obs(a.stationary_ratio_slope_per_mm,b.stationary_ratio_slope_per_mm)};
    }
    return JSON.stringify({angle_deg:90,h_mm:config.h_mm,angular_order:5,native_material_grid:[64,128],
        inputs:config.sources,comparisons:result,barrier_displacement_space_2pct_on_G5:result.G5.barrier_J.adjacent_2pct,
        thin_limit_established:false,independent_angular_order_established:false},null,2)+'\n';
}

if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
    const [base,config,out]=process.argv.slice(2);
    const json=compare(JSON.parse(readFileSync(config,'utf8')),p=>readFileSync(join(base,p),'utf8'),
        s=>createHash('sha256').update(s).digest('hex'));
    writeFileSync(out,json);
}
