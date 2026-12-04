"""Read the signed 4096-angle pressure-patch equilibrium and its two independent shell rules."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np


def require(test, text):
    if not test:
        raise ValueError(text)


def raw(a):
    return sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def receive(plan, archive, manifest):
    q = plan['anchor']
    disk = archive.read_bytes()
    require(len(disk) == q['zip_bytes'] and sha256(disk).hexdigest() == q['zip_sha256'], 'Different workflow archive')
    with ZipFile(BytesIO(disk)) as z:
        data = manifest.read_bytes()
        require(sha256(data).hexdigest() == q['receipt_sha256'], 'Different workflow manifest')
        r = json.loads(data)
        require(r['run_id'] == str(q['run']) and r['case'] == q['case'] and r['source_sha'] == q['source_sha']
                and r['solver_step'] == q['producer_solver_step'] and r['script_sha256'] == q['producer_sha256'],
                'Different producing calculation')
        def member(k):
            value = z.read(k)
            require(len(value) == r['outputs'][k]['bytes'] and
                    sha256(value).hexdigest() == r['outputs'][k]['sha256'] == q['members'][k], 'Different archive member '+k)
            return value
        s = json.loads(member('angular_summary.json'))
        p = json.loads(member('progress.json'))
        spec = json.loads(member('spectrum4096.json'))
        ind = json.loads(member('indentation4096.json'))
        with np.load(BytesIO(member(q['endpoint'])), allow_pickle=False) as a:
            x, d, meta = a['x'], a['d'], json.loads(a['metadata'].item())
        f = s['final']
        require(s['endpoint'] == p['file'] == q['endpoint'] and s['endpoint_sha256'] == p['state_sha256'] == q['endpoint_sha256']
                and (x.shape,d.shape) == ((3003,),(2,)) and np.all(d>0) and np.array_equal(d,f['finger_travel_mm'])
                and raw(x) == f['x_sha256'] == p['x_sha256'] == q['x_sha256'] == ind['x_sha256']
                and raw(d) == f['d_sha256'] == p['d_sha256'] == q['d_sha256'] == ind['finger_travel_sha256']
                and f == meta['observed'] == p['observed'] and s['plan_sha256'] == q['producer_plan_sha256']
                and s['producer_sha256'] == q['producer_sha256']
                and s['stage'] == 'complete' and f['source_rule'] == 'g5t4096' and s['matched_face_grid'] == [48,512],
                'Different source equilibrium, two spring travels or common strain readback')
        def vector(description, length, prefix=''):
            key = prefix+description['path']
            with np.load(BytesIO(member(key)),allow_pickle=False) as a:
                v = a['values'].copy()
            require(v.shape==(length,) and raw(v)==description['raw_sha256'] and
                    r['outputs'][key]['sha256']==description['npz_sha256'],'Different force component '+key)
            return v
        fields = {k: vector(s['state_arrays'][k], n) for k,n in
                  (('shell_gradient',3003),('contact_gradient',3003),('contact_travel_gradient',2),('spring_gradient',2),('projected_total',2999))}
        require(np.array_equal(d,fields['spring_gradient']) and np.array_equal(-fields['contact_travel_gradient'],f['finger_N'])
                and np.array_equal(fields['projected_total'][-2:], d+fields['contact_travel_gradient'])
                and float(np.max(abs(fields['projected_total']))) == f['projected_inf'], 'Different terminal force balance')
        for k in ('g3t4096','g5t8192'):
            v = s['independent'][k]
            vector(v['shell_gradient'],3003,'independent_work/'+k+'/')
            a = v['observed']
            require(a['x_sha256']==raw(x) and a['d_sha256']==raw(d) and a['source_rule']==k and
                    a['operator_identity']==f['operator_identity'], 'Different field for independent work '+k)
        eig = np.asarray(spec['spectrum']['sorted_eigenvalues'])
        require(spec['owner']==[raw(x),raw(d),f['operator_identity']] and eig.shape==(2999,) and np.all(np.diff(eig)>=0)
                and eig[0]==s['spectrum_head']['active_side_lowest'] and s['spectrum_sha256']==q['members']['spectrum4096.json'],
                'Different 2999-coordinate tangent')
        return dict(origin=q,previous=s['old'],actual=f,source_adjacent=s['adjacent_source_equilibria'],
                    independent_source=s['independent'],face_grid=s['matched_face_grid'],face_adjacent=s['face_adjacent'],
                    same_field_face_axes=s['face_sampling'],peak_coordinates=s['peak_coordinates'],
                    opening_resultant_and_pressure=s['finger_vectors'],fingertips=s['fingers'],equator=s['equator'],
                    local_skin_depth=ind,reference_material_derivative_hashes={k:raw(v) for k,v in fields.items()},
                    spectrum=s['spectrum_head'],same_state_classification=s['effective_classification'],
                    new_equilibrium_solves=0,scope='One outgoing 270-degree compliant/free field. The retained pressure modes and newly requested direct material phases are distinct displacement directions.')


if __name__ == '__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','archive','manifest','out'):
        ap.add_argument('--'+key,type=Path,required=True)
    a=ap.parse_args()
    result=receive(json.loads(a.plan.read_bytes()),a.archive,a.manifest)
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n',encoding='utf-8')
