"""Finite-wave common-translation diagnostics with a prescribed continuous argument lift."""
from itertools import combinations
from math import gcd
import numpy as np


def primitive(c):
    c=np.asarray(c,dtype=int)
    div=0
    for x in abs(c):div=gcd(div,int(x))
    c=c//div
    return c*np.sign(c[np.flatnonzero(c)[0]])


def determinants(k,l):return int(k[0]*l[1]-k[1]*l[0])


def circuits(waves):
    k=np.asarray(waves,dtype=int);n=len(k);rows=[];support=[]
    if k.shape!=(n,2) or np.any(np.all(k==0,axis=1)):raise ValueError('use nonzero planar integer wave rows')
    for i,j in combinations(range(n),2):
        if determinants(k[i],k[j])==0:
            a=np.flatnonzero(k[i])[0];v=primitive([k[j,a],-k[i,a]])
            r=np.zeros(n,dtype=int);r[[i,j]]=v;rows.append(r);support.append((i,j))
    for i,j,h in combinations(range(n),3):
        a=determinants(k[j],k[h]);b=determinants(k[h],k[i]);c=determinants(k[i],k[j])
        if a and b and c:
            r=np.zeros(n,dtype=int);r[[i,j,h]]=primitive([a,b,c]);rows.append(r);support.append((i,j,h))
    return np.array(rows,dtype=int).reshape(-1,n),support


def angular_window(a,b,radii):
    valid=(a>0)&(b>0)
    with np.errstate(divide='ignore',invalid='ignore'):
        x=(a*a+b*b-radii*radii)/(2*a*b)
    return np.where(valid,np.arccos(np.clip(x,-1,1)),np.pi)


def price_lifted(waves,moments,phases,scale=None):
    """Price fixed real lift data. Report the domain where it tests all continuous registrations.

    The caller supplies continuous arguments relative to the first phase. np.unwrap on a
    time grid alone only supplies a sampled hypothesis about winding between time labels.
    """
    m=np.asarray(moments);phase=np.asarray(phases);waves=np.asarray(waves)
    if m.ndim!=2 or phase.shape!=m.shape:raise ValueError('time by nonzero harmonic mode')
    if np.max(abs(phase[0]))>1e-8:raise ValueError('base the lift at the first phase')
    if np.min(abs(m))==0:raise ValueError('split at a zero or use a radial certificate')
    if np.max(abs(np.exp(1j*phase)-m*np.conj(m[0])/abs(m*np.conj(m[0]))))>1e-7:raise ValueError('lift does not reproduce the physical phases')
    scale=np.linalg.norm(waves,axis=1) if scale is None else np.asarray(scale,float)
    if np.min(scale)<=0:raise ValueError('strictly positive orbit error scales required')
    C,ids=circuits(waves);a,b=abs(m),abs(m[0]);radial=np.max(abs(a-b)/scale,axis=1)
    out=[];AC=abs(C)
    for i in range(len(m)):
        max_closed=float(np.min((a[i]+b)/scale))
        # Before any true arc becomes a full circle, the enumerated circuits test one real registration.
        D=abs(C@phase[i])
        def violated(r):
            if not len(D):return -np.inf
            return float(np.max(D-AC@angular_window(a[i],b,scale*r)))
        lo=float(radial[i]);hi=max_closed
        active=None
        if lo>=hi:kind='radial';radius=lo
        elif violated(lo)<=5e-13:kind='radial';radius=lo
        elif violated(hi)>0:kind='exceeds_open_arc_domain';radius=hi
        else:
            for _ in range(56):
                mid=(lo+hi)/2
                if violated(mid)>0:lo=mid
                else:hi=mid
            kind='circuit';radius=hi
        if len(D):
            win=angular_window(a[i],b,scale*radius);z=int(np.argmax(D-AC@win))
            active=dict(sites=ids[z],coefficients=C[z,list(ids[z])].tolist(),
                lifted_defect=float((C@phase[i])[z]),window=float((AC@win)[z]))
        out.append(dict(kind=kind,radius=radius,radial=float(radial[i]),first_full_arc=max_closed,active=active))
    # Below this common threshold separate integer bands cannot reconnect at any time.
    limit=float(np.min((a+b[None,:])/scale))
    return dict(curve_lower=min(limit,max(x['radius'] for x in out)),radial_lower=float(radial.max()),
                maximum_fixed_lift_radius=max(x['radius'] for x in out),open_arc_time_cap=limit,
                smallest_amplitude=float(a.min()),count=len(C),prices=out)
