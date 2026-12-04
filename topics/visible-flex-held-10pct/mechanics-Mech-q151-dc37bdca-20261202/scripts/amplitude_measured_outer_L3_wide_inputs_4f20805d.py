"""Read signed L3 fields and the measured shoulder redistribution on their original material coordinates."""
import json
from types import SimpleNamespace
import numpy as np

import amplitude_actual_L3_thickness_anchor_source_orbits_4f20805d as orbits
import amplitude_L4_peak_band_basis_4f20805d as bands

original, paths, radial, nested = orbits.original, orbits.paths, orbits.radial, orbits.nested
signed, require = orbits.signed, orbits.require


def prepare(a, p, tmp):
    locus = signed(a.base, *p['distributions'])
    stage = signed(a.base, *p['distribution_plan'])
    measurement = signed(a.base, *stage['angular_result'])
    registered = signed(a.base, *stage['angular_request'])
    run, attempt, name, _, _ = registered['producer'].split('/')
    folder = a.base / 'results' / 'runs' / run / f'extension-{attempt}-{name}'
    manifest = signed(folder, 'run.json', registered['manifest_sha256'])
    require(manifest['source_sha'] == registered['revision'] and manifest['solver_step'] == 'success'
            and str(manifest['run_id']) == run and manifest['case'] == name, 'Wrong L3 physical source')
    members = manifest['outputs']
    def read(member):
        return signed(folder/'output', member, members[member]['sha256'])
    source, metric, summary = (read(n) for n in ('source.json','physical_metric.json','anchor_results.json'))
    labels = stage['labels']
    require(set(labels)==set(locus['cases'])==set(p['labels']) and len(labels)==4
            and list(locus['partition_edges_on_source_knots'])==p['original_partition_q']
            and source['contract']==summary['contract'] and metric['reference']==summary['reference'],
            'Changed actual field roster or radial evidence')
    old,rules,exact=orbits.geometry(a,registered,source,metric)
    model,structure=bands.build(old,p['target_positive_band_knots'],p['maximum_knot_offset'])
    items={}
    prefix='reference_matrices/'+metric['reference']+'/'
    files={n for n in members if n.startswith(prefix)}
    require(files and model.size==3711 and old.size==3447,'Incomplete original unit reference')
    for key in labels:
        info=summary['source_assessments'][key]
        document=read(info['path'])
        state=read('points/'+key+'/progress.json')
        field=document['field']
        witness=state['sample_witness']
        loc=locus['cases'][key]
        prior=measurement['states'][key]
        require(info['source_both'] and document['source_stationary_both']
                and summary['G3_states'][key]['field']==state['field']==field
                and state['contract']==document['contract'] and document['h_mm']==loc['h_mm']
                and field['x_sha256']==prior['x_sha256']==loc['x_sha256'][1]==witness['x_sha256']
                and field['npz_sha256']==members[field['member']]['sha256']
                and field['x_sha256']==members[field['member']]['npy_raw_payload_sha256']['x.npy']
                and witness['sha256']==members[witness['file']]['sha256']
                and loc['point_sha256'][1]==info['sha256']==prior['state_receipt_sha256']==members[info['path']]['sha256']
                and prior['old_128_stationary'] and prior['combined_256_stationary']
                and document['material_ring_q']==source['material_ring_q'], 'Different actual L3 parent')
        files.update([field['member'],witness['file']])
        items[key]=dict(h=document['h_mm'],row=document['row'],document=document,prior=prior,location=loc,state=state)
    data,proof=original.spectra.fetch_members(a,registered['producer'],sorted(files),tmp)
    require(proof['receipt_sha256']==registered['manifest_sha256'],'Wrong original binary archive')
    matrices,audit=paths.sweeps.take_metric(data,metric['reference'],old.size)
    require(audit==metric['extended'] and set(matrices)=={'membrane','bending'} and
            all(radial.digest(v)==audit['component_sha256'][k] for k,v in matrices.items()),'Changed original physical matrices')
    for key,v in items.items():
        st=v['state']
        f=st['field']
        x=nested.checked_x(data/f['member'],f['x_sha256'],st['contract'])
        paths.corrector.verify_witness(SimpleNamespace(out=data),st,old,v['row'],x)
        v['x'],v['transfer']=original.local.mer.embed(model,x,v['row']['degree'])
    return model,rules,structure,items,matrices,source,exact
