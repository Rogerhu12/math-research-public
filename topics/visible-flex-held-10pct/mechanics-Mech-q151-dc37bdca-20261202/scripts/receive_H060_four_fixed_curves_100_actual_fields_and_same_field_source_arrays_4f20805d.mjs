import {readFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'

export function receive(p,docs) {
    const get = key => docs[p.sources[key].path]
    const check = (test,message) => { if (!test) throw Error(message) }
    const hash = value => typeof value === 'string' && /^[a-f0-9]{64}$/.test(value)
    const manifest = get('manifest'), bundle = get('inventory'), setup = get('registration')
    check(manifest.run_id === String(p.producer.run_id) && manifest.case === p.producer.case &&
        manifest.source_sha === p.producer.source_commit && manifest.solver_step === 'success' &&
        manifest.job.args.includes(p.sources.registration.sha256), 'Different source-recovery run')
    const degrees = setup.degrees
    check(setup.h_mm === .6 && degrees.join(',') === '0,45,60,90' &&
        setup.fixed_table[1] === p.sources.fixed_table.sha256 && setup.terminal[1] === p.sources.zero.sha256 &&
        bundle.received_controls === 100 && bundle.registered_controls === 100 && bundle.complete_field_coverage &&
        bundle.new_equilibria === 0 && bundle.new_source_integrations === 0, 'Different control table or recovery')
    const verified = (key,name) => {
        const spec = p.sources[key], output = manifest.outputs[name]
        check(output.bytes === spec.bytes && output.sha256 === spec.sha256, 'Different original '+name)
    }
    verified('inventory','original_four_curve_inventory.json')
    const lines = get('fixed_table').trim().split(/\r?\n/).map(s => s.split(','))
    const header = lines.shift()
    check(lines.length === 125 && lines.every(row => row.length === header.length), 'Different original fixed curve')
    const table = lines.map(row => Object.fromEntries(header.map((name,i) => [name,row[i]])))
    const saved = {}, assignments = {x:new Map(),G5:new Map(),G3:new Map()}
    for (const [name,index] of Object.entries(bundle.unique_arrays)) {
        const m = manifest.outputs[index.member]
        check(index.member === 'original_'+name+'.npz' && m.sha256 === index.sha256 &&
            hash(m.npy_raw_payload_sha256['values.npy']) && hash(m.npy_raw_payload_sha256['x_sha256.npy']),
            'Different archived array '+name)
        saved[name] = {...index,...m}
    }
    function array(name,record,x) {
        check(record && Number.isInteger(record.row) && record.row >= 0 && record.row < saved[name].count &&
            hash(record.array_sha256), 'Invalid physical array row for '+name)
        const id = x+'/'+record.array_sha256, prior = assignments[name].get(record.row)
        check(prior === undefined || prior === id, 'Conflicting physical array at shared row')
        assignments[name].set(record.row,id)
    }
    const segments = Object.fromEntries(setup.segments.map(v=>[v.tag,v])), curves = {}
    let total = 0, previousInterior = 0, independentInterior = 0
    for (const degree of degrees) {
        const key = 'curve_'+degree, rows = get(key), index = bundle.curves[degree]
        verified(key,index.member)
        check(index.sha256 === p.sources[key].sha256 && index.member === 'original_curve_'+degree+'.json' &&
            rows.length === index.received_fields && rows.length === 25,'Different per-angle inventory')
        const original = table.filter(v=>Number(v.angle_deg) === degree)
        check(original.length === 25,'Different original control count')
        const summary = {original_inventory:p.sources[key],control_count:25,analytic_natural_fields:0,
            G3_same_field:0,G5_same_field:0,connected_interior_indices:[],independent_interior_seeds:[]}
        for (const [i,row] of rows.entries()) {
            const r=row.received, a=row.arrays, x=row.registered_x, previous=i?rows[i-1].registered_x:null
            const source=original[i]
            check(i===row.index && i===Number(source.i_from_full) && x===r.x && x===a.x.array_sha256 &&
                x===source.x_sha256 && row.target_C_mm===Number(source.target_C_mm) && r.source===source.origin,
                'Different archived field or amplitude control')
            array('x',a.x,x)
            array('G5',a.G5,x)
            summary.G5_same_field++
            check(a.G5.array_sha256===a.G5.owner.g_sha256,'Different G5 first variation')
            if (r.source==='A') {
                check(degree===0 && i===0 && r.analytic && a.x.owner.formula===a.G5.owner.formula &&
                    a.G5.array_sha256===x && a.G3.array_sha256===x,'Different analytic natural field')
                summary.analytic_natural_fields++
            } else {
                check(r.source_document.member_sha256===a.x.owner.member_sha256 &&
                    r.source_document.registered_member===a.x.owner.registered_member &&
                    hash(r.source_document.contract) && hash(r.source_document.document_sha256) &&
                    a.G5.owner.blocks===556 && hash(a.G5.owner.sha256), 'Different numerical field or G5 source')
                if (r.source in segments) {
                    const owner=segments[r.source], g=a.G5.owner, parent=r.actual_received_parent
                    check(g.archive===owner.archive_id && r.source_document.archive===g.archive &&
                        g.x_sha256===x && hash(g.source_contract) && hash(g.bank_sha256) && parent &&
                        r.parent_matches_preceding_table===Boolean(Number(source.parent_is_previous_i)) &&
                        (!i || r.preceding_table_x===previous), 'Different actual point or predecessor')
                    if (r.parent_matches_preceding_table) {
                        check(parent.kind==='previous_state' && parent.x_sha256===previous,'Broken original predecessor')
                        if (i>0 && i<24) {summary.connected_interior_indices.push(i); previousInterior++}
                    } else {
                        check(parent.kind==='own_signed_original' && hash(parent.x_sha256),'Different independent source')
                        if (i>0 && i<24) {
                            summary.independent_interior_seeds.push({index:i,measured_parent_x:parent.x_sha256,
                                preceding_table_x:previous,x})
                            independentInterior++
                        }
                    }
                } else {
                    check((r.source==='F' && degree===90 && i===0 || r.source==='Z' && i===24) &&
                        r.source_document.archive===setup.anchors.archive_id && a.G5.owner.archive===setup.anchors.archive_id,
                        'Different source of the full or zero amplitude field')
                }
            }
            if (a.G3) {
                array('G3',a.G3,x)
                check(a.G3.array_sha256===a.G3.owner.g_sha256,'Different G3 first variation')
                summary.G3_same_field++
            }
            if (i===24) {
                const term=get('zero').terminal_connections.find(v=>v.degree===degree), alt=r.actual_independent_terminal
                check(source.target_C_mm==='0' && term.i23.x_sha256===previous &&
                    x===term.accepted_common.x_sha256 && alt.x_sha256===term.corrected_terminal_field.x_sha256 &&
                    alt.npz_sha256===term.corrected_terminal_field.npz_sha256 && term.sampled_meeting &&
                    term.exact_coefficients===r.exact_common_coefficients &&
                    term.registered_common_to_corrected_mm===r.registered_common_to_corrected_mm,
                    'Different measured zero-control connection')
                summary.zero_control={common_x:x,common_G5:a.G5.array_sha256,actual_i23:previous,
                    independently_corrected_terminal:alt,exact_coefficients:term.exact_coefficients,
                    common_to_corrected_mm:term.registered_common_to_corrected_mm}
            }
        }
        check(summary.G3_same_field===index.G3 && summary.G5_same_field===index.G5,'Different source-vector count')
        curves[degree]=summary
        total+=rows.length
    }
    for (const [key,rows] of Object.entries(assignments)) check(rows.size===saved[key].count,'Missing data row in '+key)
    check(total===100 && previousInterior+independentInterior===92,'Missing fixed-amplitude point')
    return {schema:'q151-four-H060-fifteen-degree-material-curves-original-source-inventory-v1',
        sources:p,h_mm:setup.h_mm,old_physical_coefficients:2985,original_controls:total,
        same_field_G5:Object.values(curves).reduce((n,r)=>n+r.G5_same_field,0),
        same_field_G3:Object.values(curves).reduce((n,r)=>n+r.G3_same_field,0),
        interior_from_preceding_field:previousInterior,interior_from_original_signed_seed:independentInterior,
        archived_arrays:saved,curves,new_equilibria:bundle.new_equilibria,new_source_integrations:bundle.new_source_integrations}
}

if(process.argv[1] && import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
    const base=resolve(process.argv[2]??'.')
    const p=JSON.parse(readFileSync(resolve(base,'parameters/H060_four_fixed_curves_100_actual_fields_and_same_field_source_arrays_4f20805d.json')))
    const docs={}
    for(const s of Object.values(p.sources)){
        let raw
        try{raw=readFileSync(resolve(base,s.path))}catch{raw=execFileSync('git',['-C',base,'show',s.ref+':./'+s.path],{maxBuffer:100000})}
        if(raw.length!==s.bytes || createHash('sha256').update(raw).digest('hex')!==s.sha256) throw Error(s.path)
        docs[s.path]=s.format==='csv'?raw.toString('utf8'):JSON.parse(raw)
    }
    process.stdout.write(JSON.stringify(receive(p,docs),null,2)+'\n')
}
