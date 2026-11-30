"""Verify the full-position proximal minimax signs on a clamped nonaxisymmetric cylinder."""
import importlib.util
import json
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np

S=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("strong_physical_Sobolev",S/"3f95_strong_99958_sobolev_exchange.py")
H=importlib.util.module_from_spec(sp)
sp.loader.exec_module(H)


def radial(t,n):
    k=np.pi*np.arange(1,n+1)
    a=np.asarray(t)[:,None]*k
    v,c=np.sin(a),np.cos(a)
    return v**3,3*k*c*v*v,3*k*k*(2*v*c*c-v**3)


def frames(u,modes):
    angular=np.zeros((len(u),len(modes),3))
    derivative=np.zeros_like(angular)
    for j,(coord,k) in enumerate(modes):
        c,s=np.cos(k*u),np.sin(k*u)
        angular[:,j,coord]=s if coord==1 else c
        derivative[:,j,coord]=k*c if coord==1 else -k*s
        if coord==0:
            derivative[:,j,1]+=c
        if coord==1:
            derivative[:,j,0]-=s
    return angular,derivative


def tangent_tables(nr,nt,nu,modes):
    t=(np.arange(nt)+.31)/nt
    u=(np.arange(nu)+.17)*np.pi/(3*nu)
    a,b,_=radial(t,nr)
    f,g=frames(u,modes)
    v=np.einsum("ti,ujd->tuijd",b,f)
    w=np.einsum("ti,ujd->tuijd",a,g)
    return (x.reshape(nt*nu,-1,3) for x in (v,w))


def metric(C,v,w):
    V=np.einsum("i,nid->nd",C,v)
    U=np.einsum("i,nid->nd",C,w)
    V[:,2]+=1.
    U[:,1]+=1.
    q=np.column_stack((H.dot(V,V)-1,H.dot(V,U),H.dot(U,U)-1))
    return q,V,U


def inverse_rows(A,nr,modes):
    ww=.055**2
    t=(np.arange(101)+.5)/101
    a,b,d=radial(t,nr)
    m,g,h=[v.T@v/len(t) for v in (a,b,d)]
    rows=A.reshape(len(A),nr,len(modes))
    Z=np.empty_like(rows)
    for j,(_,k) in enumerate(modes):
        p=(1+k)**2
        R=(1+p+ww*p*p)*m+(1+2*ww*p)*g+ww*h
        Z[:,:,j]=np.linalg.solve(R,rows[:,:,j].T).T
    return Z.reshape(len(A),-1)


def run():
    nr,nt,nu=5,71,121
    modes=[(j,3*k) for k in range(6) for j in range(3) if k or j!=1]
    ii=np.arange(nr*len(modes))
    C=.00006*np.sin(.597*ii+1)/(1+.08*(ii//len(modes)))*(1+.32*np.cos(.11*ii))
    v,w=tangent_tables(nr,nt,nu,modes)
    q,V,U=metric(C,v,w)
    peak=float(H.wall(q).max())
    keys=set()
    sites=[]
    for i in np.argsort(-H.wall(q)):
        key=(int(i//nu)//3,int(i%nu)//5)
        if key in keys:
            continue
        keys.add(key)
        sites.append(i)
        if len(sites)==140:
            break
    ix=np.array(sites)
    pos=np.where(q[ix,0]+q[ix,2]>=0,1.,-1.)
    c,s=H.sections(q[ix],pos)
    tangent=c[:,None]*V[ix]+s[:,None]*U[ix]
    var=c[:,None,None]*v[ix]+s[:,None,None]*w[ix]
    A=2*pos[:,None]*np.einsum("nd,nid->ni",tangent,var)
    Z=inverse_rows(A,nr,modes)
    K=A@Z.T
    K=(K+K.T)/2
    scale=np.sort(np.diag(K))[len(K)//2]
    K/=scale
    before=H.wall(q[ix])/peak
    cases=[]
    for rho in (.35,1.4,6.,24.):
        x,cert=H.pairwise_simplex(K,before,rho)
        d=-(rho*peak/scale)*(x@Z)
        trial=[]
        for alpha in (.12,.3,.58,.85,1.):
            qtrial,_,_=metric(C+alpha*d,v,w)
            trial.append((float(H.wall(qtrial).max()),alpha))
        best,alpha=min(trial)
        cases.append(dict(rho=rho,actual_nonlinear_peak=best,alpha=alpha,**cert))
    if abs(peak-.009958004959995992)>1e-10 or min(v["actual_nonlinear_peak"] for v in cases)>=.0022:
        raise ArithmeticError(("Coupled actual position fixture did not reproduce",peak,cases))
    return dict(shape="two-jet clamped perturbed cylinder",real_coefficients=len(C),actual_grid=[nt,nu],
                seed_peak=peak,selected_signed_rows=len(sites),cases=cases)


if __name__=="__main__":
    print(json.dumps(run(),allow_nan=False),flush=True)
