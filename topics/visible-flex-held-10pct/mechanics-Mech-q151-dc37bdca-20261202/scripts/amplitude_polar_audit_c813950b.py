"""Check the six polar-cap body gauges with raw source fields and rigid variations."""
import argparse
import hashlib
import json
import os
from pathlib import Path

import numpy as np
from scipy.special import roots_legendre

from amplitude_free_spline import FreeShell
from amplitude_frame_c813950b import harmonics


def direct_gauge(model, alpha):
    z,w=roots_legendre(22)
    r=(1+z)*model.geometry.R/2
    # Fixed material r dr du; independent quadrature and offset angular grid.
    wr=w*(1+z)/2
    u=(np.arange(320)+.27)*2*np.pi/320
    tangent=np.c_[-np.sin(u),np.cos(u),np.zeros_like(u)]
    radial=np.c_[np.cos(u),np.sin(u),np.zeros_like(u)]
    pts=[];R=T=0.
    for side in (1,-1):
        y=model.length*model.geometry.jets('cap',r,u,side=side,alpha=np.deg2rad(alpha))[0]
        pts.append(np.einsum('q,quc->c',wr,y)/len(u))
        T+=.5*np.einsum('q,quc,uc->',wr,y,tangent)/len(u)
        R+=.5*np.einsum('q,quc,uc->',wr,y,radial)/len(u)
    chord=pts[0]-pts[1]
    ring=model.length*model.geometry.jets('shoulder',np.array([0.]),u,alpha=np.deg2rad(alpha))[0][0]
    return np.r_[.5*(pts[0]+pts[1]),chord[:2],T],chord[2],R,harmonics(ring,u)


def audit(cache):
    m=FreeShell(cache,'H150',.1,8,12,quad=4,family_order=24,frame='polar_caps')
    def rigid_modes():
        rigid=np.zeros((m.n,6))
        ids=np.arange((m.n-m.n_extra)//3)
        constants=np.r_[0,ids[3:-3],ids[-3]]
        for i in range(3):
            rigid[3*constants+i,i]=1
            rigid[-3+i,3+i]=1
        return rigid
    rigid=rigid_modes()
    h=m.reference_hessian
    g0,z0,r0,ring0=direct_gauge(m,0.)
    rows=[]
    for alpha in (0.,3.75,7.5,15.,27.1234567,30.,45.,60.,75.,90.,113.314159,167.89,180.):
        gauges,z,R,ring=direct_gauge(m,alpha)
        seed=m.seed(alpha,1.)
        computed=m.polar_frame_record(seed)
        e=np.array([np.cos(2*np.deg2rad(alpha)),np.sin(2*np.deg2rad(alpha))])
        source=np.array([ring['qx_mm'],ring['qy_mm']])
        approx=m.q0+m.A@seed
        rows.append(dict(alpha_deg=alpha,raw_gauge_relative_to_natural_inf_mm=float(np.max(abs(gauges-g0))),
                         raw_ring_error_mm=float(np.linalg.norm(source-ring0['C_mm']*e)),
                         Fourier_gauge_inf_mm=float(np.max(abs(m.G@seed))),
                         Fourier_ring_error_mm=float(np.linalg.norm(approx-m.C0*e)),
                         chord_z_source_mm=float(z),radial_mean_source_mm=float(R),
                         frame_proper=bool(computed['frame_proper']),rank=computed['rigid_orbit_rank']))
    natural=m.polar_frame_record(np.zeros(m.n))
    # Remove the six gauge components from an asymmetric north-pole z trial.
    # It remains an admissible change of the polar separation.
    v=np.zeros(m.n);v[m.n-m.n_extra-9+2]=1.
    v-=rigid@np.linalg.solve(m.G@rigid,m.G@v)
    migrated=m.polar_frame_record(v)
    delta=migrated['polar_chord_z_mm']-natural['polar_chord_z_mm']
    rotation_projection=float(np.max(np.abs(rigid.T@(h@rigid))))
    obs=dict(model=m.basis_signature,frame=m.frame,model_h_mm=m.h_mm,states=rows,
             gauge_rank=int(np.linalg.matrix_rank(m.G@rigid)),six_orbit_singular_values=natural['rigid_orbit_singular_values'],
             rigid_stiffness_max_abs=rotation_projection,change_polar_separation_mm=float(delta),
             separation_trial_gauge_inf_mm=float(np.max(abs(m.G@v))),independent_natural_chord_mm=float(z0),
             independent_natural_radial_mean_mm=float(r0),natural_energy_Nmm=m.value(np.zeros(m.n))[0])
    checks=dict(raw_all_sampled_gauges=max(r['raw_gauge_relative_to_natural_inf_mm'] for r in rows)<5e-11,
                raw_all_sampled_ring=max(r['raw_ring_error_mm'] for r in rows)<5e-11,
                Fourier_gauges=max(r['Fourier_gauge_inf_mm'] for r in rows)<5e-11,
                Fourier_ring=max(r['Fourier_ring_error_mm'] for r in rows)<5e-11,
                six_rigid_modes=obs['gauge_rank']==6 and rotation_projection<2e-7,
                proper=all(r['frame_proper'] and r['rank']==6 for r in rows),
                free_polar_separation=abs(delta)>.01 and obs['separation_trial_gauge_inf_mm']<1e-12,
                exact_natural=abs(obs['natural_energy_Nmm'])<1e-16)
    return dict(audit=obs,checks={k:bool(v) for k,v in checks.items()},passed=bool(all(checks.values())))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--cache',required=True);p.add_argument('--out',required=True)
    a=p.parse_args();o=audit(a.cache)
    o.update(run_id=os.environ.get('GITHUB_RUN_ID'),source=os.environ.get('GITHUB_SHA'),
             sha256={f:hashlib.sha256(Path(__file__).with_name(f).read_bytes()).hexdigest() for f in
                     ('amplitude_free_spline.py',Path(__file__).name)})
    Path(a.out).write_text(json.dumps(o,indent=2,allow_nan=False)+'\n')
    print(json.dumps(o),flush=True)
    raise SystemExit(0 if o['passed'] else 1)
