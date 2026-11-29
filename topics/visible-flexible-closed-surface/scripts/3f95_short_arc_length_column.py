#!/usr/bin/env python3
"""The physical bridge-length column at fixed normalized t and material angle.

Both fixed endpoint 2-jets are independent of L. Inside, the physical radial
derivatives carry L^{-a}, and the original high harmonics carry exp(-t L r).
"""
from math import comb
import numpy as np


def left_amplitude_derivative(t,L,mode_frequencies,coef,hermite):
    """All three physical radial orders of the left exponential Hermite lift.

    The returned matrices omit the -a/L times the current left value term.
    That term will be applied once to the entire physical field.
    """
    r=.6*np.maximum(np.asarray(mode_frequencies)-12,0.)
    q=L*r
    P,V,A=coef
    seeds=(P,V+r*P,A+2*r*V+r*r*P)
    exp=np.exp(-t[:,None]*q)
    result=[]
    for a in range(3):
        amplitude=np.zeros((len(t),len(r)))
        for k in range(a+1):
            for j in range(3):
                term=(comb(a,k)*(-q)**k*L**(j-a)*seeds[j])
                amplitude+=hermite[a-k][:,j,None]*term*((j+k)/L-t[:,None]*r)
        result.append(exp*amplitude)
    return result


def length_column(ports,d,model,x,base,keys):
    """Return each exact physical jet's L derivative, shape (nt,nu,3)."""
    end,scale,height,L=d
    t,u=model.t,model.u
    if L<=0:
        raise ValueError('The physical bridge width must be positive')
    H=[base.upper.polynomials(t,a) for a in range(3)]
    modes=ports.raw.modes
    factors=left_amplitude_derivative(t,L,[m for ax,m in modes],ports.raw.left_coef,H)
    angular=[base.angular(modes,u,b) for b in range(3)]
    right=ports.right(end,scale,height,u)
    values=model.jets(x,keys)
    fixed=(t==0)|(t==1)
    columns=[]
    for (a,b),value in zip(keys,values):
        # All left, right, added Gamma, and spline terms carry L^{-a}.
        out=(-a/L)*value.reshape(*model.shape,3)
        out+=np.einsum('tk,uck->tuc',factors[a],angular[b],optimize=True)
        for j in (1,2):
            out+=H[a][:,3+j,None,None]*(j*L**(j-a-1))*right[j,b][None,:,:]
        # The endpoint jets are the prescribed physical jets for every L>0.
        out[fixed]=0.
        columns.append(out)
    return columns


def trim_length_caches(ports,L):
    """The same donor on many lengths only needs the current left-lift L cache."""
    for name in ('left_fields','_full_lift'):
        cache=getattr(ports,name)
        for k in list(cache):
            if k[2]!=L:
                del cache[k]


def real_check(ports,d,model,x,design,keys):
    """Independent actual-field finite differences at fixed t,u,x, including both rims."""
    from copy import copy
    # These copies isolate the numerical check from the caller's true donor caches.
    probe=copy(ports)
    probe.left_fields={}
    probe._full_lift={}
    nrad=model.factors[0,0][0].shape[1]
    # X has nrad=spans-1; the angular count is 3*modes+2.
    spans,modes=nrad+1,(model.factors[0,0][1].shape[2]-2)//3
    def jets(width):
        trim_length_caches(probe,width)
        return design.Field(probe,(*d[:3],width),model.t,model.u,spans,modes).jets(x,keys)
    L=d[3]
    h=3e-5*L
    qm2,qm1,qp1,qp2=[jets(L+dL) for dL in (-2*h,-h,h,2*h)]
    ref=length_column(ports,d,model,x,design.base,keys)
    err=[]
    for v,a,b,c,e in zip(ref,qm2,qm1,qp1,qp2):
        deriv=((8*(c-b)-(e-a))/(12*h)).reshape(*model.shape,3)
        err.append(float(np.max(np.abs(deriv-v))/max(1.,np.max(np.abs(v)))))
    if max(err)>2e-6:
        raise ArithmeticError(('Physical width jet column disagrees with raw fields',err))
    return dict(step=h,left_and_right_endpoints_exact=True,all_six_relative=err)
