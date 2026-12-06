"""Inverse Cartesian design on a genuinely closed S4 torus.

All periodic junctions are identities of the Fourier ansatz. Angular Gram
coefficients are minimized on a dealiased grid; independent denser checks
remain necessary. No metric certificate or convergence claim is implied.
"""
from __future__ import annotations
import argparse,json,os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np
from scipy.optimize import least_squares
from larger_torus_intrinsic_circle import Torus

class S4Torus(Torus):
    def __init__(self,ns,nq,over=2,a=.3,H=.3):
        self.ns,self.nq,self.a,self.H=ns,nq,a,H
        self.modes=[]
        for c in range(3):
            for j in range(nq):
                if c==1 and j==0:continue
                odd=(j%2==1) if c<2 else (j%2==0)
                for n in range(int(odd),ns+1):self.modes.append((c,n,j))
        self.s=2*np.pi*np.arange(over*(2*ns+1))/(over*(2*ns+1))
        self.q=2*np.pi*np.arange(over*4*nq)/(over*4*nq)
        self.shape=(len(self.s),len(self.q));self.size=np.prod(self.shape)
        self.B=self.basis(0,0);self.Bs=self.basis(1,0);self.Bq=self.basis(0,1)
        self.Bss=self.basis(2,0);self.Bsq=self.basis(1,1);self.Bqq=self.basis(0,2)
        self.index={m:i for i,m in enumerate(self.modes)}
        self.scaleE=a*a;self.scaleG=np.repeat((1+a*np.cos(self.s))**2,len(self.q));self.scaleF=np.sqrt(self.scaleE*self.scaleG)
        self.weights=(self.scaleE,self.scaleF,self.scaleG)
        self.gauge=np.zeros((4,len(self.modes)));self.gauge[0,self.index[0,0,0]]=1;self.gauge[1,self.index[0,1,0]]=1
        for i,(c,n,j) in enumerate(self.modes):
            if c==2:
                sf=np.sin(n*np.pi/2) if j%2==0 else np.cos(n*np.pi/2)
                self.gauge[2,i]=sf*(1+(-1)**j);self.gauge[3,i]=sf*(1-(-1)**j)
        self.reg=np.array([(n*n+4*j*j+1)**.75 for c,n,j in self.modes])
        self.target=np.array([1,a,2*a,2*H])
    def basis(self,a,b):
        B=np.zeros((3,self.size,len(self.modes)))
        def co(k):return k**b*np.cos(k*self.q+b*np.pi/2)
        def si(k):return k**b*np.sin(k*self.q+b*np.pi/2)
        for i,(c,n,j) in enumerate(self.modes):
            odd=(j%2==1) if c<2 else (j%2==0)
            sf=n**a*(np.sin(n*self.s+a*np.pi/2) if odd else np.cos(n*self.s+a*np.pi/2));k=2*j
            if c==0:
                B[0,:,i]=np.outer(sf,.5*(co(k+1)+co(k-1))).ravel()
                B[1,:,i]=np.outer(sf,.5*(si(k+1)-si(k-1))).ravel()
            elif c==1:
                B[0,:,i]=np.outer(sf,.5*(co(k+1)-co(k-1))).ravel()
                B[1,:,i]=np.outer(sf,.5*(si(k+1)+si(k-1))).ravel()
            else:B[2,:,i]=np.outer(sf,co(k)).ravel()
        return B
    def initial(self,clock=True):
        ss=2*np.pi*np.arange(max(64,8*self.ns))/max(64,8*self.ns)
        qq=2*np.pi*np.arange(max(256,32*self.nq))/max(256,32*self.nq)
        phi=np.tile(qq,(len(ss),1))
        if clock:
            q0=np.linspace(0,2*np.pi,4097);u=2*self.H*np.sin(2*q0);up=4*self.H*np.cos(2*q0);d=np.sqrt(1+u*u)
            er=np.array([np.cos(q0),np.sin(q0),0*q0]);et=np.array([-np.sin(q0),np.cos(q0),0*q0]);ez=np.array([0*q0,0*q0,1+0*q0])
            V=(ez+u*et)/d;Vp=(up*et-u*er)/d-V*u*up/(1+u*u)
            Cp=et-u*ez
            for i,s in enumerate(ss):
                speed=np.linalg.norm(Cp if clock=='bishop' else Cp+self.a*(np.cos(s)*et+np.sin(s)*Vp),axis=0)
                clockq=np.r_[0,np.cumsum((speed[:-1]+speed[1:])/2*np.diff(q0))];clockq*=2*np.pi/clockq[-1]
                phi[i]=np.interp(qq,clockq,q0)
        u=2*self.H*np.sin(2*phi);d=np.sqrt(1+u*u)
        beta=ss[:,None]+(.5*np.arcsin(2*self.H/np.sqrt(1+4*self.H*self.H)*np.cos(2*phi)) if clock=='bishop' else 0)
        X=(1+self.a*np.cos(beta))*np.cos(phi)-self.a*np.sin(beta)*u/d*np.sin(phi)
        Y=(1+self.a*np.cos(beta))*np.sin(phi)+self.a*np.sin(beta)*u/d*np.cos(phi)
        Z=self.H*np.cos(2*phi)+self.a*np.sin(beta)/d
        U=(X+1j*Y)*np.exp(-1j*qq[None,:]);fields=[U.real,U.imag,Z]
        coeff=[]
        for c,n,j in self.modes:
            odd=(j%2==1) if c<2 else (j%2==0)
            sf=np.sin(n*ss) if odd else np.cos(n*ss);qf=np.sin(2*j*qq) if c==1 else np.cos(2*j*qq)
            B=np.outer(sf,qf);coeff.append(np.sum(fields[c]*B)/np.sum(B*B))
        x=np.array(coeff)
        if clock=='bishop':return x
        return x+self.gauge.T@np.linalg.solve(self.gauge@self.gauge.T,self.target-self.gauge@x)
    def residual(self,x,gap,anchor,lam):
        S,Q,gram=self.parts(x);out=[self.minus_mean(f)/w for f,w in zip(gram,self.weights)]
        out.append(20*(self.gauge@x-self.target))
        if lam:out.append(lam*self.reg*(x-anchor))
        return np.concatenate(out)
    def jac(self,x,gap,anchor,lam):
        S,Q,_=self.parts(x)
        JE=2*np.einsum('cp,cpj->pj',S,self.Bs);JF=np.einsum('cp,cpj->pj',S,self.Bq)+np.einsum('cp,cpj->pj',Q,self.Bs);JG=2*np.einsum('cp,cpj->pj',Q,self.Bq)
        out=[self.minus_mean(j)/(w[:,None] if isinstance(w,np.ndarray) else w) for j,w in zip((JE,JF,JG),self.weights)]
        out.append(20*self.gauge)
        if lam:out.append(np.diag(lam*self.reg))
        return np.concatenate(out)
    def assess(self,x):
        out=super().assess(x);P=self.B@x;S=self.Bs@x;Q=self.Bq@x;nu=-np.cross(S.T,Q.T).T;nu/=np.maximum(np.linalg.norm(nu,axis=0),1e-30)
        off=[]
        for d in [-.27,0,.27]:
            Y=P+d*nu;p=np.hypot(Y[0],Y[1]);co=(Y[0]*Y[0]-Y[1]*Y[1])/np.maximum(p*p,1e-30)
            V=np.array([(p-1)*Y[0]/np.maximum(p,1e-30),(p-1)*Y[1]/np.maximum(p,1e-30),Y[2]-self.H*co]);v=np.linalg.norm(V,axis=0)
            off.append(dict(offset=d,minCylindricalRadius=float(np.min(p)),minRayRadius=float(np.min(v)),minRaySupport=float(np.min(np.sum(nu*V,axis=0)/np.maximum(v,1e-30)))))
        out['offsetSamples']=off;out['gauge']=list(self.gauge@x)
        return out

