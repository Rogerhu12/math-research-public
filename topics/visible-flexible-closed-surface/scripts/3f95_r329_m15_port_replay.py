#!/usr/bin/env python3
"""Regenerate the R329 M15 port and print its 54 binary64 coefficients as hex."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys


EXPECTED = {
    'radius': '1088e72efd4c0c430a03fd3d4dae6b7875a8b227b3ae725f6f6028a6bf2c76cf',
    'position': 'd5f358acd72fa0481304edfcf88202f10dbf0991a668d8618b1b655b8254f28d',
    'first': '749a493f0596b8d5abff01dedb1d682ee286a6f1472195354bcc48cc40223508',
    'second': '1724aff6d280f13688fbe7575529513cc53f56290d772e6389400ff4cd8ddc2c',
}
PORT_SHA = '648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65'
SOURCES = {
    '2ecf-prufer-d3-normalized-nodes.mjs': '6e2eae62d8f6ef80c7aece733ef7c535259c38b09bf46a16b65d9d82532fe6cf',
    '2ecf-slow-prufer-packet-tail.mjs': '7c200e062b2b00036050930dc68dad556e3b4b6c9bb51d8b76b7ae52961fde11',
    '2ecf-compact-p32-normal-meridian-design.mjs': 'aca0c2fa7e667b6c100afaa1054c25a8716b37bc826822787ed98686a4265b91',
    '2ecf-prufer-symmetry-harmonic-feedback.py': 'a76f5f9628beb3f4d1c8e0455fea1976d601eb5b653c7c3acfb15f7a298c79af',
    '2ecf-prufer-macro-port.py': 'b9346f29c7f94e1cc9945d19254eb8653f4c27cd371d9d7853810086a00e6561',
    '2ecf-prufer-macro-harmonic-certificate.py': '150a3b88f403752440b80941de78defce4e8b0e2261ae6d9364ca4e47337a492',
}


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--scripts', type=Path, default=Path(__file__).resolve().parent)
    ap.add_argument('--work', type=Path, required=True)
    ap.add_argument('--existing', action='store_true',
                    help='Validate existing d3fine.json, d3m15.npz and d3-port-m15.json')
    a = ap.parse_args()
    for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):
        os.environ[name] = '1'
    import numpy as np
    import scipy
    s, w = a.scripts.resolve(), a.work.resolve()
    w.mkdir(parents=True, exist_ok=True)
    fine, check = w/'d3fine.json', w/'d3check.json'
    field, port = w/'d3m15.npz', w/'d3-port-m15.json'
    def check_sources():
        if any(sha(s/n) != v for n,v in SOURCES.items()):
            raise ValueError('Historical M15 source identity changed')
    def arr_hash(x):
        return hashlib.sha256(np.ascontiguousarray(x, dtype='<f8').view(np.uint8)).hexdigest()
    check_sources()
    if not a.existing:
        if any(p.exists() for p in (fine,check,field,port)):
            raise FileExistsError('Fresh temporary M15 files required')
        # Imported legacy modules also inspect process.argv. Keep argv neutral
        # and pass only the intended two data destinations via the environment.
        js = """
import {writeFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
const {d3Samples} = await import(pathToFileURL(process.env.M15_PRODUCER));
for (const [path, args] of [[process.env.M15_FINE,[20,6,0,200]],
                            [process.env.M15_CHECK,[20,5,.417,253]]])
  writeFileSync(path, JSON.stringify(d3Samples(...args,1.35))+'\\n');
"""
        env = {**os.environ, 'M15_PRODUCER':str(s/'2ecf-prufer-d3-normalized-nodes.mjs'),
               'M15_FINE':str(fine), 'M15_CHECK':str(check)}
        subprocess.run(['node','--input-type=module','-e',js], cwd=w, env=env, check=True)
        check_sources()
    grid = json.loads(fine.read_text())
    radius = np.asarray([r[3] for r in grid['rows']], dtype='<f8')
    rh = arr_hash(radius)
    print(json.dumps({'stage':'M15-radius','radius_hash':rh,'rows':len(radius),
                      'python':platform.python_version(),'numpy':np.__version__,
                      'scipy':scipy.__version__,
                      'node':subprocess.check_output(['node','--version'],text=True).strip()}),flush=True)
    if len(radius)!=13161 or rh!=EXPECTED['radius']:
        raise ValueError('Original M15 physical radial nodes were not reproduced')
    if not a.existing:
        feedback = subprocess.run([sys.executable,str(s/'2ecf-prufer-symmetry-harmonic-feedback.py'),
            str(fine),str(field),'--order','15','--steps','12','--verify',str(check)],
            cwd=w, stdout=subprocess.PIPE, text=True, check=True)
        solve = json.loads(feedback.stdout)
        print(json.dumps({'stage':'M15-feedback','accepted_steps':sum('step' in row for row in solve['hist']),
                          'independent':solve['independent']['metric']}),flush=True)
    with np.load(field, allow_pickle=False) as z:
        hashes = {'radius':rh, **{k:arr_hash(z[name]) for k,name in
                 [('position','delta'),('first','derivative'),('second','second')]}}
    print(json.dumps({'stage':'M15-array-identities','sha256':hashes,
                      'historical_equal':{k:hashes[k]==v for k,v in EXPECTED.items()}}),flush=True)
    if hashes != EXPECTED:
        raise ValueError('Field coefficients differ from the historical R329 M15')
    if not a.existing:
        subprocess.run([sys.executable,str(s/'2ecf-prufer-macro-port.py'),str(fine),
            str(field),str(port),'--scale','.5','--height','.85'],cwd=w,
            stdout=subprocess.PIPE,text=True,check=True)
    raw_hash = sha(port)
    d = json.loads(port.read_text())
    c = np.asarray(d['cylindricalRadialPVA'],dtype=np.float64)
    if (d['certificate']['hashes']!=EXPECTED or d['fundamental']!=3
        or d['physicalScale']!=.5 or d['correctedAxisHeight']!=.85
        or c.shape!=(3,3,6) or not np.all(np.isfinite(c))):
        raise ValueError('The printed mouth does not bind the complete true radial jets')
    print(json.dumps({'stage':'M15-port-identity','sha256':raw_hash,
                      'historical_equal':raw_hash==PORT_SHA}),flush=True)
    if raw_hash!=PORT_SHA:
        raise ValueError('The printed complete M15 port differs from its historical identity')
    print(json.dumps({'stage':'M15-registered-port','port_sha256':raw_hash,
        'field_array_sha256':hashes,'axis_height':.85,'physical_scale':.5,
        'cylindricalRadialPVA_hex':[[[float(x).hex() for x in row] for row in plane]
                                    for plane in c]},separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
