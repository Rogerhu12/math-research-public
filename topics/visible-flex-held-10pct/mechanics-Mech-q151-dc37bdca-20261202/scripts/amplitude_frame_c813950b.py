"""Measure the material-equator harmonics of the five prescribed shapes after actual rigid registration."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from time import perf_counter

import numpy as np
from amplitude_free_spline import FreeShell


def harmonics(points, u):
    er=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    p=(points*er).sum(axis=1)
    qx=2*np.mean(p*np.cos(2*u))
    qy=2*np.mean(p*np.sin(2*u))
    return dict(qx_mm=float(qx),qy_mm=float(qy),C_mm=float(np.hypot(qx,qy)),
                alpha_deg=float(.5*np.rad2deg(np.arctan2(qy,qx))))


def run(cache, mesh):
    n,m,k={'L12x16':(12,16,8),'L24x32':(24,32,4)}[mesh]
    shell=FreeShell(cache,'H150',.6,n,m,source_stride=k)
    w=shell.w/shell.w.sum()
    center=w@shell.x0
    target=shell.x0-center
    u=2*np.pi*np.arange(max(256,16*m))/max(256,16*m)
    eq,mat=shell.evaluation_design('shoulder',1,[0.],u)
    rows=[]
    for alpha in (0.,30.,45.,60.,90.):
        x=shell.seed(alpha,1.)
        current=shell.x0+(shell.position_basis@x).reshape(-1,3)
        c=w@current
        covariance=((current-c)*w[:,None]).T@target
        left,sv,right=np.linalg.svd(covariance)
        proper=np.sign(np.linalg.det(left@right))
        rot=(left*np.array([1.,1.,proper]))@right
        aligned=(current-c)@rot+center
        # The returned rotation right-multiplies row vectors.
        ring=eq[0,:,0,:]+(mat[0]@x).reshape(-1,3)
        raw=harmonics(ring,u)
        body=harmonics((ring-c)@rot+center,u)
        delta_alpha=(body['alpha_deg']-alpha+90.)%180.-90.
        gauge_moment=w@np.cross(target,aligned-shell.x0)
        rows.append(dict(prescribed_alpha_deg=alpha,raw=raw,registered=body,
                         registered_minus_C0_mm=body['C_mm']-shell.C0,
                         actual_minus_nominal_alpha_deg=float(delta_alpha),
                         body_yaw_applied_deg=float(np.rad2deg(np.arctan2(rot[0,1],rot[0,0]))),
                         proper_rotation_det=float(np.linalg.det(rot)),
                         registration_singular_values_mm2=sv.tolist(),
                         registered_centroid_error_mm=float(np.linalg.norm(w@aligned-center)),
                         registered_rotational_gauge_mm2=float(np.linalg.norm(gauge_moment)),
                         registered_rotation_row_matrix=rot.tolist()))
    # Reuse the old baseline receipt. Only the production predictor is run now.
    shell.use_tangent_predictor=True
    x0=np.zeros(shell.n)
    shell.reference_hessian
    shell.remember_fixed_minimum(x0)  # the exactly stress-free natural global minimum
    start=perf_counter()
    x,rec=shell.solve(0.,.96,initial=x0)
    elapsed=perf_counter()-start
    ref=Path(__file__).parents[1]/'results/amplitude_c813950b/audits'/f'timing-{mesh}-46921827254-1.json'
    old=json.loads(ref.read_text())['ordinary']
    return dict(mesh=mesh,source_stride=k,quadrature_points=shell.n_points,C0_mm=shell.C0,
                registration=rows,
                production_test=dict(U_J=rec['U_J'],prior_exact_U_J=old['U_J'],
                                     diff_J=rec['U_J']-old['U_J'],seconds=elapsed,
                                     used=rec['tangent_predictor_used'],chords=rec['chord_corrections'],
                                     exact_newton_iterations=rec['exact_newton_iterations'],
                                     dual=rec['projected_gradient_dual_norm'],converged=rec['converged']))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mesh',required=True);p.add_argument('--cache',required=True);p.add_argument('--out',required=True)
    a=p.parse_args()
    obj=run(a.cache,a.mesh)
    obj.update(run_id=os.environ.get('GITHUB_RUN_ID'),source=os.environ.get('GITHUB_SHA'),
               sha256={f:hashlib.sha256(Path(__file__).with_name(f).read_bytes()).hexdigest() for f in
                       ('amplitude_free_spline.py',Path(__file__).name)})
    Path(a.out).write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
    print(json.dumps(obj),flush=True)
    if not obj['production_test']['converged'] or not obj['production_test']['used']:
        raise RuntimeError('Production continuation predictor was not exercised to convergence')
