"""Locate the unresolved energy and physical-face strain gaps in signed L2/L3 fields."""
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import amplitude_measured_outer_anchors_meridian_4f20805d as panels

signed, require = panels.signed, panels.require
orbits, paths, radial, nested = panels.orbits, panels.paths, panels.radial, panels.nested
original, authenticate, get_point = panels.original, panels.authenticate, panels.get_point
MEASUREMENTS = ('bending_J', 'membrane_J', 'quadrature_mid_abs', 'quadrature_exterior_abs',
                'quadrature_interior_abs', 'maximum_surface_abs')


def couples(a, request, tmp):
    plan = signed(a.base,*request['angular_request'])
    physics = signed(a.base,*plan['physical_plan'])
    folder, members = authenticate(a,plan['producer'],plan['manifest_sha256'])
    def read(n):
        return signed(folder,n,members[n]['sha256'])
    source, metric, summary = (read(n) for n in ('source.json','physical_metric.json','anchor_results.json'))
    model, rules, _ = orbits.geometry(a,plan,source,metric)
    actual = signed(a.base,*request['angular_result'])
    require(actual['field_count']==actual['stationary_256_count']==plan['count'] and
            actual['source_size']==plan['size']==request['size'] and model.scale==request['scale'] and summary['contract']==source['contract'] and
            all(radial.sha(a.base/n)==d for n,d in plan['operators'].items()),'Different source size or angular field roster')
    ancestors = {v['producer']:v for v in physics['producers']}
    archives={plan['producer']:plan['manifest_sha256']}
    records, files = {}, defaultdict(set)
    expected=request['actual_fields']
    require(set(expected)==set(request['labels']) and len(request['labels'])==len(expected),'Different anchor roster')
    for name in request['labels']:
        entry = summary['source_assessments'][name]
        orig = source['actual_parents'][name]
        f3 = summary['G3_states'][name]['field']
        d3, st3 = get_point(a,name,folder,members,entry['path'],entry['sha256'],f3)
        parent = d3['actual_L2_parent']
        prod2=parent['producer']
        anc=ancestors[prod2]
        archives[prod2]=anc['manifest_sha256']
        prefix2, members2=authenticate(a,prod2,archives[prod2])
        d2, st2=get_point(a,name,prefix2,members2,parent['document'],parent['document_sha256'],parent['previous_field'])
        angular=actual['states'][name]
        selected=expected[name]
        gap=d3['space_axis_L2_L3_at_G5']
        measured={k:v['fine_relative'] for k,v in gap.items() if k in MEASUREMENTS and v['pass_2pct'] is False}
        require(measured==selected['failed_128_gaps'] and measured and
                selected['l2_x']==d2['field']['x_sha256'] and selected['l3_x']==f3['x_sha256'] and
                entry['sha256']==selected['l3_point'] and parent['document_sha256']==selected['l2_point'] and
                d2['scale']==d3['scale']==model.scale and d2['size']==plan['size'],
                'The measured field or adjacent physical-quantity gap changed')
        require(d3['source_stationary_both'] and d2['source_stationarity_both'] and entry['source_both']
                and orig['source']==parent and d3['h_mm']==orig['h']==d2['h_mm']
                and d3['row']==orig['row']==d2['control'] and d3['material_ring_q']==d2['material_ring_q']==source['material_ring_q']
                and st3['contract']==d3['contract'] and st2['contract']==parent['parent_node_contract']==d2['node_contract']
                and angular['x_sha256']==f3['x_sha256'] and angular['state_receipt_sha256']==entry['sha256']
                and angular['combined_256_stationary'] and angular['old_128_stationary'], 'Mixed controls, fields or source levels')
        files[plan['producer']].update([f3['member'],st3['sample_witness']['file']])
        files[prod2].update([d2['field']['member'],st2['sample_witness']['file']])
        records[name]=dict(h=d3['h_mm'],row=d3['row'],prod=(prod2,plan['producer']),state=(st2,st3),
                           docs=(d2,d3),angular=angular,point_sha=(parent['document_sha256'],entry['sha256']))
    dirs = {}
    for producer, names in files.items():
        dirs[producer], proof = original.spectra.fetch_members(a,producer,sorted(names),tmp)
        require(proof['receipt_sha256']==archives[producer], 'Archive manifest differs')
    for v in records.values():
        xs=[]
        for copy, prod, st, doc in zip((model.parent,model),v['prod'],v['state'],v['docs'],strict=True):
            f=doc['field']
            x=nested.checked_x(dirs[prod]/f['member'],f['x_sha256'],st['contract'])
            paths.corrector.verify_witness(SimpleNamespace(out=dirs[prod]),st,copy,v['row'],x)
            xs.append(x)
        y, transfer = original.local.mer.embed(model,xs[0],v['row']['degree'])
        require(radial.digest(y)==source['actual_parents'][v['docs'][1]['label']]['embedded'],'Wrong L2 physical embedding')
        v.update(xs=(y,xs[1]),transfer=transfer)
    return model, rules[1], records, source


if __name__ == '__main__':
    with patch.object(panels, 'couples', couples), patch.object(panels, '__file__', __file__):
        panels.main()
