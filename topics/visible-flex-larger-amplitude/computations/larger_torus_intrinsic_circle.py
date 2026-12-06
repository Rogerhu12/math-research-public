"""Cartesian Fourier search for a closed torus with an intrinsic circle action.

This is a design search, not an isometry or embedding certificate. The fixed
Fourier parities enforce both material periods and the physical reflection
junctions exactly. The angular mean of every Gram entry is left free. Metric
tails are checked on an independent, finer grid after each solve.
"""
from __future__ import annotations
import argparse, json, os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np
from scipy.optimize import least_squares

class Torus:
    def __init__(self,ns,nq,over=1):
        self.ns,self.nq=ns,nq
        self.modes=[]
        for c in (0,1):
            for n in range(ns+1):
                for k in range(1,2*nq,2): self.modes.append((c,n,k))
        for n in range(1,ns+1):
            for k in range(0,2*nq,2): self.modes.append((2,n,k))
        self.s=2*np.pi*np.arange(over*(2*ns+1))/(over*(2*ns+1))
        self.q=2*np.pi*np.arange(over*4*nq)/(over*4*nq)
        self.shape=(len(self.s),len(self.q));self.size=np.prod(self.shape)
        self.B=self.basis(0,0);self.Bs=self.basis(1,0);self.Bq=self.basis(0,1)
        self.Bss=self.basis(2,0);self.Bsq=self.basis(1,1);self.Bqq=self.basis(0,2)
        self.index={m:i for i,m in enumerate(self.modes)}
        self.scaleE=.35**2
        self.scaleG=np.repeat((1+.35*np.cos(self.s))**2,len(self.q))
        self.scaleF=np.sqrt(self.scaleE*self.scaleG)
        self.weights=(self.scaleE,self.scaleF,self.scaleG)
        self.gauge=np.zeros((4,len(self.modes)))
        for c in (0,1):
            self.gauge[0,self.index[c,0,1]]=.5
            self.gauge[1,self.index[c,1,1]]=.5
        self.gauge[2,self.index[2,1,0]]=1
        for i,(c,n,k) in enumerate(self.modes):
            if c==0:self.gauge[3,i]=1
            elif c==1:self.gauge[3,i]=-np.sin(k*np.pi/2)
        self.reg=np.array([(n*n+k*k)**1.5 for c,n,k in self.modes])
    def basis(self,a,b):
        B=np.zeros((3,self.size,len(self.modes)))
        for j,(c,n,k) in enumerate(self.modes):
            fs=n**a*(np.sin(n*self.s+a*np.pi/2) if c==2 else np.cos(n*self.s+a*np.pi/2))
            fq=k**b*(np.sin(k*self.q+b*np.pi/2) if c==1 else np.cos(k*self.q+b*np.pi/2))
            B[c,:,j]=np.outer(fs,fq).ravel()
        return B
    def base(self,second=0):
        x=np.zeros(len(self.modes))
        for c in (0,1):
            x[self.index[c,0,1]]=1;x[self.index[c,1,1]]=.35
            if self.ns>=2:x[self.index[c,2,1]]=second
        x[self.index[2,1,0]]=.35
        return x
    def minus_mean(self,x):
        y=x.reshape(*self.shape,*x.shape[1:])
        return (y-y.mean(axis=1,keepdims=True)).reshape(x.shape)
    def parts(self,x):
        S=self.Bs@x;Q=self.Bq@x
        E=np.sum(S*S,axis=0);F=np.sum(S*Q,axis=0);G=np.sum(Q*Q,axis=0)
        return S,Q,(E,F,G)
    def residual(self,x,gap,anchor,lam):
        S,Q,gram=self.parts(x)
        out=[self.minus_mean(f)/w for f,w in zip(gram,self.weights)]
        out.append(10*(self.gauge@x-[1,.35,.35,gap]))
        if lam:out.append(lam*self.reg*(x-anchor))
        return np.concatenate(out)
    def jac(self,x,gap,anchor,lam):
        S,Q,_=self.parts(x)
        JE=2*np.einsum('cp,cpj->pj',S,self.Bs)
        JF=np.einsum('cp,cpj->pj',S,self.Bq)+np.einsum('cp,cpj->pj',Q,self.Bs)
        JG=2*np.einsum('cp,cpj->pj',Q,self.Bq)
        out=[self.minus_mean(j)/(w[:,None] if isinstance(w,np.ndarray) else w) for j,w in zip((JE,JF,JG),self.weights)]
        out.append(10*self.gauge)
        if lam:out.append(np.diag(lam*self.reg))
        return np.concatenate(out)
    def assess(self,x):
        S,Q,gram=self.parts(x);E,F,G=gram
        normals=np.cross(S.T,Q.T).T;area=np.linalg.norm(normals,axis=0);normals/=np.maximum(area,1e-30)
        L=np.sum(normals*(self.Bss@x),axis=0);M=np.sum(normals*(self.Bsq@x),axis=0);N=np.sum(normals*(self.Bqq@x),axis=0)
        det=E*G-F*F;H=(G*L-2*F*M+E*N)/np.maximum(det,1e-30)/2
        K=(L*N-M*M)/np.maximum(det,1e-30);C=np.max(np.abs(H)+np.sqrt(np.maximum(H*H-K,0)))
        dE=self.minus_mean(E);dF=self.minus_mean(F);dG=self.minus_mean(G)
        Em=E-dE;Fm=F-dF;Gm=G-dG
        a=dE/Em;b=(dF-Fm*dE/Em)/np.sqrt(np.maximum(Em*Gm-Fm*Fm,1e-30));d=(dG-2*Fm*dF/Em+Fm*Fm*dE/Em**2)/(Gm-Fm*Fm/Em)
        err=np.max(np.abs((a+d)/2)+np.hypot((a-d)/2,b))
        P=(self.B@x).T;radius=np.linalg.norm(P,axis=1);radial=np.hypot(P[:,0],P[:,1]);D=2*np.max(radius)
        return dict(relativeGram=float(err),sampleC=float(C),centeredD=float(D),CD=float(C*D),minArea=float(np.min(area)),minRadius=float(np.min(radial)),gap=float(self.gauge[3]@x),gapD=float((self.gauge[3]@x)/D))

