#!/usr/bin/env python3
"""Reach versus C0 Gram tests on interior material disks of an actual frozen bridge.

All output here is a quadrature/interpolation search for candidate disks.
Positive or negative results from this observer do not give interval certificates.
"""
from functools import lru_cache

import numpy as np
from scipy.interpolate import PchipInterpolator


@lru_cache(8)
def quadrature(n):
    nodes,weights=np.polynomial.legendre.leggauss(n)
    return (nodes+1)/2, weights/2


class WarpedMetric:
    def __init__(self,t,g,L):
        if g.shape!=(len(t),2) or np.min(g)<=0 or np.any(np.diff(t)<=0):
            raise ValueError('Need sorted physical meridians with positive E and G')
        # Actual radial distance in the input is L dt, not dt.
        primitive=PchipInterpolator(t,L*np.sqrt(g[:,0]/g[:,1])).antiderivative()
        xx=primitive(t)-primitive(t[0])
        self.x_of_t=PchipInterpolator(t,xx,extrapolate=False)
        self.log_f=PchipInterpolator(xx,.5*np.log(g[:,1]),extrapolate=False)
        self.d_log_f=self.log_f.derivative()
        self.bounds=xx[0],xx[-1]


def disk(metric,c,R,r,eps,angles,order):
    theta=2*np.pi*(np.arange(angles)+.5)/angles
    co,si=np.cos(theta),np.sin(theta)
    nodes,weights=quadrature(order)
    tau=float(metric.d_log_f(c))
    f0=np.exp(metric.log_f(c))
    lo,hi=metric.bounds

    def density(z,dc,ds,need_derivative=False):
        # holomorphic z -> log(1+tau z)/tau removes the linear conformal
        # gradient at the center. The stable real part needs no division of
        # two independently rounded numbers near tau=0.
        if np.max(abs(tau*z))>=.85:
            return None
        dsq=1+2*tau*z*dc+(tau*z)**2
        q=c+(.5*np.log1p(2*tau*z*dc+(tau*z)**2)/tau if tau else z*dc)
        if np.min(q)<lo or np.max(q)>hi:
            return None
        F=np.exp(metric.log_f(q))/np.sqrt(dsq)
        if not need_derivative:
            return F
        dtheta=-(z*ds)/dsq
        return F,F*(metric.d_log_f(q)-tau)*dtheta

    b=np.full(angles,R/f0)
    for _ in range(8):
        H=density(b[:,None]*nodes,co[:,None],si[:,None])
        rim=density(b,co,si)
        if H is None or rim is None:
            return None
        err=(H@weights)*b-R
        if np.max(abs(err))<=2e-12*R:
            break
        b=b-err/rim
        if np.min(b)<=0:
            return None
    else:
        return None
    # This injective coordinate disk fits a single angular chart.
    if np.max(b/(1-np.abs(tau*b)))>=np.pi:
        return None
    z=b[:,None]*nodes
    both=density(z,co[:,None],si[:,None],True)
    if both is None:
        return None
    F,Ftheta=both
    bprime=-b*(Ftheta@weights)/rim
    perimeter=2*np.pi*np.mean(rim*np.hypot(b,bprime))
    area_weight=2*np.pi/angles*F**2*z*(b[:,None]*weights)
    area=area_weight.sum()
    all_F=density(z[:,:,None]*nodes,co[:,None,None],si[:,None,None])
    if all_F is None:
        return None
    ell=z*(all_F@weights)
    dist=np.sqrt(1+eps)*R
    if dist/r>=np.pi/2:
        return None
    projected=np.sum(area_weight*np.cos(np.sqrt(1+eps)*ell/r))
    sphere_cap=4*np.pi*r*r*np.sinh(dist/(2*r))**2
    return dict(radius=float(R),perimeter=float(perimeter),area=float(area),
                positive_ratio=float(4*np.pi*(1-eps)*projected/((1+eps)*perimeter**2)),
                negative_ratio=float((1-eps)*area/sphere_cap),
                max_path_residual=float(np.max(abs(err))/R))


