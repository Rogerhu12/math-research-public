"""Load the accepted point, equations, and natural matrix underlying each measured peak."""
from pathlib import Path
from types import SimpleNamespace
import shutil
import numpy as np

import amplitude_H010_two_inner_face_material_locations_4f20805d as inner
import amplitude_measured_meridian_pair_inputs_4f20805d as inputs
import amplitude_measured_local_peak_basis_4f20805d as refinement

prior, radial, require = inputs.prior, inputs.radial, inputs.require
signed = prior.signed
orbits = inputs.wide.orbits
paths = inner.physical.paths


def contents(a, owner, names, tmp):
    folder, manifest = inputs.manifest(a,owner)
    missing = [n for n in names if not (folder/n).is_file()]
    files = {n:folder/n for n in names}
    if missing:
        archive, proof = inputs.archives.fetch_members(a,owner['producer'],missing,tmp)
        require(all(proof['members'][n] == manifest[n]['sha256'] for n in missing), 'Changed source archive')
        files.update({n:archive/n for n in missing})
    for n in names:
        require(radial.sha(files[n]) == manifest[n]['sha256'], 'Different physical member '+n)
    return files, manifest


def docs(a, owner, names, tmp):
    import json
    files, _ = contents(a,owner,names,tmp)
    return [json.loads(files[n].read_bytes()) for n in names]


def wide_model(a, request, owner_source):
    spec = signed(a.base,*request['wide_science_plan'])
    claim = signed(a.base,*spec['original_location_request'])
    angular = signed(a.base,*claim['angular_request'])
    folder, entries = prior.authenticate(a,angular['producer'],angular['manifest_sha256'])
    state = signed(folder,'source.json',entries['source.json']['sha256'])
    metric = signed(folder,'physical_metric.json',entries['physical_metric.json']['sha256'])
    l3, rules, _ = orbits.geometry(a,angular,state,metric)
    config = signed(a.base,*spec['wide_definition'])
    wide, basis = inputs.wide.bands.build(l3,config['target_positive_band_knots'],config['maximum_knot_offset'])
    check_basis(wide,basis,owner_source,rules)
    return wide,rules


def check_basis(model, basis, source, rules):
    require([r.meta for r in rules] == source['radial_rules'] and
            model.grid.q[model.rings].tolist() == source['material_rings'] and
            basis['physical_parent_index_sha256'] == source['space']['physical_parent_index_sha256'] and
            [b['actual_q'] for b in basis['bands']] == [b['actual_q'] for b in source['space']['bands']],
            'Incompatible signed source, material ring, or physical coefficient map')


def matrix(a, request, shell, rules, tmp):
    owner = request['metric_owner']
    source, metric = docs(a,owner,['source.json','physical_metric.json'],tmp)
    ident = metric['reference']
    audit = metric['extended']
    expected = request['components_sha256']
    require(ident == request['metric_reference'] and audit['component_sha256'] == expected and
            audit['source_rule'] == rules[0].meta and audit['source_blocks'] == 328 and
            all(float(e)<=2e-8 for e in audit['complete_action_relative'].values()),
            'Different signed physical reference')
    _, entries = inputs.manifest(a,owner)
    names = sorted(n for n in entries if n.startswith('reference_matrices/'+ident+'/'))
    require(names and any(n.endswith('/index.json') for n in names),'Missing natural reference matrix')
    folder, proof = inputs.archives.fetch_members(a,owner['producer'],names,tmp)
    require(all(proof['members'][n] == entries[n]['sha256'] for n in names),'Changed natural matrix shards')
    values,observed = paths.sweeps.take_metric(folder,ident,shell.size)
    require(observed == audit and set(values) == set(expected) and
            all(radial.digest(v)==expected[k] for k,v in values.items()), 'Wrong natural matrix or dimensions')
    return values


