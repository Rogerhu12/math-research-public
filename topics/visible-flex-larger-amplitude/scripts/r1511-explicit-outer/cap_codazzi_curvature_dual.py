"""Weak Codazzi curvature barriers from a true finite, nonumbilic cap rim.

Every test function vanishes at the unconstrained outer part of a complete
material subannulus. The boundary value is normalized to one. The integral
is an upper bound for every possible second form under the pointwise
Gauss and curvature bounds (before numerical quadrature). The sign is
used only on the positive region contiguous with the actual convex cap.
"""
import json
from pathlib import Path
import numpy as np
import cvxpy as cp
from scipy.interpolate import BSpline
from scipy.special import roots_legendre
from smooth_normal_drop_controls import Shape
from full_opposite_ring_movie import CENTER
from finite_polar_cauchy import rim

OUT=Path("codazzi_dual_native");OUT.mkdir(exist_ok=True)


def grid(n,exit_r,G):
    shape=Shape(.6,.25,.72,np.log([2.0134,3.2061,*CENTER]))
    cuts=np.unique(np.r_[np.linspace(.75,exit_r,n+1),.795,1.205,1.25])
    cuts=cuts[(cuts>=.75)&(cuts<=exit_r)]
    nodes,wt=roots_legendre(G)
    r=(.5*(cuts[:-1,None]+cuts[1:,None])+.5*np.diff(cuts)[:,None]*nodes).ravel()
    wr=(.5*np.diff(cuts)[:,None]*wt).ravel()
    p=np.empty(len(r));K=p.copy()
    for sec,mask in [(1,r<=1.25),(2,r>1.25)]:
        _,pv,c,k,_=shape.calc(sec,r[mask])
        p[mask]=pv;K[mask]=k*c/r[mask]
    return r,wr,p,K


def basis(knots,r,x,order):
    deg=3;full=np.r_[[.75]*4,knots[1:-1],[knots[-1]]*4]
    n=len(full)-deg-1
    spline=BSpline(full,np.eye(n),deg)
    return spline(x,nu=order)[...,:-1]


def rows(n,m,exit_r,Q,G,C,lam):
    r,wt,p,K=grid(n,exit_r,G)
    knots=np.linspace(.75,exit_r,n+1)
    b=basis(knots,r,r,0);br=basis(knots,r,r,1)
    q=np.arange(Q)*2*np.pi/Q;j=2*np.arange(m+1)
    co=np.cos(q[:,None]*j);si=np.sin(q[:,None]*j)
    radial=lambda a,z:(a[:,None,:,None]*z[None,:,None,:]).reshape(len(r)*Q,-1)
    phi=radial(b,co);phis=radial(p[:,None]*br,co);phiq=radial(b,-j*si)
    psi=radial(b,si[:,1:]);psis=radial(p[:,None]*br,si[:,1:]);psiq=radial(b,(j*co)[:,1:])
    R=np.repeat(r,Q)[:,None];P=np.repeat(p,Q)[:,None]
    A=np.hstack([-P*phi,R*psiq]);M=np.hstack([phiq,-R**2*psis])/2
    N=np.hstack([-R*phis,np.zeros_like(psi)])
    (x,u,t,nor,n0,m0),_=rim(Q,lam,0.)
    phi0=np.zeros(phi.shape[1]);phi0[:m+1]=.75*np.mean(n0[:,None]*co,axis=0)
    psi0=np.zeros(psi.shape[1]);psi0[:m]=.75**2*np.mean(m0[:,None]*si[:,1:],axis=0)
    positive=(r<1.25)&(K>0)
    # On this first interpolating drop, its initial contiguous K>0
    # piece terminates at the first nonpositive sample.  Sign only on
    # the true parabola-side subinterval through r=.756: the explicit
    # speed polynomial and bounds in the proof verify K>0 there.
    positive&=r<=.756
    tmax=C+K/C;tmin=np.where(positive,2*np.sqrt(np.maximum(0,K)),-tmax)
    dev=C-K/C
    return (A+N)/2,(A-N)/2,M,np.r_[phi0,psi0],np.repeat(wt/p/Q,Q),np.repeat(tmax,Q),np.repeat(tmin,Q),np.repeat(dev,Q)


def higher(z,n,m,exit_r,Q,G,C,lam):
    t,d,v,B,w,hi,lo,j=rows(n,m,exit_r,Q,G,C,lam)
    tr=t@z
    return float(np.sum(w*(np.maximum(hi*tr,lo*tr)+j*np.hypot(d@z,v@z)))/(B@z))


def fit(n,m,exit_r,Q,G,C,lam):
    from scipy import sparse
    t,d,v,B,w,hi,lo,j=rows(n,m,exit_r,Q,G,C,lam)
    x=cp.Variable(t.shape[1])
    tr=sparse.csc_matrix(t)@x
    norm=cp.norm(cp.vstack([sparse.csc_matrix(d)@x,sparse.csc_matrix(v)@x]),axis=0)
    H=cp.maximum(cp.multiply(hi,tr),cp.multiply(lo,tr))+cp.multiply(j,norm)
    problem=cp.Problem(cp.Minimize(w@H+1e-9*cp.sum_squares(x)),[B@x==1])
    val=problem.solve(solver="CLARABEL",tol_gap_abs=2e-8,tol_feas=2e-8,max_iter=260)
    if x.value is None:return dict(status=problem.status)
    z=x.value
    fine=higher(z,n,m,exit_r,3*Q,2*G+1,C,lam)
    name=f"dual_{n}_{m}_{int(1000*exit_r)}_{int(1000*lam)}"
    np.save(OUT/(name+".npy"),z)
    return dict(n=n,m=m,exit=exit_r,Q=Q,G=G,C=C,lam=lam,variables=len(z),
                value=float(val),independent=fine,objectiveMargin=1-fine,
                normalized=float(B@z),status=problem.status)


if __name__=="__main__":
    result=[]
    for lam in (1.20,1.17):
        for n,m,end,Q,G in ((4,3,1.205,28,3),(6,4,1.25,40,4),(8,5,1.50,48,4)):
            d=fit(n,m,end,Q,G,1/1.1386,lam)
            result.append(d);print("DUAL-CODAZZI",json.dumps(d),flush=True)
            (OUT/"full.json").write_text(json.dumps(result,indent=2))
