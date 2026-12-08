"""Whole marked torus relabeling driven by all-phase affine-orthogonal metric stress."""
import hashlib
from collections import OrderedDict

import numpy as np


def product(a,b):
    y=a*b[:,0,None]+b*a[:,0,None]
    y[:,0]=a[:,0]*b[:,0]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2))):
        y[:,3+k]+=a[:,i]*b[:,j]+a[:,j]*b[:,i]
    return y


class Modes:
    def __init__(self,marks,ell=.12):
        self.marks=np.asarray(marks);self.ell=ell
        self.freq=np.array([(i,j) for i in range(0,6) for j in range(-3,4) if i or j>0])
        self.omega=2*np.pi*self.freq
        self.cached=OrderedDict();self.bytes=0

    def anchor(self,x):
        h=np.zeros((len(x),6));h[:,0]=1.
        for p in self.marks:
            a=2*np.pi*(x-p)
            co=np.cos(a);si=np.sin(a)
            # The sine-square expression evaluates exactly to zero at the stored mark.
            g=2*np.sum(np.sin(a/2)**2,axis=1)
            e=np.exp(-g/self.ell);v=np.empty_like(h)
            v[:,0]=-np.expm1(-g/self.ell)
            d=2*np.pi*si
            v[:,1:3]=e[:,None]*d/self.ell
            for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
                z=(2*np.pi)**2*co[:,i] if i==j else 0.
                v[:,3+k]=e*(z/self.ell-d[:,i]*d[:,j]/self.ell**2)
            h=product(h,v)
        return h

    def jets(self,x):
        key=None
        if len(x)>120:
            key=(x.shape,x.dtype.str,hashlib.blake2s(np.ascontiguousarray(x).view(np.uint8),digest_size=16).digest())
            if key in self.cached:
                z=self.cached.pop(key);self.cached[key]=z;return z
        a=x@self.omega.T;co,si=np.cos(a),np.sin(a)
        n=len(x);count=1+2*len(self.omega);b=np.zeros((n,6,count));b[:,0,0]=1.
        for k,(i,j) in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
            phase=(i+j)%4
            multiplier=self.omega[:,0]**i*self.omega[:,1]**j
            b[:,k,1::2]=multiplier*(co,-si,-co,si)[phase]
            b[:,k,2::2]=multiplier*(si,co,-si,-co)[phase]
        h=self.anchor(x);out=b*h[:,0,None,None]+b[:,0,None,:]*h[:,:,None]
        out[:,0]=b[:,0]*h[:,0,None]
        for k,(i,j) in enumerate(((1,1),(1,2),(2,2))):
            out[:,3+k]+=b[:,i]*h[:,j,None]+b[:,j]*h[:,i,None]
        if key is not None:
            self.cached[key]=out;self.bytes+=out.nbytes
            while self.bytes>150_000_000:
                _,old=self.cached.popitem(last=False);self.bytes-=old.nbytes
        return out

    def bound(self,C):
        # Per-anchor sqrt(sum sin^2) <=sqrt(2g); use exp(-g/ell)sqrt(2g)<=sqrt(ell).
        n=self.marks.shape[0]
        freq=np.r_[0.,np.repeat(np.linalg.norm(self.omega,axis=1),2)]
        return float(np.max(np.linalg.norm(C,axis=2)@(freq+2*np.pi*n/np.sqrt(self.ell))))


class Relabel:
    def __init__(self,shape,knots,C,modes,basis):
        self.shape=shape;self.knots=knots;self.C=C;self.modes=modes;self.basis=basis
        if modes.bound(C)>=.8:raise ValueError('the marked torus chart lacks invertibility')
    def six(self,t,x):
        b=self.basis(self.knots,np.array([t]))[0];v=np.einsum('k,kcd->cd',b,self.C)
        u=self.modes.jets(x)@v
        q=(x+u[:,0])%1;T=np.eye(2)[None]+u[:,1:3]
        w=self.shape.six(t,q);e=w[:,1:3]
        second=w[:,[3,4,4,5]].reshape(-1,2,2,3)
        out=w.copy();out[:,1:3]=T@e
        curved=np.einsum('pia,pjb,pabd->pijd',T,T,second,optimize=True)
        out[:,3:]=curved.reshape(-1,4,3)[:,[0,1,3]]+u[:,3:]@e
        return out


def controls(raw,H,x,loads,times,knots,marks):
    modes=Modes(marks);B=modes.jets(x)
    Z=np.linalg.inv(np.linalg.cholesky(H(x)))
    true_load=np.einsum('pia,tpib->tpab',Z,loads,optimize=True)
    T=raw[:,:,1:3];S=raw[:,:,[3,4,4,5]].reshape(len(times),len(x),2,2,3)
    a=np.einsum('tpid,tpijd->tpj',true_load,S,optimize=True)
    d=np.einsum('tpid,tpjd->tpij',true_load,T,optimize=True)
    work=np.einsum('tpj,pb->tbj',a,B[:,0],optimize=True)+np.einsum('tpij,pib->tbj',d,B[:,1:3],optimize=True)
    omega=np.r_[0.,np.repeat(np.linalg.norm(modes.freq,axis=1),2)]
    pre=1/(1+.12*omega**2)**1.5
    smooth=np.exp(-((times[:,None]-knots[None,:])/(.14*knots[-1]))**2)
    out=-np.einsum('tk,tbj,b->kbj',smooth,work,pre,optimize=True)
    maxj=modes.bound(out)
    out*=.07/max(1e-30,maxj)
    actual=modes.jets(marks)[:,0]
    return modes,out,dict(bound=modes.bound(out),largest_coefficient=float(abs(out).max()),
        marked_value_basis=float(abs(actual).max()),basis_norm_before=float(maxj))
