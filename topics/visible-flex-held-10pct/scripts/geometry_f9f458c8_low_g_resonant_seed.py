#!/usr/bin/env python3
"""Make the slow36 small-positive-G resonance seed with the unmodified native flow."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import numpy as np


def resonant_seed(model, physical_delta=.07491260457701587, nodes=401):
    from fixed_metric_mode3_bvp import merge_profile_mesh
    p = np.zeros(model.M)
    p[0] = physical_delta - model.cfg['delta']
    inlet = np.asarray(model.initial(p), dtype=float).copy()
    summary = model._core.summary()
    phys = np.asarray(summary['coefficients'], dtype=float)
    gap = float(summary['gauge_current'])
    if model.fixed or model.M != 24 or model.q != .012 or model.warp_q != .012:
        raise ValueError('Use the original 24-mode plain-design units for the slow36 input')
    if summary['core_kind'] != 'plain_planar_support_in_odd_sum_gauge' or not np.all(phys[1:] == 0) or phys[0] != gap or gap <= 0:
        raise ValueError('The seed requires a positive pure physical first harmonic in the actual gauge')
    flow = model.flow(p[0])
    ray = flow.backward_line()
    t = merge_profile_mesh(np.linspace(0., 1., nodes), model.chart_breaks)
    s, _ = model.chart(t, p[0])
    station = np.asarray(s, float).copy()
    if abs(station[0]) > 1e-14 or abs(station[-1] - flow.end) > 5e-14 * max(1.,flow.end):
        raise ValueError('Actual physical radial endpoints disagree')
    station[0], station[-1] = 0., flow.end
    fg = np.zeros((2, len(station)))
    assigned = np.zeros(len(station), dtype=bool)
    for j, (lo, hi, sol, scale) in enumerate(ray.segments):
        hit = (station >= lo) & ((station < hi) if j + 1 != len(ray.segments) else (station <= hi))
        if np.any(hit):
            fg[:, hit] = sol(station[hit]) * math.exp(scale-ray.logscale) / ray.core[0]
            assigned[hit] = True
    if not assigned.all() or not np.isfinite(fg).all():
        raise ValueError('The complete original stable line did not cover the seed mesh')
    angular = max(2048, 128 * model.M)
    basis = flow.basis(angular)[0]
    y = np.empty((model.n,len(t)))
    for i in range(0, len(t), 8):
        sl = slice(i,i+8)
        theta = flow.geo(station[sl],angular)['theta']
        er = np.stack((np.cos(theta),np.sin(theta),np.zeros_like(theta)),axis=-1)
        et = np.stack((-np.sin(theta),np.cos(theta),np.zeros_like(theta)),axis=-1)
        co, sn = np.cos(3*theta),np.sin(3*theta)
        shape = fg[0,sl,None,None]*(co[...,None]*er-sn[...,None]*et/3)
        shape[:,:,2] += fg[1,sl,None]*co
        y[:,sl] = gap / model.q * flow.project(shape,basis)
    # This is the original inlet taper. Its mismatch is measured before replacing
    # it by the exact physical core and the original exact high-frequency lift.
    difference = inlet - y[:,0]
    cutoff = (flow.Tu if flow.direction == 'outward' else flow.Td)/2
    y += difference[:,None] * np.maximum(0.,1.-station/cutoff)[None,:]**3
    y[:,0] = inlet
    bc = model.bc(y[:,0],y[:,-1],p)
    report = dict(actual_delta=physical_delta,design_base_delta=model.cfg['delta'],additive_delta=p[0],
                  physical_positive_gauge=gap,q_scale=model.q,nodes=len(t),projection_angular=angular,
                  actual_ray_core=list(map(float,ray.core)),actual_ray_inlet_g_over_f=float(ray.core[1]/ray.core[0]),
                  actual_physical_terminal_linear_line=list(map(float,fg[:,-1])),
                  physical_inlet_correction_inf=float(model.q*np.max(abs(difference))),
                  inlet_bc_inf=float(np.max(np.abs(bc[:model.n]))),terminal_weighted_inf=float(np.max(np.abs(bc[model.n:]))),
                  terminal_physical_inf=float(np.max(np.abs(bc[model.n:]*model.bcweights))),accepted_original_bvp=False)
    return t,y,p,np.asarray(model.pscale).copy(),report


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('options',type=Path)
    ap.add_argument('outdir',type=Path)
    ap.add_argument('--physical-delta',type=float,default=.07491260457701587)
    args=ap.parse_args()
    from resume_f9f458c8_newton import make_model
    cfg=json.loads(args.options.read_text())
    model=make_model(cfg['options'])
    t,y,p,scale,report=resonant_seed(model,args.physical_delta)
    args.outdir.mkdir(parents=True,exist_ok=False)
    dest=args.outdir/'unaccepted-resonance-seed.npz'
    np.savez_compressed(dest,x=t,y=y,p=p,pscale=scale)
    report['seed_sha256']=hashlib.sha256(dest.read_bytes()).hexdigest()
    (args.outdir/'resonance-seed.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps(report,allow_nan=False))

if __name__ == '__main__':
    main()
