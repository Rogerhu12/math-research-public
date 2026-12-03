"""Test the original angular interpolation against direct q151 six-jet source evaluations."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import time
for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'
import numpy as np


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model-dir', type=Path, required=True)
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--cache', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    sys.path.insert(0, str(args.model_dir.resolve()))
    from q151_geometry import Q151Geometry
    from q151_ritz import L, R, components
    plan = json.loads(args.plan.read_text())
    for folder, expected in ((args.model_dir, plan['script_sha256']),
                             (args.model_dir.resolve().parents[1]/'scripts', plan['upstream_geometry_imports_sha256']),
                             (args.cache, plan['input_sha256'])):
        if any(sha(folder/k)!=v for k,v in expected.items()):
            raise ValueError(f'Source hash mismatch in {folder}')
    geometry = Q151Geometry.from_cache(args.cache)
    u = np.array(plan['probe_u_rad'])
    angles = list(np.arange(2.5,180,2.5)) + plan['heldout_angles_deg']
    counts = [128,256,512]
    worst = {n:{'relative_sixjet':0.} for n in counts}
    start = time.monotonic()
    for side in (-1,1):
        for chart,extent in (('shoulder', L),('cap', R)):
            q = extent*np.array(plan['probe_q_fractions'])
            scale = 150/geometry.height
            natural = np.asarray(geometry.jets(chart,q,u,side=side))*scale
            samples = []
            for n in counts:
                v = np.arange(n)*2*np.pi/n
                base = np.asarray(geometry.jets(chart,q,v,side=side))*scale
                samples.append(np.fft.fft(components(base,v),axis=2)/n)
            for degrees in angles:
                a = np.deg2rad(degrees)
                ref = np.asarray(geometry.jets(chart,q,u,alpha=a,side=side))*scale - natural
                den = np.linalg.norm(ref)
                for n, spec in zip(counts,samples):
                    k = np.fft.fftfreq(n,1/n)
                    z = np.einsum('jrkc,ku->jruc',spec,np.exp(1j*k[:,None]*(u[None,:]-a)),optimize=True).real
                    field = components(z,u,True)-natural
                    err = float(np.linalg.norm(field-ref)/den)
                    if err>worst[n]['relative_sixjet']:
                        worst[n] = dict(relative_sixjet=err,chart=chart,side=side,angle_deg=degrees,
                                        absolute_sixjet_norm_mm=float(np.linalg.norm(field-ref)),displacement_norm_mm=float(den))
    doc = dict(schema='q151-contact-source-angular-sampling-v1',elapsed_s=time.monotonic()-start,
               angles_deg=angles,source_counts=counts,checks_per_count=4*len(angles),worst=worst,
               tolerance=plan['relative_tolerance'],passed={n:v['relative_sixjet']<plan['relative_tolerance'] for n,v in worst.items()},
               code_sha256=sha(__file__),plan_sha256=sha(args.plan),model_file_sha256=plan['script_sha256'],
               upstream_sha256=plan['upstream_geometry_imports_sha256'],input_sha256=plan['input_sha256'],
               native_basis_changed=False,equilibria_solved=0)
    args.out.write_text(json.dumps(doc,indent=2)+'\n')
    print(worst,flush=True)


if __name__=='__main__':
    main()
