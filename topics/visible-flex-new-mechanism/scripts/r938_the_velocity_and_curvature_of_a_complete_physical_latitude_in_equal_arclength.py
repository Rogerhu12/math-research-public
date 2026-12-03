"""Curve-family equations in physical coordinates and the equal-arclength two-jet.

This module takes actual position jets, not a chosen reference meridian clock.
Computations are on complete uniform source-angle lattices, away from poles.
"""
import numpy as np


def dot(a,b):
    return np.sum(a*b,axis=-1)


def scalar_times(s,v):
    return s[...,None]*v


def origin_value(f, offset):
    """Evaluate the same real interpolant at the fixed mirror longitude zero."""
    n=f.shape[-1];spec=np.fft.rfft(f,axis=-1)/n;k=np.arange(spec.shape[-1])
    weights=np.full(len(k),2.);weights[0]=1.
    if n%2==0:weights[-1]=1.
    return np.real(np.sum(spec*(weights*np.exp(-1j*k*offset)),axis=-1))


def circle_primitives(f, offset=0.):
    """Mean and primitive based at zero on a uniform, possibly shifted grid."""
    f=np.asarray(f);m=f.mean(axis=-1);n=f.shape[-1]
    k=np.arange(n//2+1);spec=np.fft.rfft(f-m[...,None],axis=-1)
    out=np.zeros_like(spec);out[...,1:]=spec[...,1:]/(1j*k[1:])
    weight=np.full(len(k),2.);weight[0]=0.
    if n%2==0:weight[-1]=1.
    # The Nyquist real cosine has a sine primitive. Its value at the
    # original grid sites vanishes; its value at longitude zero may not.
    at_zero=np.real(np.sum(out*(weight*np.exp(-1j*k*offset)),axis=-1))/n
    if n%2==0:out[...,-1]=0.
    p=np.fft.irfft(out,n=n,axis=-1)-at_zero[...,None]
    u=offset+2*np.pi*np.arange(n)/n
    return p+m[...,None]*u,m


def geometry(jets):
    X,T,U,TT,TU,UU=jets;h=np.linalg.norm(U,axis=-1)
    if h.min()<=0:raise ValueError('Angular coordinate degenerates')
    e=U/h[...,None];w=dot(T,e);V=T-scalar_times(w,e)
    acc=dot(UU,e);C=(UU-scalar_times(acc,e))/h[...,None]**2
    S=dot(V,V);b=dot(C,V)
    return dict(h=h,e=e,w=w,V=V,C=C,acc=acc,S=S,b=b)


def differential(g,variation):
    """Exact first variation of the two angle-independent quantities at one t."""
    _,dT,dU,_,_,dUU=variation
    h,e,C,V,w,acc=[g[k] for k in ('h','e','C','V','w','acc')]
    dh=dot(e,dU);de=(dU-scalar_times(dh,e))/h[...,None]
    dS=2*(dot(V,dT)-w*dot(V,de))
    db=dot(C,dT)+dot(V,dUU)/h**2-2*g['b']*dh/h-dot(scalar_times(acc/h**2,V)+scalar_times(w,C),de)
    return dS,db


def interval_cost(b,k):
    """Exact finite Chebyshev error for making V·curvature constant with |δV|≤d.
    It suffices to bisect a single scalar d; the exact formula is the largest
    pair gap divided by the sum of their curve curvatures.
    """
    b=np.asarray(b);k=np.asarray(k)
    if len(b)!=len(k) or np.any(k<0):raise ValueError('Invalid curvature budgets')
    if np.any((k==0)&(b!=0)):raise ValueError('Velocity-curvature product is nonzero at a zero curvature point')
    lo=0.;hi=max(1.,float(np.max(abs(b)/np.maximum(k,1e-300))))
    for _ in range(48):
        mid=(lo+hi)/2
        if np.max(b-k*mid)<=np.min(b+k*mid):hi=mid
        else:lo=mid
    i=int(np.argmax(b-lo*k));j=int(np.argmin(b+lo*k))
    gap=max(0.,float((b[i]-b[j])/(k[i]+k[j]))) if (k[i]+k[j])>0 else 0.
    return dict(attained_pair=gap, witnesses=[i,j], lower_bisection=lo,
                upper_bisection=hi, width=hi-lo,
                common_b_interval=[float(np.max(b-k*hi)),float(np.min(b+k*hi))])


def arc_coordinates(jets,g,u):
    """C² normalized arclength at the stored source labels, including θ_tt.

    The integration by parts uses only the six derivatives of the same map.
    """
    X,T,U,TT,TU,UU=jets;n=len(u)
    if not np.allclose(u,u[0]+2*np.pi*np.arange(n)/n,rtol=0.,atol=2e-13):raise ValueError('Expected one full uniform angular period')
    h,e=g['h'],g['e'];ht=dot(e,TU);hu=g['acc']
    s,p=circle_primitives(h,u[0]);st,pt=circle_primitives(ht,u[0])
    d=dot(e,TT);e_u=scalar_times(h,g['C'])
    f=-dot(e_u,TT)+(dot(TU,TU)-ht**2)/h
    intf,ptt=circle_primitives(f,u[0])
    stt=d-origin_value(d,u[0])[:,None]+intf
    P=p[:,None];Pt=pt[:,None];Ptt=ptt[:,None]
    theta=s/P;rt=(st-theta*Pt)/P;ru=h/P
    return [theta,rt,ru,(stt-2*rt*Pt-theta*Ptt)/P,(ht-ru*Pt)/P,hu/P],p


def material_jets(jets,angle):
    """Invert θ(t,u) while preserving a single spatial map on the same orbit."""
    X,T,U,TT,TU,UU=jets;theta,at,au,att,atu,auu=angle
    if np.min(au)<=0:raise ValueError('The material chart folds')
    v=-at/au;Yu=U/au[...,None];Yt=T+scalar_times(v,U)
    Ytt=TT+2*scalar_times(v,TU)+scalar_times(v*v,UU)-scalar_times(att+2*v*atu+v*v*auu,Yu)
    Ytu=(TU+scalar_times(v,UU)-scalar_times(atu+v*auu,Yu))/au[...,None]
    Yuu=(UU-scalar_times(auu,Yu))/au[...,None]**2
    return [X,Yt,Yu,Ytt,Ytu,Yuu]
