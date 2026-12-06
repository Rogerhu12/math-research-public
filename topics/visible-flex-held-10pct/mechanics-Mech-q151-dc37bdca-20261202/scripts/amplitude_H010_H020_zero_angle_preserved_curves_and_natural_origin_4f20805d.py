"""Read an H.1 or H.2 zero-angle curve with its own preserved natural-A origin."""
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
TARGETS = tuple(i for i in range(25) if i not in (0,12))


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
    require(p['body'] in ('H010','H020') and p['h_mm'] == {'H010':.1,'H020':.2}[p['body']] and p['degree'] == 0,
            'Only the registered H.1 and H.2 zero-angle curves are implemented')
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
        analytic = summary['analytic']
        matching = [v for v in analytic['source_indices'] if v['body'] == p['body'] and v['degree'] == 0]
        require(len(matching) == 1 and analytic['fields'] == 5 and
                analytic['stored_complete_gradients'] == {}, 'Different analytic natural-A archive')
        index = matching[0]
        raw = z.read(index['path'])
        require(len(raw) == index['bytes'] and hashlib.sha256(raw).hexdigest() == index['sha256'],
                'Different original analytic field index')
        rows = json.loads(raw)
        require(len(rows) == 1, 'Repeated analytic origin')
        row = rows[0]
        j = row['shard_row']
        binary = z.read(analytic['numerical'])
        require(len(binary) == analytic['bytes'] and hashlib.sha256(binary).hexdigest() == analytic['sha256'],
                'Different preserved natural-A coefficients')
        with np.load(BytesIO(binary),allow_pickle=False) as arrays:
            x = arrays['x'][j].copy()
            require(x.shape == (2985,) and np.array_equal(x,np.zeros(2985)) and
                    str(arrays['body'][j]) == p['body'] and int(arrays['degree'][j]) == 0 and
                    int(arrays['control_index'][j]) == 0 and
                    radial.digest(x) == row['x_sha256'] == str(arrays['field_sha256'][j]),
                    'The original analytic natural-A state differs')
        require(row['body'] == p['body'] and row['degree'] == row['i'] == 0 and
                row['provenance'] == 'analytic natural A, zero coefficients' and
                abs(row['C_mm']-p['C0_mm']) < 1.e-10, 'Different natural-A origin or amplitude')
        fields[0] = dict(x=x,controls=dict(degree=0,target_mm=p['C0_mm']),
                         source_kind='analytic-natural-A')
        records[0] = dict(**row,index=index,source_archive_id=p['preserved_archive']['archive_id'],
            preserved_member=analytic['numerical'],preserved_member_sha256=analytic['sha256'],
            original_document=dict(ref=p['preservation_summary']['ref'],
                path=str(Path(p['preservation_summary']['path']).parent/index['path']),
                bytes=index['bytes'],sha256=index['sha256']))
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
    midpoint = accepted_midpoint(a,p)
    require(midpoint['h_mm'] == p['h_mm'] and midpoint['degree'] == p['degree'] and
            midpoint['physical_coefficients'] == 3045 and midpoint['measured_fixed_directions'] == 3037 and
            midpoint['source_stationarity'] and midpoint['original_field_reused'] and
            midpoint['actual_field']['x_sha256'] == p['midpoint_3045_x'] and
            abs(midpoint['target_C_mm']-fields[12]['controls']['target_mm']) < 1.e-10 and
            records[12]['x_sha256'] == p['midpoint_2985_parent_x'],
            'Different accepted half-amplitude field or original parent')
    own = shared.document(a,p['own_material_plan'])
    if p['body'] == 'H020':
        origin = document(a,p['accepted_midpoint_origin'])['new_fields']['H150_h020-a0-i12']
        require(origin['field']['x_sha256'] == p['midpoint_3009_x'] and
                origin['parent']['field']['x_sha256'] == records[12]['x_sha256'] and
                midpoint['original_3009_x_sha256'] == origin['field']['x_sha256'] and
                all(midpoint['measured_sources'][tag]['actual_gradient_source']['old_gradient_sha256'] ==
                    origin['source'][tag]['archive']['joined_gradient_sha256'] for tag in ('G3','G5')),
                'Different original H.2 zero-angle half field or same-field forces')
    else:
        old_half = next(item for group in own['groups'] for item in group['fields'] if item['degree'] == p['degree'])
        require(old_half['x_sha256'] == p['midpoint_3009_x'] and
                old_half['previous_x_sha256'] == records[12]['x_sha256'] and
                all(midpoint['measured_sources'][tag]['archive']['field_sha256'] == old_half['x_sha256']
                    for tag in ('G3','G5')), 'The accepted material midpoint belongs to another original curve')
    radial.save(a.out/'original_fixed_curve_fields.json',dict(body=p['body'],h_mm=p['h_mm'],degree=p['degree'],
                original_fields=records,accepted_midpoint=p['accepted_midpoint'],midpoint_recomputed=False))
    return {i:fields[i] for i in TARGETS},records,midpoint,own

