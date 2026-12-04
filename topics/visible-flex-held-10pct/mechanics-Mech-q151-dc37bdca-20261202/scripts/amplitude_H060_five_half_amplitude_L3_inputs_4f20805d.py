"""Load five actual half-amplitude L2 states and the signed h=.6 broad-L3 natural metric."""
import csv
import json
from pathlib import Path

import numpy as np
import amplitude_actual_L2_zero_well_to_L3_4f20805d as local
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectra

require = local.require


def signed(base, name, digest):
    file = base/name
    require(radial.sha(file) == digest, 'Signed source differs at '+str(name))
    return json.loads(file.read_bytes())


def fetch(a, spec, members, tmp):
    run, attempt, case, _, _ = spec['producer'].split('/')
    manifest = signed(a.base, f'results/runs/{run}/extension-{attempt}-{case}/run.json', spec['run_sha256'])
    require(manifest['source_sha'] == spec['source_sha'] and manifest['script_sha256'] == spec['script_sha256'] and
            manifest['solver_step'] == 'success', 'Different original solver or result')
    folder, proof = spectra.fetch_members(a, spec['producer'], sorted(set(members)), tmp)
    require(proof['receipt_sha256'] == spec['run_sha256'] and
            all(manifest['outputs'][n]['sha256'] == proof['members'][n] for n in members),
            'Different authenticated numerical members')
    return folder, manifest


def recover(a, p, tmp):
    parent_plan = signed(a.base, p['metric_request'], p['metric_request_sha256'])
    geom = {k:signed(a.base,*parent_plan['geometry'][k]) for k in ('L2','L3')}
    require(all(radial.sha(a.cache/f)==v for f,v in geom['L2']['material'].items()), 'Changed material geometry')
    model = radial.FreeShell(a.cache,48,128,57,5,.6,angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    model._geom = radial.Q151Geometry.from_cache(a.cache)
    basis1 = local.previous.mer.build(model,geom['L2']['parent_knots'])
    previous,_ = local.previous.deeper.build(basis1,np.asarray(geom['L2']['target_extra_positive_q']))
    target,structure = local.broad.build(previous,np.asarray(geom['L3']['target_source_q']))
    require((previous.size,target.size)==(2985,3447) and target.parent is previous,'Different displacement space')
    jet_audit = local.broad.audit_new_jets(target)
    m = parent_plan['old_metric']
    source = parent_plan['sources']['L3']
    folder,_ = fetch(a,source,[m['member']],tmp)
    file = folder/m['member']
    require(radial.sha(file)==m['npz_sha256'], 'Changed L3 natural metric member')
    with np.load(file,allow_pickle=False) as archive:
        H = archive['H']
        require(H.shape==(3447,3447) and radial.digest(H)==m['matrix_sha256'] and
                str(archive['contract'])==m['contract'] and json.loads(str(archive['audit']))['source_blocks']==328,
                'Wrong complete natural reference or coordinates')
    target._reference = H
    previous._reference = H[np.ix_(target.parent_indices,target.parent_indices)].copy()
    csvp = a.base/p['curve_table']
    require(radial.sha(csvp)==p['curve_table_sha256'],'Changed 125-state source table')
    with csvp.open(newline='') as stream:
        selected = {int(v['angle_deg']):v for v in csv.DictReader(stream) if v['i_from_full']=='12'}
    cases={}
    for group in p['groups']:
        registered = signed(a.base, group['receipt'], group['receipt_sha256'])
        assigned = {angle:selected[angle] for angle in group['angles']}
        items = {f'fixed_a{angle}_down_i12':registered['points'][f'fixed_a{angle}_down_i12'] for angle in assigned}
        members = [v[k] for v in items.values() for k in ('document','field_member')]
        folder, manifest = fetch(a,group,members,tmp)
        for name, item in items.items():
            doc = signed(folder,item['document'],item['sha256'])
            angle = int(doc['degree'])
            field = doc['field']
            tab = assigned[angle]
            require(tab['origin']==group['table_source'] and tab['dual_rule_stationary']=='1' and
                    doc['L2_source_qualified'] and item['source_dual_residual_and_constraints'] and
                    doc['h_mm']==.6 and doc['L2_dimension']==2985 and doc['original']['index']==12 and
                    doc['original']['kind']=='amplitude' and doc['original']['old_history']=='from-full' and
                    float(tab['target_C_mm'])==doc['target_mm'] and abs(doc['target_mm']-target.natural_C/2)<1e-8 and
                    doc['material_ring_q']==target.grid.q[target.rings].tolist() and
                    tab['x_sha256']==field['x_sha256']==item['x_sha256']==manifest['outputs'][field['member']]['npy_raw_payload_sha256']['x.npy'] and
                    field['member']==item['field_member'] and field['npz_sha256']==item['checkpoint_sha256']==radial.sha(folder/field['member']) and
                    abs(doc['G5']['total_J']-float(tab['total_J']))<1e-14 and
                    abs(doc['G5']['C_reaction_N']-float(tab['C_reaction_N']))<1e-11,
                    'Different path control, exact physical parent or field')
            original = nested.checked_x(folder/field['member'],field['x_sha256'],doc['node_contract'])
            y, transfer = local.mer.embed(target,original,angle)
            cases[name] = dict(name=name,h=.6,row=dict(degree=angle,target_mm=doc['target_mm']),
                x=y,transfer=transfer,original=doc,source=dict(producer=group['producer'],
                    document=item['document'],document_sha256=item['sha256'],field=field,node_contract=doc['node_contract']))
    require(set(cases)=={f'fixed_a{x}_down_i12' for x in (0,30,45,60,90)}, 'Missing one half-amplitude history')
    return previous,target,cases,dict(metric_sha256=m['matrix_sha256'],metric_producer=source['producer'],
                                     source_jet_audit=jet_audit,structure=structure)
