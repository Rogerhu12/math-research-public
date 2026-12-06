import {readFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'

export function receive(p,docs) {
    const get=k=>docs[p.sources[k].path]
    function require(ok,reason){if(!ok)throw Error(reason)}
    const pair=get('pair'), wall=get('side'), combined=get('read')
    require(combined.M13.archive_sha256===pair.archive_sha256 && combined.M11_thinner.archive_sha256===wall.producer.archive_sha256 &&
        combined.M11_thinner.status===wall.status && wall.status==='connected_negative_minimum_and_two_measured_positive_flanks',
        'Different original physical readback')
    const c=wall.controls, middle=wall.measured_minimum, negative=wall.local_sections.at(-1)
    const lower=wall.flanks.lower_C, upper=wall.flanks.upper_C
    require(c.degree===90 && c.physical_columns===4524 && c.fixed_C_and_S_directions===4516 &&
        c.ratio===.99 && c.h_mm===.99*wall.original_center.h_mm && negative.C_mm===middle.C_mm &&
        middle.measured_force_interval_N[1]<0 && lower.C_mm<middle.C_mm && upper.C_mm>middle.C_mm &&
        lower.measured_slope_interval_N_per_mm[1]<0 && upper.measured_slope_interval_N_per_mm[0]>0 &&
        lower.measured_force_interval_N[0]>0 && upper.measured_force_interval_N[0]>0,
        'Different signed sections around the measured reaction minimum')
    const measured={}
    for(const [name,node] of Object.entries({lower,minimum:negative,upper})){
        require(node.h_mm===c.h_mm,'Different neighboring thickness')
        const states={}
        for(const tag of ['G3','G5']){
            const m=node.by_rule[tag]
            require(m.source_blocks===(tag==='G3'?328:556) && m.fixed_section_positive &&
                m.original_M11_F15_plus_24_source && m.source_observables.min_area_ratio>0 &&
                m.source_observables.gauge_inf<1.e-8,'Different fixed-section source')
            states[tag]={state:m.state_sha256,x:m.x_sha256,index:m.source_index_sha256,k_N_per_mm:m.k_N_per_mm,
                relaxed_force_N:m.relaxed_force_N,section_g_inf:m.section_g_inf,
                minimum_fixed_eigenvalue:m.minimum_fixed_eigenvalue,dk_dC_N_per_mm2:m.dk_dC_N_per_mm2??null}
        }
        for(const [key,row] of Object.entries(node.physical_response)){
            const g3=node.by_rule.G3.source_observables[key], g5=node.by_rule.G5.source_observables[key]
            const diff=Math.abs(g3-g5), rel=g5?diff/Math.abs(g5):null
            require(row.G3===g3 && row.G5===g5 && row.relative_to_G5===rel && row.absolute_difference===diff &&
                row.passes_2pct===(rel===null?diff===0:rel<=.02),'Different quadrature comparison')
        }
        measured[name]={C_mm:node.C_mm,force_interval_N:node.measured_force_interval_N,
            slope_interval_N_per_mm:node.measured_slope_interval_N_per_mm,states,engineering:node.physical_response}
    }
    const interior=pair.interior.at(-1), well=pair.branches.minimum
    require(pair.h_mm===.00218 && pair.physical===5304 && pair.fixed_C_S===5296 && pair.accepted_pair===null &&
        pair.incomplete.status==='time_budget' && pair.critical_h_mm===null && interior.force_interval_N[1]<0 &&
        well.common_middle===interior.G5_state && !well.root && well.steps.length===2 &&
        well.steps[0].parent===interior.G5_state && well.steps[1].parent===well.steps[0].state &&
        well.steps.every(row=>row.accepted),'Different observed M13 path')
    const cursors={}
    for(const [name,binding] of Object.entries(pair.source_records)){
        const spec=p.sources[name], node=get(name)
        require(spec.path.endsWith('/'+binding.member) && spec.sha256===binding.sha256,'Different case source')
        const out={}
        for(const [path,idx] of Object.entries(node.source_cursors)){
            const tag=path.split('/')[2],pointer=node.latest_states['points/'+name+'/'+tag+'/progress.json']
            require(path===idx.member && idx.total===(tag==='G3'?328:556) && idx.completed>=0 &&
                idx.completed<=idx.total && pointer.h_mm===pair.h_mm && pointer.order===(tag==='G3'?3:5),
                'Different original section cursor or physical wall')
            out[tag]={state:pointer.checkpoint_sha256,x:pointer.x_sha256,source:idx.sha256,completed:idx.completed,
                total:idx.total,C_mm:pointer.C_mm,parent:pointer.parent.state_sha256,status:pointer.status}
        }
        cursors[name]=out
    }
    require(cursors.same_middle_M13.G5.state===interior.G5_state &&
        ['same_middle_M13','minimum-M13-01','minimum-M13-02'].every(k=>cursors[k].G3.completed===328 &&
            cursors[k].G5.completed===556 && cursors[k].G5.parent===cursors[k].G3.state) &&
        well.steps.every((v,i)=>cursors['minimum-M13-0'+(i+1)].G5.state===v.state) &&
        cursors['minimum-M13-03'].G3.parent===well.steps[0].state && cursors['minimum-M13-03'].G3.completed===226,
        'Different accepted section, unfinished source, or saved predecessor')
    return {schema:'q151-a90-local-thin-M11-side-and-original-M13-cursors-v1',sources:p,
        M11:{angle_deg:90,physical:4524,fixed_C_S:4516,local_fold_h_mm:wall.original_center.h_mm,
            wall_h_mm:c.h_mm,relative_wall:c.ratio,original_center:wall.original_center,
            minimum:middle,measured,lower_saddle_bracket_C_mm:[lower.C_mm,middle.C_mm],
            upper_minimum_bracket_C_mm:[middle.C_mm,upper.C_mm],global_minimum_certified:wall.global_minimum_certified},
        M13:{angle_deg:90,h_mm:pair.h_mm,natural_h_mm:pair.natural_reference.reference_h_mm,physical:5304,fixed_C_S:5296,
            original_archive:pair.archive_sha256,interior,minimum_steps:well.steps,cursors,
            accepted_pair:null,second_thickness_barrier:null,critical_h_mm:null}}
}

if(process.argv[1] && import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
    const base=resolve(process.argv[2]??'.')
    const p=JSON.parse(readFileSync(resolve(base,'parameters/a90_M11_thinner_wall_signed_flanks_and_M13_connected_sections_4f20805d.json')))
    const docs={}
    for(const s of Object.values(p.sources)){
        let raw
        try{raw=readFileSync(resolve(base,s.path))}catch{raw=execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000})}
        if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error(s.path)
        docs[s.path]=JSON.parse(raw)
    }
    process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n')
}