def prepare(a, request, tmp):
    owner = request['field_owner']
    source, summary = docs(a,owner,['source.json','summary.json'],tmp)
    signed_loc = signed(a.base,*request['measured_locations'])
    require(source['contract'] == summary['contract'] and summary['all_requested_returned'],
            'Missing signed physical field inventory')
    if 'inner_registration' in request:
        old_install = signed(a.base,*request['native_registration'])
        grid = old_install['native_grid']
        archive, proof = inputs.archives.fetch_members(a,old_install['producer'],[grid['member']],tmp)
        require(proof['receipt_sha256']==old_install['manifest_sha256'] and proof['members'][grid['member']]==grid['sha256'],
                'Changed original registered four-chart material grid')
        a.grid_dir = a.grid_dir/'registered-inner-grid'
        a.grid_dir.mkdir(exist_ok=True)
        dest = a.grid_dir/Path(grid['member']).name
        if not dest.exists():
            shutil.copyfile(archive/grid['member'],dest)
        require(radial.sha(dest)==grid['sha256'],'Registered native grid changed')
        loc_plan = signed(a.base,*request['inner_registration'])
        old, even, parents, current = inner.geometry(a,loc_plan)
        require(parents[1]==owner and current==source, 'Different source of the two inner-face fields')
        rules = [radial.RadialRule(old._geom,*r) for r in radial.RULES]
        require(rules[1].meta==even.meta and [r.meta for r in rules]==source['radial_rules'],'Wrong source panels')
    else:
        old, rules = wide_model(a,request,source)
    physical = old
    intermediate = []
    if 'inserted_science_plan' in request:
        cfg = signed(a.base,*request['inserted_science_plan'])
        physical, spec = inner.survey.inserted.build(old,cfg['target_positive_band_knots'],cfg['maximum_knot_offset'])
        other, metric = docs(a,request['metric_owner'],['source.json','physical_metric.json'],tmp)
        check_basis(physical,spec,other,rules)
        current_metric, = docs(a,owner,['physical_metric.json'],tmp)
        require(metric['extended']['exact_old_matrix_sha256']==current_metric['extended']['component_sha256'],
                'The 3975-coordinate archived H reference has a different retained 3711 physical block')
        intermediate = [physical]
    new, info = refinement.appended(physical,request)
    levels = [*intermediate,new]
    arrays = matrix(a,request,physical,rules,tmp)
    if intermediate:
        require(all(radial.digest(v[np.ix_(physical.parent_indices,physical.parent_indices)]) ==
                    current_metric['extended']['component_sha256'][k] for k,v in arrays.items()),
                'The archived full matrix differs in a retained physical coefficient')
    names = request['fields']
    records = [summary['final'][n] for n in names]
    documents = docs(a,owner,[r['result'] for r in records],tmp)
    items = {}
    _, members = inputs.manifest(a,owner)
    for label, item, doc in zip(names,records,documents,strict=True):
        mapped = signed_loc['fields'][label]
        f = doc['actual_field']
        require(item['sha256']==members[item['result']]['sha256']==names[label]['point_sha256'] and
                f==item['field'] and f['x_sha256']==mapped['physical_fields_sha256'][-1] and
                doc['h_mm']==names[label]['h_mm'] and item['source_stationarity'] and
                all(doc['complete_and_retained_stationarity'].values()),
                'Different measured parent '+label)
        progress = 'points/'+label+'/progress.json'
        witness = 'points/'+label+'/states/'+f['x_sha256']+'-witness.npz'
        folder, proof = inputs.archives.fetch_members(a,owner['producer'],[progress,witness,f['member']],tmp)
        rec = signed(folder,progress,members[progress]['sha256'])
        require(rec['contract']==doc['contract'] and rec['field']==f and rec['sample_witness']['file']==witness
                and proof['members'][witness]==rec['sample_witness']['sha256']
                and proof['members'][f['member']]==f['npz_sha256'] and
                members[f['member']]['npy_raw_payload_sha256']['x.npy']==f['x_sha256'],'Changed parent point')
        x = inputs.nested.checked_x(folder/f['member'],f['x_sha256'],rec['contract'])
        paths.corrector.verify_witness(SimpleNamespace(out=folder),rec,old,doc['control'],x)
        transfers = []
        for layer in levels:
            x, test = refinement.mer.embed(layer,x,doc['control']['degree'])
            transfers.append(test)
        items[label] = dict(x=x,h=doc['h_mm'],row=doc['control'],document=doc,point=item['sha256'],transfer=transfers)
    if set(arrays)=={'direct'}:
        require(len({v['h'] for v in items.values()})==1,'A direct metric only belongs to one physical thickness')
        new=paths.shared.geo.material(new,next(iter(items.values()))['h'])
    info['actual_retained_dimension']=old.size
    info['metric_parent_dimension']=physical.size
    return new,rules,info,items,arrays,source

