"""Nonlinear R940 shoulder support and its analytic derivatives at the actual registered material."""
from math import comb
import numpy as np
from r859_material_two_jets_with_variations import Jet,lift,variable
from r932_released_two_hard_ports_and_whole_geometry import six_arrays
from r940_parallel_superellipse_and_two_complete_marked_open_ports import (
    R,arc_angle,parameter,qangular,smooth,highfold,waist)
from r940_clamped_ambient_fields_and_continuous_one_tenth_diameter_bounds import TERMS,modes
from r940_bernstein_certificates_for_the_full_convex_shoulder_support import N,LABELS


def ambient(X,coeffs):
    x,y,z=X
    Y=list(X)
    for (a,b,k,l,fn),row in zip(TERMS,coeffs,strict=True):
        if not np.any(row):continue
        # Match the binary support width and cutoff of the original physical modes.
        from fractions import Fraction as Q
        u=(z-float(a))/float(Q(b)-Q(a))
        w=u.where(u.value>0,0.).where(u.value<1,1.)
        v=(4*w*(1-w))**3
        sn,cs=(k*x+l*y).sincos()
        scalar=v*(cs if fn=='cos' else sn)
        for i,r in enumerate(row):
            if r:Y[i]=Y[i]+r*scalar
    return Y


def main_patch(t,p,co,v):
    P,u=parameter(t)
    theta0=arc_angle(p);theta=theta0+smooth(2*u-.5)*(p-theta0)
    hq,hp0=qangular(theta);a=1-P
    A=(33*(P+a**32)-31*a**33-2)/31
    Ap=33*(1-a**32-32*P*a**31)/31
    h=.35+.64*P+hq*A;hp=hp0*A;hr=.64+hq*Ap
    terms={i:comb(N,i)*P**i*a**(N-i) for i in range(3,N)}
    derivatives={i:comb(N,i)*(i*P**(i-1)*a**(N-i)-(N-i)*P**i*a**(N-i-1)) for i in range(3,N)}
    trig={k:(k*theta).sincos() for k in range(4)}
    for j,(i,k,fn) in enumerate(LABELS):
        d=0 if v is None else v[j]
        if not co[j] and not np.any(d):continue
        amp=lift(co[j]) if not np.any(d) else Jet(coefficients={(0,0,0):co[j],(0,0,1):d})
        sn,cs=trig[k];f,fp=(cs,-k*sn) if fn=='cos' else (sn,k*cs)
        h+=amp*terms[i]*f;hp+=amp*terms[i]*fp;hr+=amp*derivatives[i]*f
    s,c=theta.sincos();nr=.615*P**5;nz=hr*u**5;ll=(nr**2+nz**2).sqrt()
    return highfold([(h+R*nr/ll)*c-hp*s,(h+R*nr/ll)*s+hp*c,.20+.615*u+R*nz/ll])


def shape(t,p,co,ambient_co,directions=None):
    t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float));sh=t.shape
    tr=t.ravel();pr=p.ravel()
    if directions is not None:
        directions=np.asarray(directions,float)
        if directions.ndim!=2 or directions.shape[0]!=len(LABELS):raise ValueError('wrong support directions')
        width=directions.shape[1];out=np.empty((len(tr),6,3,width))
    else:out=np.empty((len(tr),6,3))
    for shoulder in (False,True):
        ids=np.flatnonzero((tr>=0)==shoulder)
        for start in range(0,len(ids),128):
            ix=ids[start:start+128]
            if directions is not None and not shoulder:
                out[ix]=0.;continue
            t=variable(tr[ix,None],(1,0,0));p=variable(pr[ix,None],(0,1,0))
            X=main_patch(t,p,co,directions) if shoulder else waist(t,p,False)
            if directions is None:
                raw=six_arrays(X,(len(ix),1))[:,0]
                out[ix]=raw+modes(raw)@ambient_co
            else:
                X=ambient(X,ambient_co)
                out[ix]=np.moveaxis(six_arrays(X,(len(ix),width),variation=True),1,-1)
    if directions is None:return out.reshape(*sh,6,3)
    return out.reshape(*sh,6,3,width)
