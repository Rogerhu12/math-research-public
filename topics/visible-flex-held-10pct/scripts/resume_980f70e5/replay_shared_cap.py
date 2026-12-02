"""Build the signed common port and complete marked cap from the previous level and the fixed selected controls."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

from arc_port_lift_trial import H


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def attach(source, port, left_indices, result):
    with np.load(source) as data:
        cap = {k: data[k] for k in data}
    with np.load(port) as published:
        assert all(np.array_equal(published[k], cap[k]) for k in ('odd', 'even'))
        k = cap['knots']
        rs = float(cap['rs'])
        assert k[-1] == published['radius'] and rs == published['radius_s']
        factor = rs**np.arange(3)[:, None]
        shoulder = published['jets']*factor
        represented = shoulder/factor
    J = cap['jets']
    delta = represented-J[:, :, -1]
    for b, ix in enumerate(left_indices):
        left = k[ix]
        width = k[-1]-left
        t = np.clip((k-left)/width, 0, 1)
        for d in range(3):
            correction = np.where(k < left, 0., width**(b-d)*H[b].deriv(d)(t))
            J[d] += correction[None, :]*delta[b, :, None]
    J[:, :, -1] = represented
    cap['terminal_shoulder'] = shoulder
    np.savez_compressed(result, **cap)
    meta = read(source.with_suffix('.json'))
    meta.update(arrays=sha(result),prior=sha(source),new_common_finite_port=sha(port),
                new_common_raw=read(port.with_suffix('.json'))['raw'],
                source=sha(Path(__file__)),
                cap_endpoint='The exact final physical cap radial jets are P. The stored Hermite endpoint is adjusted to P using the three end cardinal polynomials on the last span.')
    result.with_suffix('.json').write_text(json.dumps(meta, indent=2)+'\n')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('prior', 'field', 'geometry', 'seed', 'core-base', 'out'):
        p.add_argument('--'+key, type=Path, required=True)
    p.add_argument('--scripts', type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument('--parameters', type=Path, default=Path(__file__).resolve().parent/'parameters/keep-shared-cap')
    p.add_argument('--build-only', action='store_true')
    a = p.parse_args()
    here = Path(__file__).resolve().parent
    scripts = a.scripts.resolve()
    dirs = [here, scripts/'resume_980f70e5',scripts/'resume_a1252693/geometry',
            scripts/'resume_a1252693/twofold',scripts/'resume_a1252693/tail',
            scripts/'resume_605683e0/regular_prefix', scripts/'resume_closed',scripts]
    env = {**os.environ, 'PYTHONPATH':os.pathsep.join(map(str,dirs))+os.pathsep+os.environ.get('PYTHONPATH',''),
           'OPENBLAS_NUM_THREADS':'1', 'OMP_NUM_THREADS':'1'}
    def run(name,*args):
        source = next(d/(name+'.py') for d in dirs if (d/(name+'.py')).is_file())
        subprocess.run([sys.executable,str(source),*map(str,args)],env=env,check=True)
    ctl = read(a.parameters/'controls.json')
    raw = a.parameters/'raw-100.json'
    assert sha(a.prior)==ctl['prior'] and sha(raw)==ctl['raw']
    a.out.mkdir(parents=True, exist_ok=True)
    step = a.out/'step.npz'
    nums = lambda row: np.array([float.fromhex(v) for v in row])
    np.savez_compressed(step, cap=ctl['prior'],coeff=np.array([nums(v) for v in ctl['coeff']]),
                        knots=nums(ctl['knots']),components=ctl['components'],frequencies=ctl['frequencies'])
    free = a.out/'free.npz'
    port = a.out/'port.npz'
    cap = a.out/'cap.npz'
    run('realize_free_cap','--cap',a.prior,'--correction',step,'--out',free.with_suffix('.json'))
    run('new_port','--raw',raw,'--cap',a.prior,'--field',a.field,'--out',port.with_suffix('.json'))
    assert sha(free)==ctl['free'] and sha(port)==ctl['port']
    attach(free,port,ctl['collar_left_indices'],cap)
    assert sha(cap)==ctl['cap']
    if a.build_only:
        return
    cert = a.out/'cert.json'
    old = a.out/'old-point.json'
    shape = a.out/'shape.json'
    run('cap_point_gram','--cap',a.prior,'--field',a.field,'--geometry',a.geometry,'--radius','.28629046484752085',
        '--angle-pi','.690104166666667','--out',old)
    run('shared_cap_spectrum','--cap',cap,'--field',a.field,'--geometry',a.geometry,'--port',port,'--raw',raw,
        '--seed',a.seed,'--core-base',a.core_base,'--quarter','512','--goal','1.8e-8','--depth','5','--out',cert)
    run('shared_cap_geometry','--cap',cap,'--certificate',cert,'--port',port,'--seed',a.seed,
        '--quarter','384','--levels','1','--out',shape)
    assert read(cert)['whole_continuous_cap_metric']<read(old)['spectral_norm'][0]
    assert read(shape)['positive']
    print({k:sha(a.out/k) for k in ('cap.npz','port.npz','old-point.json','cert.json','shape.json')})


if __name__=='__main__':
    main()
