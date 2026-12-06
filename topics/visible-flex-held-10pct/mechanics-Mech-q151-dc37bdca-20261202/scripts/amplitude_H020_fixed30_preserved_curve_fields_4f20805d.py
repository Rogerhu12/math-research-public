"""Read the actual H.2 fixed-amplitude fields and their preserved source vectors."""
from io import BytesIO
import hashlib
import json
from pathlib import Path, PurePosixPath
import posixpath
import subprocess
from zipfile import ZipFile

import numpy as np

import amplitude_half_fields_shared_material_midpoint_sources_4f20805d as shared

radial, require = shared.radial, shared.require
ENGINEERING = 'topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/'
TARGETS = tuple(i for i in range(25) if i != 12)


def document(a, spec):
    path = spec['path']
    require(not PurePosixPath(path).is_absolute() and '..' not in PurePosixPath(path).parts,
            'Document leaves the registered engineering directory')
    local = a.base / path
    raw = local.read_bytes() if local.is_file() else None
    digest = lambda b: hashlib.sha256(b).hexdigest()
    if raw is None or digest(raw) != spec['sha256']:
        ref = spec['ref']
        require(len(ref) == 40 and all(c in '0123456789abcdef' for c in ref), 'Invalid immutable source')
        fetched = False
        for _ in range(8):
            name = ref + ':./' + path
            try:
                raw = subprocess.check_output(['git','-C',str(a.base),'show',name], stderr=subprocess.DEVNULL)
            except subprocess.CalledProcessError:
                require(not fetched, 'Original source is unavailable: ' + path)
                subprocess.run(['git','-C',str(a.base),'fetch','--no-tags','--filter=blob:none',
                                '--depth=1','origin',ref], check=True)
                fetched = True
                raw = subprocess.check_output(['git','-C',str(a.base),'show',name])
            if digest(raw) == spec['sha256']:
                break
            mode = subprocess.check_output(['git','-C',str(a.base),'ls-tree',ref,'--',path], text=True)
            require(mode.startswith('120000 '), 'Changed original text: ' + path)
            target = raw.decode('utf8')
            path = posixpath.normpath(posixpath.join(posixpath.dirname(path),target))
            require(not path.startswith('../') and not PurePosixPath(path).is_absolute(),
                    'Original text link leaves engineering directory')
    require(raw is not None and digest(raw) == spec['sha256'] and
            ('bytes' not in spec or len(raw) == spec['bytes']), 'Different immutable original text')
    return json.loads(raw)


