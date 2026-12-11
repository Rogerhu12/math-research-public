"""Shape loads of short intrinsic harmonic waves carried by the geometric mean of the two canonical torus area probabilities."""
import math
import numpy as np
from exact_periods import gradient,minusdiv


def axes(H):
    L=np.linalg.eigvalsh(H)[0];bound=max(H[0,0],H[1,1])
    cap=int(np.ceil(np.sqrt(bound/L)))+1;cand=[]
    for i in range(cap+1):
        for j in range(-cap,cap+1):
            if (i==0 and j<=0) or math.gcd(i,abs(j))!=1:continue
            k=np.array([i,j],int);v=float(k@H@k)
            if v<=bound*(1+2e-14):cand.append((v,i,j))
    cand.sort();v0,i,j=cand[0]
    for v1,u,v in cand:
        if i*v-j*u:return [(np.array([i,j]),1.),(np.array([u,v]),np.sqrt(v1/v0))]
    raise ArithmeticError('two independent integral harmonic waves required')


class Spectrum:
    def __init__(self,d,ks):
        self.d=d;self.ks=ks;self.values=[]
        for k,scale in ks:
            w=d.p.D@k;e=np.einsum('...i,...ij,...j->...',w,d.p.C,w);v=np.sqrt(e/e.mean())
            U=d.p.U@k;Z=np.exp(2j*np.pi*U)
            for n in (1,2,3):
                I=np.mean(d.u*v*Z**n)
                self.values.append((I,4+2*n*scale))

    def discrepancy(self,target):
        signed=np.array([(abs(a)-abs(c))/scale for (a,scale),(c,_) in zip(self.values,target.values)])
        j=int(np.argmax(abs(signed)));return float(abs(signed[j])),j,float(np.sign(signed[j]))

    def gradient(self,j,sign):
        d=self.d;p=d.p;k,_=self.ks[j//3];n=j%3+1;I,scale=self.values[j]
        w=p.D@k;e=np.einsum('...i,...ij,...j->...',w,p.C,w);E=e.mean()
        v=np.sqrt(e/E);U=p.U@k;z=np.exp(2j*np.pi*n*U);phase=np.conj(I)/abs(I) if abs(I)>1e-14 else 1.
        phi=sign*np.real(phase*z)/scale
        ds=sign*np.real(phase*(2j*np.pi*n)*z)*d.u*v/scale
        value=phi*d.u*v;f=value.mean()
        alpha=.5*(value-f*d.u**2);beta=.5*(value/e-f/E)
        cw=(p.C@w[...,None])[...,0]
        rhs=minusdiv(2*beta[...,None]*cw,p.k,p.l)+ds-ds.mean()
        adj=gradient(p.solve(rhs),p.k,p.l)
        S=beta[...,None,None]*(w[...,None]*w[...,None,:])-.5*(adj[...,None]*w[...,None,:]+w[...,None]*adj[...,None,:])
        vol=alpha+np.einsum('...ij,...ij->...',S,p.C)
        DG=.5*vol[...,None,None]*p.inverse-p.density[...,None,None]*(p.inverse@S@p.inverse)
        return 2*(DG@d.T)