def analytic_natural_summary(p,records,model,off,A,metrics):
    """Reuse the natural reference exactly; no quadrature or optimizer is called."""
    x = np.zeros(3045)
    require(p['degree'] == 0 and model.h == p['h_mm'] and model.scale == 1 and model.size == 3045 and
            np.max(abs(off-np.array([p['C0_mm'],0.]))) < 1.e-8 and A.shape == (2,3045) and
            records[0]['provenance'] == 'analytic natural A, zero coefficients',
            'Different natural metric, amplitude or unconstrained coefficient origin')
    obs = {key:0. for key in metrics}
    obs['C_mm'] = p['C0_mm']
    compared = {key:([0.,0.,True,False] if key == 'C_mm' else [0.,None,None,True])
                for key in metrics}
    return dict(C_mm=p['C0_mm'],x=radial.digest(x),stationary=True,reused=True,iterations=0,
        spaces=[2985,3045],G5=obs,spatial_G5=compared,quadrature=compared,
        file=records[0]['original_document'],source_kind='analytic-natural-A',
        new_integrations=0,scope='The reference embedding has zero Koiter strain and energy. Zero denominators are marked, not assigned a relative-convergence pass.')

def accepted_midpoint(a,p):
    original = document(a,p['accepted_midpoint'])
    if p['body'] == 'H010':
        return original
    work = document(a,p['accepted_midpoint_work'])
    require(p['h_mm'] == .2 and p['degree'] == 0 and work['h_mm'] == .2 and work['degree'] == 0 and
            original['source_stationarity'] and original['old_field_reused'] and
            original['registered_native_and_source_midpoints'] == 36 and
            original['old_and_new_natural_chart']['fixed_C_S']['rank'] == 36 and
            original['original_x_sha256'] == work['x_sha256'] == p['midpoint_3009_x'] and
            original['measured_field']['x_sha256'] == p['midpoint_3045_x'],
            'Different accepted H.2 zero-angle material comparison')
    # This is a format adapter for the already accepted original response.
    # It does not create a new source measurement or a shared-sweep provenance.
    rules = {}
    for tag in ('G3','G5'):
        item = work['source_results'][tag]['source']
        require(item['cursor'] == (328 if tag == 'G3' else 556) and
                item['sha256'] == original['rule_sources'][tag]['actual_gradient_source']['actual_36_work_file'] and
                item['old_gradient_sha256'] == original['rule_sources'][tag]['actual_gradient_source']['old_gradient_sha256'],
                'Different actual half-field source ownership')
        rules[tag] = item['rule']
    return dict(contract=original['contract'],degree=0,h_mm=.2,target_C_mm=original['fixed_C_mm'],
        actual_field=original['measured_field'],measured_sources=original['rule_sources'],
        measured_fixed_directions=3037,physical_coefficients=3045,
        source_stationarity=original['source_stationarity'],original_field_reused=original['old_field_reused'],
        correction_iterations=original['correction_iterations'],displacement_spaces=[3009,3045],
        held_and_midpoint_comparison=original['old_to_new'],between_two_integrations=original['between_rules'],
        original_3009_x_sha256=original['original_x_sha256'],original_source_rules=rules,
        original_response=p['accepted_midpoint'],scope='Read-only format adaptation of the accepted original H.2 zero-degree half-amplitude source response.')
