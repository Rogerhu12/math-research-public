"""Time one neighboring free-shell load step and its exact KKT tangent on the pilot meshes."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import resource
from time import perf_counter

import numpy as np

from amplitude_free_spline import FreeShell


def benchmark(cache, mesh):
    settings = {'L12x16':(12,16,8),'L24x32':(24,32,4)}
    n, m, k = settings[mesh]
    begin = perf_counter()
    shell = FreeShell(cache,'H150',.6,n,m,quad=4,source_stride=k)
    out = dict(mesh=mesh,source_stride=k,unknowns=shell.n,points=shell.n_points,
               build_sec=perf_counter()-begin)
    log = []
    true_H = shell.hessian
    orig_point = shell._point
    def measured(x):
        point_time = [0.]
        def point(*args,**kwargs):
            start = perf_counter()
            v = orig_point(*args,**kwargs)
            point_time[0] += perf_counter()-start
            return v
        shell._point = point
        start = perf_counter()
        try:
            H = true_H(x)
        finally:
            shell._point = orig_point
        log.append(dict(sec=perf_counter()-start,nodal_sec=point_time[0],nnz=H.nnz))
        return H
    shell.hessian = measured
    x0 = np.zeros(shell.n)
    start = perf_counter()
    shell.reference_hessian
    out['reference_H_sec'] = perf_counter()-start
    start = perf_counter()
    kkt = shell._reference_solve
    out['reference_LU_sec'] = perf_counter()-start
    out['prescribed_quadrature'] = shell.quadrature_audit()
    start = perf_counter()
    shell.value(x0)
    out['energy_gradient_sec'] = perf_counter()-start
    fraction = .96
    target = shell.target(0.,fraction)
    projected = shell._orth_correct@target
    predicted = kkt.solve(np.r_[np.zeros(shell.n),target])[:shell.n]
    predicted += shell._orth_correct@(target-shell.constraints@predicted)
    def sample(x):
        f,g = shell.value(x)
        return dict(U_J=f/1000,dual=shell._residual(g)[0],constraint_inf=float(np.max(np.abs(shell.constraints@x-target))))
    out['euclidean_initial'] = sample(projected)
    out['predictor_initial'] = sample(predicted)
    # Hold the pre-existing natural tangent for at most three corrections.
    # Every trial uses the full nonlinear energy, constraints and true gradient.
    start = perf_counter()
    cur = predicted.copy()
    chord = []
    for _ in range(3):
        f,g=shell.value(cur)
        if shell._residual(g)[0]<=2e-5:
            break
        d=kkt.solve(np.r_[-g,np.zeros(8)])[:shell.n]
        slope=g@d
        for j in range(10):
            step=2.**(-j)
            trial=cur+step*d
            trial+=shell._orth_correct@(target-shell.constraints@trial)
            ft=shell.value(trial)[0]
            if slope<0 and ft<=f+1e-4*step*slope:
                cur=trial
                break
        else:
            break
        chord.append(sample(cur))
    out['chord_states']=chord
    neval=len(log)
    xc,rc=shell.solve(0.,fraction,initial=cur,maxiter=12)
    out['predictor_with_polish']=dict(seconds=perf_counter()-start,new_H=len(log)-neval,iterations=rc['iterations'],
                                     U_J=rc['U_J'],dual=rc['projected_gradient_dual_norm'],converged=rc['converged'])
    start=perf_counter()
    neval=len(log)
    xb,rb=shell.solve(0.,fraction,initial=x0,maxiter=12)
    out['ordinary']=dict(seconds=perf_counter()-start,new_H=len(log)-neval,iterations=rb['iterations'],
                         U_J=rb['U_J'],dual=rb['projected_gradient_dual_norm'],converged=rb['converged'])
    dx=(shell.position_basis@(xc-xb)).reshape(-1,3)
    out['difference']=dict(U_J=rc['U_J']-rb['U_J'],force_N=rc['dU_dC_N']-rb['dU_dC_N'],
                           position_max_mm=float(np.linalg.norm(dx,axis=1).max()),
                           face_peak_pct=rc['face_peak_pct']-rb['face_peak_pct'])
    out['all_exact_H']=log
    out['peak_rss_MiB']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
    out['wall_sec']=perf_counter()-begin
    return out


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mesh',required=True,choices=['L12x16','L24x32'])
    p.add_argument('--cache',required=True);p.add_argument('--out',required=True)
    a=p.parse_args()
    out=benchmark(a.cache,a.mesh)
    files=['amplitude_free_spline.py',Path(__file__).name]
    out.update(source=os.environ.get('GITHUB_SHA'),run_id=os.environ.get('GITHUB_RUN_ID'),
               sha256={f:hashlib.sha256(Path(__file__).with_name(f).read_bytes()).hexdigest() for f in files})
    Path(a.out).write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
    print(json.dumps(out),flush=True)