def main():
    p=argparse.ArgumentParser();p.add_argument('--ns',type=int,default=6);p.add_argument('--nq',type=int,default=5);p.add_argument('--height',type=float,default=.3);p.add_argument('--out',required=True);p.add_argument('--load');p.add_argument('--max',type=int,default=400);p.add_argument('--regularization',type=float,default=.001);a=p.parse_args()
    m=S4Torus(a.ns,a.nq,H=a.height);x=m.initial()
    if a.load:
        z=np.load(a.load)
        for mode,value in zip(z['modes'],z['x']):
            key=tuple(mode)
            if key in m.index:x[m.index[key]]=value
    anchor=x.copy();print(json.dumps({'initial':m.assess(x)}),flush=True);count=0
    def callback(intermediate_result):
        nonlocal count;count+=1
        if count%20==0:print(json.dumps({'iteration':count,'cost':float(intermediate_result.cost)}),flush=True)
    sol=least_squares(m.residual,x,jac=m.jac,args=(0,anchor,a.regularization),max_nfev=a.max,ftol=1e-12,xtol=1e-12,gtol=1e-11,callback=callback)
    np.savez(a.out,x=sol.x,modes=m.modes,ns=a.ns,nq=a.nq,H=a.height)
    fine=S4Torus(a.ns,a.nq,3,H=a.height)
    print(json.dumps(dict(ns=a.ns,nq=a.nq,H=a.height,cost=float(sol.cost),evaluations=sol.nfev,optimality=float(sol.optimality),grid=m.assess(sol.x),fine=fine.assess(sol.x))),flush=True)
if __name__=='__main__':main()