def original_fields(a, p, tmp):
    summary = document(a,p['preservation_summary'])
    require(summary['actual_fields'] == summary['original_routes'] == 625 and
            summary['new_integrations'] == summary['new_equilibria'] == 0,
            'Different original field preservation')
    zip_path = tmp/'preserved_original_fields.zip'
    shared.received.source.archive_download(p['preserved_archive'],zip_path)
    fields, records = {}, {}
    with ZipFile(zip_path) as z:
        names = z.namelist()
        require(len(names) == len(set(names)), 'Duplicate original numerical member')
        for entry in summary['archives']:
            shard = entry['shard']
            wanted = [v for v in shard['source_indices'] if v['body'] == p['body'] and v['degree'] == p['degree']]
            if not wanted:
                continue
            require(len(wanted) == 1, 'Repeated curve in original shard')
            spec = wanted[0]
            raw = z.read(spec['path'])
            require(len(raw) == spec['bytes'] and hashlib.sha256(raw).hexdigest() == spec['sha256'],
                    'Changed original curve field index')
            rows = json.loads(raw)
            binary = z.read(shard['numerical'])
            require(len(binary) == shard['bytes'] and hashlib.sha256(binary).hexdigest() == shard['sha256'],
                    'Changed preserved coefficient and gradient shard')
            with np.load(BytesIO(binary),allow_pickle=False) as arrays:
                for row in rows:
                    i,j = row['i'],row['shard_row']
                    require(i not in fields and row['body'] == p['body'] and row['degree'] == p['degree'] and
                            str(arrays['body'][j]) == p['body'] and int(arrays['degree'][j]) == p['degree'] and
                            int(arrays['control_index'][j]) == i, 'Different original control or shard row')
                    x = arrays['x'][j].copy()
                    require(x.shape == (2985,) and np.isfinite(x).all() and
                            radial.digest(x) == row['x_sha256'] == str(arrays['field_sha256'][j]),
                            'Different preserved actual field')
                    gradients = {}
                    for tag in ('G3','G5'):
                        selected = np.flatnonzero(arrays[tag+'_indices'] == j)
                        owner = row[tag]
                        require(len(selected) == (0 if owner is None else 1),
                                'Different stored same-field gradient coverage')
                        if owner is not None:
                            g = arrays[tag+'_gradients'][selected[0]].copy()
                            require(g.shape == (2985,) and np.isfinite(g).all() and
                                    radial.digest(g) == owner['gradient_sha256'], 'Different original gradient')
                            gradients[tag] = g
                    require('G5' in gradients, 'Missing actual same-x fine source')
                    path = 'results/runs/'+str(entry['run'])+'/extension-1-'+entry['case']+'/output/'+row['point_member']
                    doc_spec = dict(path=path,ref=p['original_document_ref'],sha256=row['point_sha256'])
                    point = document(a,doc_spec)
                    if i == 24:
                        require(point['degree'] == p['degree'] and point['dual_source_stationarity'] and
                                point['actual_corrected_state']['x_sha256'] == row['x_sha256'] and
                                point['original_i23']['x_sha256'] == row['preceding_csv_x_sha256'],
                                'Different actual zero endpoint or incoming field')
                        controls = dict(degree=p['degree'],target_mm=0.)
                        observations = {tag:point['source_'+tag] for tag in ('G3','G5')}
                    else:
                        require(point['degree'] == p['degree'] and point['h_mm'] == p['h_mm'] and
                                point['size'] == 'H150' and point['index'] == i and point['n_coeff'] == 2985 and
                                point['field']['x_sha256'] == row['x_sha256'] and
                                point['source_stationarity_both'] and point['chain_source_qualified'],
                                'Different positive original source field')
                        controls = point['control']
                        observations = {tag:point[tag] for tag in ('G3','G5')}
                    require(abs(controls['target_mm']-p['C0_mm']*(1-i/24.)) < 1.e-10 and
                            abs(row['C_mm']-controls['target_mm']) < 1.e-8,
                            'Different amplitude schedule or physical control')
                    for obs in observations.values():
                        obs['maximum_surface_abs'] = max(obs['quadrature_exterior_abs'],obs['quadrature_interior_abs'])
                    fields[i] = dict(x=x,gradients=gradients,controls=controls,source=observations)
                    records[i] = dict(**row,source_archive_id=entry['archive'],index=spec,
                                      preserved_member=shard['numerical'],preserved_member_sha256=shard['sha256'],
                                      original_document=doc_spec)
    zip_path.unlink()
    require(set(fields) == set(range(25)), 'Incomplete 25-control curve')
    for i in range(1,25):
        require(records[i]['preceding_csv_x_sha256'] == records[i-1]['x_sha256'],
                'Changed actual preceding equilibrium at i'+str(i))
    midpoint = document(a,p['accepted_midpoint'])
    require(midpoint['h_mm'] == p['h_mm'] and midpoint['degree'] == p['degree'] and
            midpoint['physical_coefficients'] == 3045 and midpoint['measured_fixed_directions'] == 3037 and
            midpoint['source_stationarity'] and midpoint['original_field_reused'] and
            midpoint['actual_field']['x_sha256'] == p['midpoint_3045_x'] and
            abs(midpoint['target_C_mm']-fields[12]['controls']['target_mm']) < 1.e-10 and
            records[12]['x_sha256'] == p['midpoint_2985_parent_x'],
            'Different accepted half-amplitude field or original parent')
    own = shared.document(a,p['own_material_plan'])
    old_half = next(item for group in own['groups'] for item in group['fields'] if item['degree'] == p['degree'])
    require(old_half['x_sha256'] == p['midpoint_3009_x'] and
            old_half['previous_x_sha256'] == records[12]['x_sha256'] and
            all(midpoint['measured_sources'][tag]['archive']['field_sha256'] == old_half['x_sha256']
                for tag in ('G3','G5')), 'The accepted material midpoint belongs to another original curve')
    radial.save(a.out/'original_fixed_curve_fields.json',dict(body=p['body'],h_mm=p['h_mm'],degree=p['degree'],
                original_fields=records,accepted_midpoint=p['accepted_midpoint'],midpoint_recomputed=False))
    return {i:fields[i] for i in TARGETS},records,midpoint,own
