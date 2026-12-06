import {readFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'

export function receive(p,docs) {
    function check(ok,reason){if(!ok)throw Error(reason)}
    const get=k=>docs[p.sources[k].path]
    const side=get('thin'), archive=get('archive'), man=get('reader'), fold=get('fold').alpha45
    const thick=get('thick').cases.find(q=>q.degree===45 && q.M===11)
    const h=fold.local_fold_h_mm, c=side.controls
    const name=p.sources.thin.path.split('/output/').at(-1)
    check(man.solver_step==='success' && Number(man.run_id)===p.original_reader_archive.run_id &&
        man.outputs[name].sha256===p.sources.thin.sha256 && man.outputs[name].bytes===p.sources.thin.bytes &&
        man.job.args.includes(p.sources.archive.sha256) && archive.archive_sha256===side.producer.archive_sha256 &&
        archive.archive_bytes===side.producer.archive_bytes && archive.archive_id===side.producer.archive_id,
        'Changed original numerical readback')
    check(c.degree===45 && c.physical_columns===4524 && c.fixed_C_and_S_directions===4516 && c.h_mm===.99*h &&
        thick.test_wall_h_mm===1.01*h && thick.status==='positive_measured_local_minimum' &&
        thick.local_minimum.measured_force_interval_N[0]>0 && side.status==='negative_measured_local_minimum' &&
        side.original_center.state_sha256===fold.center.G5.state && side.original_center.h_mm===h &&
        side.incomplete.status==='time_budget', 'Different signed fold, thin wall, or thick wall')
    const minimum=side.local_sections.at(-1), lower=side.flanks.lower_C
    check(minimum.C_mm===side.measured_minimum.C_mm && minimum.measured_reaction_sign===-1 &&
        minimum.measured_force_interval_N[1]<0 && lower.C_mm<minimum.C_mm && lower.measured_force_interval_N[0]>0 &&
        lower.measured_slope_interval_N_per_mm[1]<0 && Object.keys(side.flanks).length===1,
        'Changed actual thin-wall reaction intervals')
    const out={}
    for(const [key,node] of Object.entries({minimum,lower_C:lower})){
        const states={}
        for(const tag of ['G3','G5']){
            const v=node.by_rule[tag], total=tag==='G3'?328:556
            check(v.fixed_section_positive && v.original_M11_F15_plus_24_source && v.source_blocks===total &&
                v.source_observables.min_area_ratio>0 && v.source_observables.gauge_inf<1e-8,
                'Different accepted source section')
            states[tag]={state:v.state_sha256,x:v.x_sha256,index:v.source_index_sha256,source_blocks:total,
                        k_N_per_mm:v.k_N_per_mm,relaxed_r_N:v.relaxed_force_N,fixed_lambda_min:v.minimum_fixed_eigenvalue,
                        section_g_inf:v.section_g_inf,dk_dC_N_per_mm2:v.dk_dC_N_per_mm2??null}
        }
        for(const [metric,m] of Object.entries(node.physical_response)){
            const a=node.by_rule.G3.source_observables[metric], b=node.by_rule.G5.source_observables[metric]
            const delta=Math.abs(b-a),rel=b?delta/Math.abs(b):null
            check(m.G3===a && m.G5===b && m.relative_to_G5===rel && m.absolute_difference===delta &&
                m.passes_2pct===(rel===null?delta===0:rel<=.02),'Different original engineering measure')
        }
        out[key]={C_mm:node.C_mm,force_interval_N:node.measured_force_interval_N,
                  slope_interval_N_per_mm:node.measured_slope_interval_N_per_mm,states,
                  source_G3_G5:node.physical_response}
    }
    const original=side.original_physical_cursors, folder='points/section-021/'
    const pointer=original[folder+'G3/progress.json'],idx=original[folder+'G3/states/blocks/full_section/index.json']
    check(pointer.order===3 && pointer.h_mm===c.h_mm && pointer.parent.state_sha256===minimum.by_rule.G5.state_sha256 &&
          pointer.status==='assembling_source_section' && pointer.C_mm>minimum.C_mm && idx.completed===230 &&
          idx.total===328 && !Object.keys(original).some(k=>k.startsWith(folder+'G5/')),
          'Different partial upper flank')
    return {schema:p.schema,sources:p.sources,original_reader_archive:p.original_reader_archive,
            degree:45,physical:4524,fixed_C_and_S:4516,finite_space_fold_h_mm:h,
            fold_C_mm:fold.center.G5.C_mm,
            adjacent_M9_M11_h:fold.adjacent_M9_M11_centers.G5.h_mm,
            adjacent_M9_M11_C:fold.adjacent_M9_M11_centers.G5.C_mm,
            thicker_wall:thick.local_minimum,thinner_wall:{h_mm:c.h_mm,...out,
              upper_C:{status:pointer.status,C_mm:pointer.C_mm,x:pointer.x_sha256,
                       checkpoint:pointer.checkpoint_sha256,parent:pointer.parent.state_sha256,
                       G3:idx,remaining_G3_blocks:idx.total-idx.completed,G5:null}},
            observed_side_reaction_signs:[side.measured_minimum.measured_reaction_sign,thick.local_minimum.measured_reaction_sign],
            thinner_wall_both_positive_flanks_observed:false}
}
if(process.argv[1] && import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
    const base=resolve(process.argv[2]??'.')
    const p=JSON.parse(readFileSync(resolve(base,'parameters/a45_M11_actual_neighboring_reaction_minima_and_lower_positive_flank_4f20805d.json')))
    const docs={}
    for(const s of Object.values(p.sources)){
        let raw
        try{raw=readFileSync(resolve(base,s.path))}catch{raw=execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000})}
        if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error(s.path)
        docs[s.path]=JSON.parse(raw)
    }
    process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n')
}
