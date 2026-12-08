"""Actual essential loops and closed form calibrations on one specified periodic metric."""
from fractions import Fraction
from pathlib import Path
import json
import math
import time
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import minimize
from scipy import sparse
import clarabel
import r940_enclose_the_curvature_and_positive_gaussian_area_of_the_complete_fourier_and_quintic_torus_metric as original
SPL=BSpline.basis_element(np.arange(7.),extrapolate=False)
TAU=2*np.pi


class Metric:
    def __init__(self):
        z=np.load(next(Path('resolvent').rglob('new-area-preserving-implicit-torus-target-and-original-input.npz')))
        d=json.loads(next(Path('whole-cert').rglob('complete-area-and-curvature-certificate-for-the-new-resolvent-torus-target.json')).read_text())
        if d['coverage']!='1' or d['unresolved']:raise ArithmeticError('fixed target is uncertified')
        l,h=map(Fraction,d['true_scale']);self.c=float((l+h)/2);self.scale_uncertainty=float(h/l-1)
        self.a=z['base'];self.u=z['controls'];self.ns=self.a.shape[:2]
        self.freq=[original.fit.frozen.freqs(k) for k in self.ns]
    def fields(self,p,der=False):
        p=p%1;k,l=self.freq;xs=np.exp(1j*TAU*p[:,:1]*k);ys=np.exp(1j*TAU*p[:,1:]*l)
        def trig(i,j):
            x=xs*((TAU*1j*k)**i);y=ys*((TAU*1j*l)**j)
            return np.einsum('pl,pld->pd',y,np.tensordot(x,self.a,axes=(1,0)),optimize=True).real
        ix=[];wt=[]
        for i,n in enumerate(self.u.shape):
            xx=p[:,i]*n;pos=np.floor(xx).astype(int)[:,None]+np.arange(-2,4);ix.append(pos%n)
            wt.append([np.nan_to_num(SPL(xx[:,None]-pos+3,nu=v),nan=0.)*n**v for v in range(2 if der else 1)])
        uv=self.u[ix[0][:,:,None],ix[1][:,None,:]]
        def card(i,j):return np.column_stack([trig(i,j),np.einsum('pi,pij,pj->p',wt[0][i],uv,wt[1][j],optimize=True)])
        f=card(0,0)
        return (f,[card(1,0),card(0,1)]) if der else f
    def lower(self,p):
        f=self.fields(p);L=np.zeros((len(p),2,2));L[:,0,0]=np.exp(f[:,0]);L[:,1,0]=f[:,1];L[:,1,1]=np.exp(f[:,2])
        return (np.sqrt(self.c)*np.exp(f[:,3]))[:,None,None]*L


class Loops:
    def __init__(self,t,n):
        h=(np.arange(t)+.43)/t;self.x=h[:,None]
        phi=h[:,None]*TAU*np.arange(1,n+1);kk=TAU*np.arange(1,n+1)
        self.A=np.column_stack([np.ones(t),np.cos(phi),np.sin(phi)])
        self.B=np.column_stack([np.zeros(t),-np.sin(phi)*kk,np.cos(phi)*kk])
    def map(self,q,c):
        c=np.reshape(c,(-1,2));return self.x*q+self.A@c,q+self.B@c
    def fun(self,w,c,metric,grad=True):
        p,d=self.map(w,c)
        if not grad:
            v=np.einsum('pi,pij->pj',d,metric.lower(p));n=np.linalg.norm(v,axis=1)
            return float(n.mean()),float(np.sqrt((n*n).mean()))
        f,m=metric.fields(p,True);a=np.exp(f[:,0]);b=f[:,1];z=np.exp(f[:,2]);ss=metric.c*np.exp(2*f[:,3])
        x=a*d[:,0]+b*d[:,1];y=z*d[:,1];h=ss*(x*x+y*y)
        # E on the period-one source interval. Minimizers acquire constant speed.
        gd=2*ss[:,None]*np.column_stack([a*x,b*x+z*y])
        gp=np.stack([2*ss*(x*(a*d[:,0]*g[:,0]+d[:,1]*g[:,1])+y*y*g[:,2])+2*h*g[:,3] for g in m],axis=1)
        return float(h.mean()),((self.A.T@gp+self.B.T@gd)/len(d)).ravel()


def cal_modes(k):
    return np.asarray([(i,j) for i in range(k+1) for j in range(-k,k+1) if i or j>0],float)


def basis(p,modes,axis):
    f=p@(TAU*modes.T);cs,ss=np.cos(f),np.sin(f)
    m=len(modes);W=np.zeros((len(p),2,2*m+2))
    for k in range(2):
        v=TAU*modes[:,k];W[:,k,:m]=-ss*v;W[:,k,m:2*m]=cs*v
    W[:,1-axis,-2]=1;W[:,axis,-1]=1
    return W