def main():
    p=argparse.ArgumentParser();p.add_argument('--ns',type=int,default=5);p.add_argument('--nq',type=int,default=4);p.add_argument('--gap',type=float,default=.04);p.add_argument('--second',type=float,default=0);p.add_argument('--load');p.add_argument('--out',required=True);p.add_argument('--max',type=int,default=500);p.add_argument('--regularization',type=float,default=1e-9);a=p.parse_args()
    m=Torus(a.ns,a.nq);x=m.base(a.second)
    if a.load:
        z=np.load(a.load);old=z['modes'];oldx=z['x']
        for mode,value in zip(old,oldx):
            key=tuple(mode)
            if key in m.index:x[m.index[key]]=value
    anchor=x.copy()
    x+=m.gauge[3]*(a.gap-m.gauge[3]@x)/(m.gauge[3]@m.gauge[3])
    count=0
    def callback(intermediate_result):
        nonlocal count;count+=1
        r=intermediate_result
        if count%25==0:print(json.dumps(dict(iteration=count,cost=float(r.cost),optimality=float(getattr(r,'optimality',0)))) ,flush=True)
    sol=least_squares(m.residual,x,jac=m.jac,args=(a.gap,anchor,a.regularization),max_nfev=a.max,ftol=1e-13,xtol=1e-13,gtol=1e-12,callback=callback)
    dense=Torus(a.ns,a.nq,4);report=dict(ns=a.ns,nq=a.nq,requestedGap=a.gap,cost=float(sol.cost),maxResidual=float(np.max(np.abs(m.residual(sol.x,a.gap,anchor,0)))),optimality=float(sol.optimality),evaluations=sol.nfev,grid=m.assess(sol.x),fine=dense.assess(sol.x))
    np.savez(a.out,x=sol.x,modes=m.modes,ns=a.ns,nq=a.nq)
    print(json.dumps(report),flush=True)
if __name__=='__main__':main()
