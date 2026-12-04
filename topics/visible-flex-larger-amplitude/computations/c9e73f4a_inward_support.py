"""Directed inward support for the complete archived 2228 sphere."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from c9e73f4a_mobile_embedding import I, angles, inputs, rounded, world


def run(source,warm):
    s,raw,g,edges,_,floor=inputs(source,warm)
    if floor<=0 or s['cylindrical_cap']!={'eta':.017,'ramp':.02975,'curvature':.58,'width':.38,'radial_stop':.08}:
        raise ValueError('archived positive multiplier and roll required')
    R=rounded(Q('0.25663'));a=I(.30620187886078987)
    A=angles(s['angular_order'],96)
    # On the true disk |material z|<=rho and the prescribed tangent angle
    # has magnitude at most c(rho-eta-ramp/2)<.031.
    p=rounded(Q(s['pole_x']));rho=rounded(Q(s['flat_radius']));k=s['cylindrical_cap']
    beta=rounded(Q(31,1000))
    if rho.hi>=.086 or rho.lo<k['eta']+k['ramp'] or (I(k['curvature'])*(rho-I(k['eta'])-I(k['ramp'])*.5)).hi>=beta.lo:
        raise ValueError('unexpected pole constants')
    # n_x>=1-beta^2/2, |n_z|<=beta, |x-p|<=rho beta, |z|<=rho.
    cap=a*(1-beta.square()*.5)*(p-rho*beta-R)-rho*beta-R*beta.square()
    lo=float(cap.lo);count=0
    def verify(l,r,d):
        nonlocal lo,count
        X,S,V=world(raw,g,l,r,A,r>=Q(78,100));count+=1
        nn=[V[(i+1)%3]*S[(i+2)%3]-V[(i+2)%3]*S[(i+1)%3] for i in range(3)]
        det=sum(h.square() for h in nn);h=-np.inf
        if np.min(det.lo)>0:
            inv=det.sqrt().inv();n=[v*inv for v in nn];nx=n[0]
            h=float((a*nx*(X[0]-R*nx)+X[1]*n[1]+X[2]*n[2]-R*(1-nx.square())).lo.min())
        if h>0:
            lo=min(lo,h);return
        if d==2:raise ArithmeticError(('unresolved offset',float(l),float(r),h))
        m=(l+r)/2;verify(l,m,d+1);verify(m,r,d+1)
    for l,r in zip(edges[:-1],edges[1:]):
        m=(l+r)/2;verify(l,m,0);verify(m,r,0)
    if lo<=0 or not np.isfinite(lo):raise ArithmeticError('no positive global support')
    return dict(radius='0.25663',axial_float_hex=float(a.lo).hex(),cap_lower=float(cap.lo),
                inward_support_lower=lo,angular_cells=96,radial_checks=count)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('warm',type=Path)
    z=p.parse_args();print(json.dumps(run(z.source,z.warm),sort_keys=True))