def cal(metric,p,k,axis,seed):
    K=cal_modes(k);B=basis(p,K,axis);W=np.linalg.solve(metric.lower(p),B)
    ids=np.unique(np.r_[np.arange(0,len(p),43),np.argsort(np.linalg.norm(W[:,:,-1],axis=1))[-105:]])
    sols=[];param=np.zeros(W.shape[-1])
    for it in range(9):
        ww=W[ids];a=np.zeros((len(ids),3,W.shape[-1]));a[:,1:]=ww;rhs=np.zeros((len(ids),3));rhs[:,0]=1.
        # Small coercive term on the potential; the optimization still prices the realized full form.
        P=sparse.eye(W.shape[-1],format='csc')*1e-6;g=np.zeros(W.shape[-1]);g[-1]=-1
        opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_iter=90
        res=clarabel.DefaultSolver(P,g,sparse.csc_matrix(a.reshape(-1,W.shape[-1])),rhs.ravel(),
                     [clarabel.SecondOrderConeT(3) for _ in ids],opts).solve()
        if str(res.status) not in ('Solved','AlmostSolved'):break
        param=np.asarray(res.x);v=np.linalg.norm(W@param,axis=1);sols.append([float(param[-1]),float(v.max()),len(ids)])
        ids=np.unique(np.r_[ids,np.argsort(v)[-40:]])
        if v.max()<1.000002:break
    return K,param,sols


def main():
    tic=time.monotonic();m=Metric();loop=Loops(151,7);fine=Loops(2001,7);rows=[]
    for w in [[0,1],[1,0],[1,1],[1,-1]]:
        w=np.asarray(w,dtype=float);unit=np.asarray([w[1],-w[0]])/(w@w)
        seeds=[]
        for b in np.linspace(0,1,72,endpoint=False):
            C=np.zeros((15,2));C[0]=b*unit;d=loop.fun(w,C,m,False)[0];seeds.append((d,b))
        sel=[]
        for val,b in sorted(seeds):
            if all(abs((b-a+.5)%1-.5)>.095 for a in sel):sel.append(b)
            if len(sel)==(6 if w[0]==0 else 2):break
        rr=[]
        # Divide columns by their characteristic frequencies to condition the complete two-coordinate Euler system.
        pre=1/np.r_[1,np.arange(1,8)*TAU,np.arange(1,8)*TAU];pre=np.repeat(pre,2)
        for b in sel:
            z=np.zeros((15,2));z[0]=b*unit
            def obj(x):
                v,g=loop.fun(w,pre*x,m);return v,pre*g
            a=minimize(obj,z.ravel()/pre,method='L-BFGS-B',jac=True,options=dict(maxiter=170,gtol=3e-9,ftol=2e-14,maxls=24))
            ck=(a.x*pre).reshape(15,2);length,en=fine.fun(w,ck,m,False)
            rr.append((length,ck,dict(length=length,energy_upper=en,seed=float(b),iterations=a.nit)))
        best=min(rr,key=lambda a:a[0]);rows.append((w.astype(int).tolist(),best[1],best[2],len(rr)))
    p=np.stack(np.meshgrid((np.arange(113)+.31)/113,(np.arange(65)+.57)/65,indexing='ij'),axis=-1).reshape(-1,2)
    hs=np.stack(np.meshgrid((np.arange(201)+.447)/201,(np.arange(103)+.183)/103,indexing='ij'),axis=-1).reshape(-1,2)
    labs={};out=[]
    for axis in (0,1):
        k,pv,log=cal(m,p,4,axis,None)
        check=np.linalg.norm(np.linalg.solve(m.lower(hs),(basis(hs,k,axis)@pv)[:,:,None])[:,:,0],axis=1).max()
        out.append(dict(axis=axis,coefficient=float(pv[-1]),cross_period=float(pv[-2]),independent_norm_peak=float(check),ratio=float(pv[-1]/check),iterations=log))
        labs[str(axis)]=pv
    # Axis zero's cross period must vanish to price *every* class with nonzero first index;
    # retain the elementary ds form as an independent unconditional screen in that direction.
    d0=np.linalg.norm(np.linalg.solve(m.lower(hs),np.broadcast_to(np.array([1.,0.]),(len(hs),2))[:,:,None])[:,:,0],axis=1)
    result=dict(representatives=[(w,data,count) for w,ctrl,data,count in rows],calibrations=out,
                elementary_first_period=1/float(d0.max()),target_threshold=2*np.pi*.94906,
                covered_homologies='all tested representatives are genuine; norms have separate interval follow-up',
                target_scale_relative_uncertainty=m.scale_uncertainty,seconds=time.monotonic()-tic)
    np.savez_compressed('actual-periodic-loops-and-dual-calibration-potentials-of-the-fixed-torus-target.npz',w=np.asarray([w for w,*z in rows]),
         loops=np.stack([x[1] for x in rows]),modes=k,cal0=labs['0'],cal1=labs['1'])
    Path('whole-target-essential-loop-and-period-calibration-search.json').write_text(json.dumps(result))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
