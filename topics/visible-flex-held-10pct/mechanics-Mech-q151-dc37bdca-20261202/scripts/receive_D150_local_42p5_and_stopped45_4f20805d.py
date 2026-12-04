"""Read D150's actual 40, 42.5, 45 degree ancestry and the two new material fields."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_sha(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as stream:
        for chunk in iter(lambda: stream.read(2**20), b''):
            digest.update(chunk)
    return digest.hexdigest()


def require(valid, why):
    if not valid:
        raise ValueError(why)


def read_fields(raw, spec, register):
    """The official manifest signs each member. Check the internal coefficient and force identities."""
    files = spec['members']
    def read(name):
        data = raw(name)
        require(sha(data) == files[name], 'Member checksum differs '+name)
        return data
    def doc(name):
        return json.loads(read(name))
    identity = doc('local_window_identity.json')
    summary = doc('local_transition/summary.json')
    require(identity['parent'] == register['parent'] and
            identity['degrees'] == register['local_degrees'] == [40., 42.5, 45.] and
            summary['contract'] == identity['contract'] and
            not summary['two_increment_local_history_complete'] and
            [r['degree'] for r in summary['actual_rows']] == [40.,42.5],
            'Wrong source window or accepted prefix')
    parent = {k: identity['parent'][k] for k in ('index','degree','node_contract','field','document_sha256')}
    pointers = []
    for index, degree in enumerate((42.5,45.), start=1):
        stem = f'local_transition/points/cycle_{index:03d}/'
        point = doc(stem+'point_result.json')
        progress = doc(stem+'progress.json')
        node = point['node_contract']
        field = point['field']
        require(point['index'] == index and point['degree'] == degree and
                point['size'] == 'D150' and point['scale'] == register['scale'] and
                point['h_mm'] == .6 and point['n_coeff'] == 3009 and
                point['control'] == dict(degree=degree,target_mm=None) and
                point['contract'] == identity['contract'] and progress['contract'] == node and
                point['actual_previous_parent'] == progress['actual_previous_parent'] == parent and
                progress['field'] == field and progress['status'] == point['G3_status'] and
                point['source_stationarity_both'] == (index == 1),
                'Different material history, field, control or stationarity')
        require(files[field['member']] == field['npz_sha256'], 'Wrong field container')
        with np.load(io.BytesIO(read(field['member'])), allow_pickle=False) as n:
            x = n['x'].copy()
            require(str(n['contract'].item()) == node and int(n['iteration'].item()) == field['iteration'],
                    'Different field identity')
        require(x.shape == (3009,) and np.isfinite(x).all() and
                sha(np.ascontiguousarray(x).tobytes()) == field['x_sha256'], 'Different coefficients')
        witness = progress['sample_witness']
        require(witness['x_sha256'] == field['x_sha256'] and
                sha(read(witness['file'])) == witness['sha256'], 'Wrong six-jet witness')
        force = {}
        for tag in ('G3','G5'):
            f = point[tag+'_force']
            require(f['x_sha256'] == field['x_sha256'] and f['contract'] == node and
                    files[f['member']] == f['npz_sha256'] and
                    point[tag]['stationarity_pass'] == (index == 1) and
                    point[tag]['stationarity_gate'] == register['stationarity_gate'],
                    'Wrong source or stationary flag '+tag)
            with np.load(io.BytesIO(read(f['member'])), allow_pickle=False) as n:
                force[tag] = n['g'].copy()
            g = force[tag]
            require(g.shape == x.shape and np.isfinite(g).all() and
                    sha(np.ascontiguousarray(g).tobytes()) == f['g_payload_sha256'], 'Wrong gradient '+tag)
        pointers.append((point,progress,x,force))
        parent = dict(index=index,degree=degree,field=field,node_contract=node,
                      document_sha256=files[stem+'point_result.json'])
    require(pointers[-1][0]['G3_status'] == 'G3_line_search_stalled' and
            summary['stop']['document_sha256'] == parent['document_sha256'] and
            pointers[0][0]['source_quadrature']['energy_force_amplitude_2pct'] and
            all(v['passes_fine_2pct'] for v in pointers[0][0]['source_quadrature']['all_observables'].values()),
            'The physical stop or accepted source comparison changed')
    return identity, pointers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for k in ('plan','manifest','zip','out','base'):
        parser.add_argument('--'+k,type=Path,required=True)
    a = parser.parse_args()
    p = json.loads(a.plan.read_bytes())
    name, checksum = p['fine_history_parameters']
    require(file_sha(a.base/name) == checksum, 'Different original fine control plan')
    registry = json.loads((a.base/name).read_bytes())
    spec = p['fine_source']
    mf = json.loads(a.manifest.read_bytes())
    require(file_sha(a.manifest) == spec['manifest_sha256'] and
            file_sha(a.zip) == spec['producer'].split('/')[-1] and
            mf['source_sha'] == spec['source_revision'] and mf['solver_step']=='success' and
            mf['script_sha256']==spec['entry_sha256'] and checksum in mf['job']['args'] and
            all(mf['outputs'][k]['sha256']==v for k,v in spec['members'].items()),
            'Different original producer or archive')
    with zipfile.ZipFile(a.zip) as archive:
        identity, rows = read_fields(archive.read,spec,registry)
    summary = dict(fine_source=spec,local_window_identity=identity,
        accepted_42p5=rows[0][0],stopped_45=rows[1][0],
        accepted_controls_including_inherited_40=[40.,42.5],
        coarse_fine_45_comparison_completed=False)
    a.out.write_text(json.dumps(summary,ensure_ascii=False,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
