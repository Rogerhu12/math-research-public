"""Build feasible off-grid angle witnesses inside the common Fourier Ritz space."""
import argparse
import hashlib
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.optimize import brentq

from amplitude_free_spline import _gauss, _meridians, _phase_scale, _sample
from amplitude_frame_c813950b import harmonics
from amplitude_readback import _metrics
from q151_geometry import Q151Geometry


def make_witnesses(cache):
    start = perf_counter()
    geom = Q151Geometry.from_cache(cache)
    scale = 150/geom.height
    n,m,quad,stride = 12,16,4,8
    u,wu = _gauss(np.linspace(0,2*np.pi,m+1),quad)
    mer = _meridians(n,quad,geom,False,1,stride)
    def blocks():
        for side,chart,qs,ws,*_ in mer:
            for off in range(0,len(qs),12):
                q,w = qs[off:off+12],ws[off:off+12]
                y,e = _sample(geom,side,chart,q,u,family_order=24)
                y *= scale
                e *= scale
                aq = np.outer(w,wu)
                aw = aq*np.linalg.norm(np.cross(y[:,:,1],y[:,:,2]),axis=2)
                yield y,e[...,1:],aq,aw
    area = 0.
    center = np.zeros(3)
    cov = np.zeros((3,3))
    mean = np.zeros((3,24))
    moment = np.zeros((3,24))
    for y,e,_,aw in blocks():
        pts = y[:,:,0].reshape(-1,3)
        extras = e[:,:,0].reshape(-1,3,24)
        w = aw.ravel()
        center += w@pts
        cov += (pts*w[:,None]).T@pts
        mean += np.einsum('n,nck->ck',w,extras)
        cross = np.cross(pts[:,None,:],extras.transpose(0,2,1))
        moment += np.einsum('n,nkc->ck',w,cross)
        area += w.sum()
    center /= area
    cov = cov/area-np.outer(center,center)
    mean /= area
    moment = moment/area-np.cross(center,mean.T).T
    inertia = np.trace(cov)*np.eye(3)-cov
    # Each column is corrected only by translations and omega cross X_A, an
    # explicit direction in the finite space. This is not an after-the-fact
    # finite rotation of the shape. The resulting test field belongs to the
    # exact affine section of this model for any Fourier coefficients.
    omega = np.linalg.solve(inertia,-moment)
    shifts = -(mean+np.cross(omega.T,center).T)
    ur = 2*np.pi*np.arange(256)/256
    ring,ring_extra = _sample(geom,1,'shoulder',np.array([0.]),ur,24)
    ring = scale*ring[0,:,0]
    ring_extra = scale*ring_extra[0,:,0,:,1:]
    def coeff(deg,order):
        out = np.zeros(24)
        for k in range(2,order+1,2):
            a=np.deg2rad(k*deg)
            out[k-2:k]=_phase_scale(k)*np.array([np.cos(a)-1,np.sin(a)])
        return out
    def field_moments(deg,order):
        c=coeff(deg,order)
        dr=np.einsum('uck,k->uc',ring_extra,c)+np.cross(omega@c,ring)+shifts@c
        return harmonics(ring+dr,ur)
    targets=[]
    for alpha in (3.75,7.5,15.,75.):
        for order in (20,24):
            angle=np.deg2rad(2*alpha)
            def sine(phi):
                hh=field_moments(phi,order)
                return np.cos(angle)*hh['qy_mm']-np.sin(angle)*hh['qx_mm']
            tuned=brentq(sine,alpha-1,alpha+1,xtol=1e-13)
            c=coeff(tuned,order)
            targets.append((c,dict(alpha_deg=alpha,family_order=order,seed_deg=tuned,
                  harmonics=field_moments(tuned,order),s_residual_mm=float(sine(tuned)),
                  centroid_residual_mm=float(np.linalg.norm((mean@c)+np.cross(omega@c,center)+shifts@c)),
                  eckart_residual_mm2=float(np.linalg.norm(moment@c+inertia@(omega@c))),
                  U_J=0.,Um_J=0.,Ub_J=0.,mid_peak_pct=0.,face_peak_pct=0.)))
    for y,e,aq,_ in blocks():
        for c,r in targets:
            current = y+np.einsum('qujck,k->qujc',e,c)+np.cross(omega@c,y)
            current[:,:,0] += shifts@c
            v,_ = _metrics(y.reshape(-1,6,3),current.reshape(-1,6,3),aq.ravel(),.6)
            for key in ('U_J','Um_J','Ub_J'):
                r[key] += v[key]
            r['mid_peak_pct']=max(r['mid_peak_pct'],v['mid_peak_pct'])
            r['face_peak_pct']=max(r['face_peak_pct'],v['outer_peak_pct'],v['inner_peak_pct'])
    return dict(h_mm=.6,size='H150',n_meridian=n,n_angular=m,source_stride=stride,quad=quad,
                states=[r for _,r in targets],elapsed_s=perf_counter()-start)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True);p.add_argument('--out',required=True)
    a=p.parse_args();obj=make_witnesses(a.cache)
    obj['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    Path(a.out).write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
    print(json.dumps(obj),flush=True)
