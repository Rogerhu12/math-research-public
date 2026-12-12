"""Compact periodic material patches whose central first derivative matches the actual initial metric."""
from fractions import Fraction
import numpy as np

DEN=2**28


def sqrt_spd(A,inverse=False):
    vals,vec=np.linalg.eigh(A)
    if vals[0]<=0:raise ValueError('singular material tensor at the actual selected foot')
    return (vec*(1/np.sqrt(vals) if inverse else np.sqrt(vals)))@vec.T


def centered_matrix(G,G0):
    P=sqrt_spd(G);Q=sqrt_spd(G,True)
    J=Q@sqrt_spd(P@G0@P)@Q
    if np.max(abs(J.T@G@J-G0))>2e-8*max(1.,np.max(abs(G0))):raise ArithmeticError('central tensor identity failed')
    return J-np.eye(2)


def norm_bound(coeff):
    H=np.array(coeff,dtype=np.int64)
    # Integer Frobenius square is a rigorous upper bound on the operator norm, including after coefficient rounding.
    return sum(int(v)**2 for v in H.ravel())


def observe(q,t,patches):
    z=np.asarray(q,float).copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy()
    for a in patches:
        p=np.asarray(a['q']);rt=a['time_radius'];w=1-((t-a['time'])/rt)**2
        if w<=0:continue
        d=z-p;d-=np.rint(d);rho=a['radius'];s=np.sum(d*d,axis=1)/rho**2;live=np.flatnonzero(s<1)
        if not len(live):continue
        ww=w**4;f=(1-s[live])**4;df=(-8/rho**2)*(1-s[live])**3
        M=np.array(a['matrix'])/DEN
        h=d[live]@M.T
        # Jacobian rows here correspond to material directions.
        du=f[:,None,None]*M.T+df[:,None,None]*d[live,:,None]*h[:,None,:]
        J[live]=J[live]@(np.eye(2)[None]+ww*du)
        z[live]=(z[live]+ww*f[:,None]*h)%1
    return z,J


def valid(a,guards):
    F=lambda x:Fraction(float(x))
    if not 0<F(a['radius'])<Fraction(1,2) or not 0<F(a['time_radius'])<=F(a['time']):return False
    if norm_bound(a['matrix'])>=DEN**2:return False
    if F(a['time'])+F(a['time_radius'])<=1:return True
    # An existing endpoint foot is unaffected if outside the exact disk or exactly at its center.
    for g in guards:
        for q in g['q']:
            dx=[F(u)-F(v) for u,v in zip(q,a['q'])];dx=[u-round(u) for u in dx]
            dd=sum(u*u for u in dx)
            if 0<dd<F(a['radius'])**2:return False
    return True


def make(q,t,T,T0,radius,time_radius,weight,guards):
    a=dict(q=list(map(float,q)),time=float(t),radius=float(radius),time_radius=float(min(t,time_radius)))
    if a['time_radius']<=0:return None
    X=weight*centered_matrix(T@T.T,T0@T0.T)
    if np.linalg.norm(X)>.89:X*=.89/np.linalg.norm(X)
    a['matrix']=np.rint(X*DEN).astype(np.int64).tolist()
    if not norm_bound(a['matrix']) or not valid(a,guards):return None
    return a
