import {readFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'

export function receive(p,docs){
    const get=k=>docs[p.sources[k].path]
    const check=(truth,message)=>{if(!truth)throw Error(message)}
    const equal=(x,y)=>JSON.stringify(x)===JSON.stringify(y)
    const [mf,idx,a,b]=['manifest','index','a60','a30'].map(get)
    const out=Object.entries(p.sources).filter(([k])=>k!=='manifest')
    for(const [key,row] of out){
        const path=row.path.split('/output/').pop(), source=mf.outputs[path]
        check(row.sha256===source.sha256 && row.bytes===source.bytes,'Original '+key)
    }
    check(mf.solver_step==='success' && Number(mf.run_id)===p.source_archive.run && mf.source_sha===p.source_archive.head &&
        idx.a30.sha256===p.sources.a30.sha256 && idx.a60.sha256===p.sources.a60.sha256 &&
        a.actual_archive.archive_sha256===idx.a60.archive_sha256 && idx.a30.archive_sha256===b.archive_sha256,'Signed archives')
    check(a.fixed_section_dimension===3736 && a.physical_coordinates===3745 && a.degree===60 &&
        a.status==='two_source_local_fold_candidates' && a.original_seventh_G3_prefix.completed===192 &&
        a.original_seventh_G3_prefix.total===328 && a.critical_h_mm==null && a.converged_critical_h_mm===null &&
        a.side_validation_complete===false && a.displacement_space_convergence_verified===false,
        'Different retained 60 degree section or branch')
    let previous=a.starting_checkpoint
    const history=[]
    for(const [i,row] of a.trials.entries()){
        const k='trial'+(i+1),state=get(k)
        check(p.sources[k].sha256===row.sha256 && p.sources[k].bytes===row.bytes && row.parent===previous &&
            state.parent[0]===previous && row.x===state.x_sha256 && row.state===state.npz_sha256 &&
            row.order===state.order && row.source_index===state.source && row.h_mm===state.h_mm &&
            row.C_mm===state.C_mm && row.source_blocks===state.source_blocks &&
            state.source_blocks===(state.order===3?328:556),'Original chronological 60 degree section')
        history.push({order:row.order,state:row.state,parent:row.parent,source_index:row.source_index,h_mm:row.h_mm,C_mm:row.C_mm})
        previous=row.state
    }
    const centers=a.centers
    check(equal(centers.G5,get('trial'+history.length)) && equal(centers.G3,get('trial'+(history.length-1))) &&
        centers.G3.order===3 && centers.G5.order===5 && centers.G5.parent[0]===centers.G3.npz_sha256 &&
        [centers.G3,centers.G5].every(s=>s.minimum_fixed_section_resolved && s.physical_rank.fold_rank_resolved &&
        s.physical_rank.transverse_dr_dh && s.physical_rank.transverse_dk_dC && s.h_mm===a.local_fold_h_mm) &&
        a.local_source_linear_h_envelope_mm[0]<=centers.G5.h_mm && a.local_source_linear_h_envelope_mm[1]>=centers.G5.h_mm,
        'Actual local two-source fold')
    const roles={}
    for(const [name,binding] of Object.entries(b.source_records)){
        const node=get(name)
        check(p.sources[name].sha256===binding.sha256,'Original 30 degree source')
        roles[name]={}
        for(const [member,state] of Object.entries(node.latest_states)){
            const tag=member.split('/')[2],key='points/'+name+'/'+tag+'/states/blocks/full_section/index.json'
            const cur=node.source_cursors[key]
            check(cur && cur.member===key && cur.total===(tag==='G3'?328:556) && cur.completed<=cur.total &&
                state.member==='points/'+name+'/'+tag+'/states/'+state.checkpoint_sha256+'.npz','Actual chronological material checkpoint')
            roles[name][tag]={state:state.checkpoint_sha256,field:state.x_sha256,C_mm:state.C_mm,
                parent:state.parent.state_sha256,index:cur.sha256,coverage:[cur.completed,cur.total],status:state.status}
        }
    }
    const mid=b.interior.at(-1),br=b.branches.minimum,first=br.steps[0],unc=roles['minimum-M11-02']
    check(b.physical===5628 && b.fixed_C_S===5620 && b.natural_reference.reference_h_mm===.05 &&
        b.h_mm===.00365 && b.accepted_pair===null && b.critical_h_mm===null && br.root===null &&
        mid.parent===b.original_M9_middle && mid.force_sign===-1 && mid.G5_state===roles.same_middle_M11.G5.state &&
        br.common_middle===mid.G5_state && first.parent===br.common_middle && first.accepted &&
        first.state===roles['minimum-M11-01'].G5.state && first.force_interval_N[0]>0 &&
        unc.G3.parent===first.state && unc.G5.parent===unc.G3.state && unc.G5.field===unc.G3.field &&
        equal(unc.G3.coverage,[328,328]) && equal(unc.G5.coverage,[62,556]),'Actual K81/M11 bracketing and material cursor')
    return {reader:p.source_archive,
        a60:{angle_deg:60,K:65,M:9,fixed_CS:a.fixed_section_dimension,physical:a.physical_coordinates,
            original_affine_chord:a.fixed_chord_coordinate,fixed_chord_scope:a.coordinate_scope,
            h_mm:a.local_fold_h_mm,C_mm:centers.G5.C_mm,local_linear_source_h_interval_mm:a.local_source_linear_h_envelope_mm,
            by_rule:centers,source_h_relative_difference:a.source_h_relative_difference,source_C_relative_difference:a.source_C_relative_difference,
            source_h_within_2pct:a.source_h_pass_2pct,source_g3_g5_same_h_C:a.source_G3_G5_at_same_h_C,
            tracked_source_history:history,both_neighboring_walls_confirmed:a.side_validation_complete,
            neighboring_displacement_space_h_converged:a.displacement_space_convergence_verified,
            converged_critical_h_mm:a.converged_critical_h_mm,original_signed_source:a.actual_archive},
        a30:{angle_deg:30,K:81,M:11,h_mm:b.h_mm,physical:b.physical,fixed_CS:b.fixed_C_S,natural_reference:b.natural_reference,
            original_M9_parent:b.original_M9_middle,common_M11_middle_G5:mid.G5_state,measured_negative_common_section:mid,
            first_accepted_minimum_side_section:first,minimum_reaction_bracket_C_mm:[mid.C_mm,first.C_mm],actual_archived_material_sources:roles,
            minimum_second_G5_remaining:unc.G5.coverage[1]-unc.G5.coverage[0],saddle_trace_in_this_archive:null,
            actual_minimum_root:br.root,accepted_pair:b.accepted_pair,converged_critical_h_mm:b.critical_h_mm,original_archive:b.archive_sha256},
        additional_equilibria:0,additional_material_integrals:0}
}
if(process.argv[1] && import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
    const base=resolve(process.argv[2]??'.')
    const p=JSON.parse(readFileSync(resolve(base,'parameters/a60_M9_first_two_source_fold_and_a30_M11_measured_connected_sections_4f20805d.json')))
    const docs={}
    for(const s of Object.values(p.sources)){
        let raw
        try{raw=readFileSync(resolve(base,s.path));if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256)throw Error(s.path)}catch{raw=execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000})}
        if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error(s.path)
        docs[s.path]=JSON.parse(raw)
    }
    process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n')
}
