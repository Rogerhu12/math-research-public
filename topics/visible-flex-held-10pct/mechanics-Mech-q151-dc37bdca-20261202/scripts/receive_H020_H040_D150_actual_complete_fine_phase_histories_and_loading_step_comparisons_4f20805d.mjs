import {readFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'

export function receive(p,docs) {
    const get = name => docs[p.sources[name].path]
    function require(ok,reason) { if (!ok) throw Error(reason) }
    const hash = value => typeof value==='string' && /^[0-9a-f]{64}$/.test(value)
    const metrics=['C_mm','total_J','membrane_J','bending_J','torque_Nm','membrane_peak_abs',
        'exterior_peak_abs','interior_peak_abs','maximum_surface_abs']
    const close=(a,b)=>a===b || Number.isFinite(a) && Number.isFinite(b) &&
        Math.abs(a-b)<=1e-16+64*Number.EPSILON*Math.max(Math.abs(a),Math.abs(b))
    function parse(body,step) {
        const lines=body.trimEnd().split(/\r?\n/)
        const header=lines.shift().split(',')
        const turn=180/step
        require(lines.length===2*turn+1,'Incomplete path history')
        return lines.map((line,i)=>{
            const cells=line.split(',')
            require(cells.length===header.length,'Different phase CSV layout')
            const row=Object.fromEntries(header.map((key,j)=>[key,cells[j]]))
            for(const key of ['index','degree','C_over_C0',...metrics]) {
                require(row[key]!=='' && Number.isFinite(Number(row[key])),'Nonfinite '+key)
                row[key]=Number(row[key])
            }
            require(row.index===i && row.degree===(i<=turn?i:2*turn-i)*step &&
                row.leg===(i<=turn?'out':'return') && row.source_stationarity_both==='True' &&
                (i===0 ? !row.document : row.document==='points/cycle_'+String(i).padStart(3,'0')+'/point_result.json'
                 && hash(row.document_sha256)), 'Different imposed control, source qualification or field')
            return row
        })
    }
    function locations(rows,metric,mode) {
        const f=r=>mode==='max_abs'||mode==='min_abs'?Math.abs(r[metric]):r[metric]
        const val=(mode==='min'||mode==='min_abs'?Math.min:Math.max)(...rows.map(f))
        const at=rows.filter(r=>f(r)===val), spans=[]
        for(const r of at) {
            const last=spans.at(-1)
            if(last && last.leg===r.leg && last.last_index+1===r.index) {
                last.last_index=r.index;last.last_deg=r.degree
            } else spans.push({leg:r.leg,first_index:r.index,first_deg:r.degree,last_index:r.index,last_deg:r.degree})
        }
        return {value:val,signed_first_value:at[0][metric],tied_samples:at.length,locations:spans}
    }
    function work(rows) {
        let sum=0
        for(let j=1;j<rows.length;j++) {
            const a=rows[j-1],b=rows[j]
            sum+=.5*(a.torque_Nm+b.torque_Nm)*((b.degree-a.degree)*(Math.PI/180))
        }
        return sum
    }
    function comparison(first,second,kind,expected) {
        const counts={},over={},zero={},worst={}
        for(const metric of metrics) {
            const rec={compared:0,nonzero_reference:0,within_two_percent:0,over_two_percent:0,
                zero_reference:0,largest_absolute:0,largest_relative:null}
            const rejected=[],zeroCases=[]
            let maxDelta=null,maxRelative=null
            for(let j=0;j<first.length;j++) {
                const a=first[j],b=second[j]
                require(a.degree===b.degree && (kind==='step5_to_step2p5'?a.leg===b.leg:
                    a.leg==='out' && b.leg==='return'),'Different comparison controls')
                const old=a[metric],now=b[metric],delta=Math.abs(now-old)
                const reference=kind==='step5_to_step2p5'?Math.abs(now):Math.abs(old)
                const relative=reference?delta/reference:null
                const row={index:b.index,degree:b.degree,leg:b.leg,first:old,second:now,absolute:delta,relative}
                rec.compared++
                if(maxDelta===null || delta>maxDelta.absolute) maxDelta=row
                rec.largest_absolute=Math.max(rec.largest_absolute,delta)
                if(relative===null) {rec.zero_reference++;zeroCases.push(row);continue}
                rec.nonzero_reference++
                if(maxRelative===null || relative>maxRelative.relative) maxRelative=row
                rec.largest_relative=Math.max(rec.largest_relative??0,relative)
                if(relative<=.02) rec.within_two_percent++
                else {rec.over_two_percent++;rejected.push(row)}
            }
            for(const [key,value] of Object.entries(rec)) require(value===expected[metric][key],
                'Stored comparison differs for '+kind+'/'+metric+'/'+key)
            counts[metric]=rec
            worst[metric]={max_absolute_at:[maxDelta.index,maxDelta.degree],max_relative_at:maxRelative?[maxRelative.index,maxRelative.degree]:null}
            if(rejected.length) over[metric]={indices:rejected.map(v=>v.index),
                maximum_absolute_difference:rejected.reduce((a,b)=>b.absolute>a.absolute?b:a),
                maximum_relative_difference:rejected.reduce((a,b)=>b.relative>a.relative?b:a)}
            if(zeroCases.length) zero[metric]=zeroCases.map(row=>({index:row.index,degree:row.degree,absolute:row.absolute}))
        }
        return {counts,over_two_percent:over,zero_denominator:zero,worst}
    }
    const manifest=get('manifest'), aggregate=get('combined'), request=get('request')
    require(manifest.run_id===String(p.numerical_readback.run_id) && manifest.source_sha===p.numerical_readback.source_commit &&
        manifest.solver_step==='success' && manifest.outputs['actual_three_fine_histories.json'].sha256===p.sources.combined.sha256 &&
        manifest.outputs['actual_three_fine_histories.json'].bytes===p.sources.combined.bytes,'Different three-wall readback')
    const walls={}
    for(const tag of ['H020','H040','D150']) {
        const c=request.cases.find(v=>v.label===tag)
        const status=get(tag+'_status'),old=get(tag+'_coarse_inventory'),refs=get(tag+'_references'),joined=aggregate[tag]
        const original=get(tag+'_coarse'),fine=parse(get(tag+'_fine'),2.5),coarse=parse(original,5)
        for(const [key,name] of [['status','actual_fine_history.json'],['fine','original_phase_history.csv']]) {
            const member=tag+'/'+name, output=manifest.outputs[member], src=p.sources[tag+'_'+key]
            require(output.bytes===src.bytes && output.sha256===src.sha256,'Different original '+member)
        }
        const packed=manifest.outputs[tag+'/original_field_and_comparison_tables.npz']
        for(const [name,entry] of Object.entries(status.tables)){
            const retained=name==='original_phase_history.csv'?p.sources[tag+'_fine'].sha256:packed.npy_raw_payload_sha256[name+'.npy']
            require(entry.sha256===retained && entry.bytes>0,'Different original numerical table '+name)
        }
        for(const [path,v] of Object.entries(refs)) require(status.historical_reference_headers[path]===v.sha256,'Different native material reference')
        require(Object.keys(refs).length===4 && status.h_mm===old.h_mm && status.size===old.size && status.size===c.size &&
            status.scale===c.scale && status.original_history_contract && status.body===tag && old.cycle_complete &&
            old.producer.archive_sha256===status.coarse_archive_sha256 && old.accepted_rows===coarse.length &&
            old.fields_with_two_gradients===72 && old.source_csv.sha256===p.sources[tag+'_coarse'].sha256 &&
            status.coarse_inventory[1]===p.sources[tag+'_coarse_inventory'].sha256 &&
            status.own_reference_inventory[1]===p.sources[tag+'_references'].sha256,'Different coarse history or natural reference')
        const last=fine.at(-1),first=fine[0]
        require(joined.complete && joined.source_sha256===p.sources[tag+'_status'].sha256 && status.cycle_complete &&
            status.required_points===145 && status.accepted_points===fine.length && joined.accepted_points===fine.length &&
            status.actual_terminal.document_sha256===last.document_sha256 && joined.actual_terminal.field.x_sha256===status.actual_terminal.field.x_sha256 &&
            status.actual_terminal.index===144 && status.actual_terminal.degree===0 && status.next_control===null &&
            status.h_mm===c.h_mm && status.archive_id===c.archive_id && status.archive_sha256===c.archive_sha256 &&
            status.run_id===c.run_id && status.job_id===c.original_job_id,'Different fine history')
        const matched=fine.filter(r=>r.index%2===0)
        const ret=fine.slice(73),outAtSame=ret.map(r=>fine[144-r.index])
        const stepComparison=comparison(coarse,matched,'step5_to_step2p5',status.comparisons.step5_to_step2p5)
        const returnComparison=comparison(outAtSame,ret,'outgoing_to_return',status.comparisons.outgoing_to_return)
        const out=fine.slice(0,73), back=fine.slice(72),peak={}
        for(const metric of metrics) {
            peak[metric]=locations(fine,metric,'max_abs')
            require(peak[metric].value===status.maximum_absolute[metric],'Different history peak '+metric)
        }
        const outgoing=work(out),returning=work(back),cycle=work(fine)
        require(close(outgoing,status.outgoing_work_J) && close(returning,status.return_work_J) &&
            close(cycle,status.loop_work_J) && last.C_over_C0===status.last_C_over_C0 &&
            last.total_J-first.total_J===status.terminal_minus_initial_U_J,'Different loop work or measured terminal')
        const minimum={}
        for(const [leg,rows] of Object.entries({whole:fine,outgoing:out,return_only:ret})) minimum[leg]={
            signed_C_mm:locations(rows,'C_mm','min'),signed_C_over_C0:Math.min(...rows.map(r=>r.C_over_C0)),
            smallest_abs_C_mm:locations(rows,'C_mm','min_abs')}
        walls[tag]={h_mm:c.h_mm,physical_producer:{run:c.run_id,job:c.original_job_id,archive_id:c.archive_id,
                bytes:c.archive_bytes,sha256:c.archive_sha256},material_dictionary_phase_spacing_deg:5,body:tag,geometry_size:c.size,reference_scale:c.scale,
            loading_step_deg:2.5,coarse_loading_step_deg:5,accepted_fine_points:145,
            history_contract:status.original_history_contract,terminal_source:status.actual_terminal,
            accepted_source_table:status.tables['accepted_field_sources.csv'],saved_coarse_candidate_count:status.coarse_candidate_reuse,
            minimum_amplitude:minimum,absolute_peak:peak,
            terminal:{C_mm:last.C_mm,C_over_C0:last.C_over_C0,C_minus_initial_mm:last.C_mm-first.C_mm,
                U_J:last.total_J,U_minus_initial_J:last.total_J-first.total_J,torque_Nm:last.torque_Nm,
                maximum_surface_abs:last.maximum_surface_abs},
            work_J:{outgoing:status.outgoing_work_J,returning:status.return_work_J,closed:status.loop_work_J,
                absolute_cycle_over_peak_total_U:Math.abs(status.loop_work_J)/peak.total_J.value},
            same_control_loading_step:stepComparison,outgoing_return_at_same_control:returnComparison}
    }
    return {schema:'q151-three-complete-actual-145-point-phase-histories-v1',numerical_readback:p.numerical_readback,
        original_sha256:Object.fromEntries(Object.entries(p.sources).map(([key,source])=>[key,source.sha256])),
        scope:'Loading-step and return comparisons in each wall’s fixed material dictionary, with measured absolute errors for all zero or small references.',
        walls}
}

if(process.argv[1] && import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
    const base=resolve(process.argv[2]??'.')
    const p=JSON.parse(readFileSync(resolve(base,'parameters/H020_H040_D150_actual_complete_fine_phase_histories_and_loading_step_comparisons_4f20805d.json')))
    const docs={}
    for(const s of Object.values(p.sources)){
        let raw
        try{raw=readFileSync(resolve(base,s.path))}catch{raw=execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000})}
        if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error(s.path)
        docs[s.path]=s.format==='csv'?raw.toString('utf8'):JSON.parse(raw)
    }
    process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n')
}