def scan(t,g,L,r=.113,eps=1.e-6):
    metric=WarpedMetric(t,g,L)
    widths=[.00003,.00007,.00015,.0004,.001,.003,.008,.018,.035,.06,.095,.135]
    t0=np.unique(np.r_[np.linspace(.012, .988,67),
                       np.array([.000035,.000065,.00009,.00014,.0003,.0007,.0015])/L,
                       1-np.array([.000035,.000065,.00009,.00014,.0003,.0007,.0015])/L])
    candidates=[]
    for tc in t0[(t0>0)&(t0<1)]:
        c=float(metric.x_of_t(tc))
        for R in widths:
            value=disk(metric,c,R,r,eps,24,5)
            if value is not None:
                candidates.append(dict(t=float(tc),**value))
    if not candidates:
        raise ValueError('No interior comparison disks fit the supplied metric')
    details={}
    for side in ('positive_ratio','negative_ratio'):
        cr=sorted(candidates,key=lambda z:z[side],reverse=True)[:8]
        fine=[]
        for row in cr:
            c=float(metric.x_of_t(row['t']))
            sample=disk(metric,c,row['radius'],r,eps,96,12)
            if sample:
                fine.append(dict(t=row['t'],coarse=row[side],**sample))
        details[side]=max(fine,key=lambda z:z[side])
    return dict(interpolated_sites=len(t),coarse_disks=len(candidates),relative_gram=eps,
                minimum_reach=r,coarse_rule=[24,5],fine_rule=[96,12],maxima=details,
                outward_certified=False)


def stage_diagnostic(proj,stage,intervals):
    if not 64<=intervals<=3072 or stage.frozen is None:
        raise ValueError('Require a frozen field and 64 to 3072 uniform radial intervals')
    L=float(proj.D[3])
    tc=np.sort(np.unique(np.r_[stage.common.t, np.linspace(0,1,intervals+1),
                  np.linspace(0,.0002/L,65),1-np.linspace(0,.0002/L,65)]))
    chunks=[]
    for first in range(0,len(tc),12):
        chunks.append(proj.design.target_frozen(stage.ports,proj.D,tc[first:first+12],*stage.frozen))
        # Discard only reproducible angle tables of the actual physical packets.
        for obj,name in ((stage.ports,'left_fields'),(stage.ports,'_full_lift'),
                         (getattr(stage.ports,'family',None),'tables')):
            tab=getattr(obj,name,None)
            if isinstance(tab,dict):
                tab.clear()
    g=np.concatenate(chunks)
    common=g[np.searchsorted(tc,stage.common.t)]
    discrepancy=float(np.max(abs(common/stage.fixed[1]-1)))
    if discrepancy>3e-12:
        raise ValueError('Independently evaluated meridians differ from the recorded frozen metric')
    return dict(radial_hash=proj.design.arrsha(tc),metric_hash=proj.design.arrsha(g),
                target_common_relative_replay=discrepancy,**scan(tc,g,L))


def self_test():
    class Elementary:
        bounds=(-.2,.2)
        def __init__(self,kind):
            self.kind=kind
        def log_f(self,x):
            if self.kind=='positive':
                return -np.log(np.cosh(20*x))
            if self.kind=='negative':
                return -np.log(np.cos(20*x))
            return .7*x
        def d_log_f(self,x):
            if self.kind=='positive':
                return -20*np.tanh(20*x)
            if self.kind=='negative':
                return 20*np.tan(20*x)
            return np.zeros_like(x)+.7
    cases={kind:disk(Elementary(kind),0.,.055,.113,0.,96,12)
           for kind in ('flat','positive','negative')}
    if cases['positive']['positive_ratio']<1.29 or cases['negative']['negative_ratio']<1.07:
        raise ArithmeticError('Curvature +/-400 did not violate its own comparison inequality')
    f=cases['flat']
    if max(abs(f['perimeter']-2*np.pi*.055),abs(f['area']-np.pi*.055**2))>1e-13:
        raise ArithmeticError('Conformal normalization failed for a flat metric')
    return {kind:{k:q[k] for k in ('positive_ratio','negative_ratio')} for kind,q in cases.items()}
