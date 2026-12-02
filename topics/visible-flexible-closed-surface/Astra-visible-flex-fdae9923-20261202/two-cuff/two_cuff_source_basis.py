"""Extra six-jet-clamped radial coefficients on non-Fourier source angular channels."""
from functools import lru_cache
import argparse
import numpy as np
from two_cuff_open_field import OpenField,open_angular,make_open_keys
from two_cuff_fast_field import FastFifth
from two_cuff_joint import radial
from two_cuff_moments import quadrature

@lru_cache(maxsize=32)
def transform(m,L,width,b,order=32):
    u,weights=quadrature(order);w,wu,_=open_angular(m,L,width,b,tuple(u))
    H=[np.einsum('u,uci,ucj->ij',weights,g,g,optimize=True) for g in (w,wu)]
    M=H[0]+.01*H[1];n=3+6*m
    remove=np.linalg.solve(M[:n,:n],M[:n,n:])
    perp=np.vstack((-remove,np.eye(M.shape[0]-n)))
    S=perp.T@M@perp;S=.5*(S+S.T)
    ev,vec=np.linalg.eigh(S)
    chosen=ev>max(1e-10,1e-10*ev.max())
    basis=perp@(vec[:,chosen]/np.sqrt(ev[chosen]))
    # Deterministic sign for each simple retained eigendirection.
    for k in range(basis.shape[1]):
        ix=np.argmax(abs(basis[:,k]))
        if basis[ix,k]<0:basis[:,k]*=-1
    F=np.c_[np.eye(M.shape[0])[:,:n],basis]
    fixed=np.eye(M.shape[0])[:,n:]
    full=np.c_[F,fixed]
    assert np.max(abs(basis.T@M@basis-np.eye(basis.shape[1])))<1e-6
    return full,ev,chosen,H

def source_keys(j,m,r):
    channels=[(mm,c,tag) for _,mm,c,tag in make_open_keys(1,m)]
    channels.extend((0,k,2) for k in range(r))
    return [(jc,mm,c,tag) for jc in range(j) for mm,c,tag in channels]


class SourceField(FastFifth):
    def __init__(self,j,m,y,u,L,width,b):
        prior=OpenField(j,m,y,u,L,width,b);full,ev,choose,H=transform(m,L,width,b)
        rank=int(choose.sum());self.y=y;self.u=u;self.keys=source_keys(j,m,rank);self.rs=prior.rs
        self.nc=prior.nc+rank
        self.base=[np.c_[a[:,:prior.nc],np.zeros((len(y),rank)),a[:,prior.nc:]] for a in prior.base]
        self.ang=source_angular(m,L,width,b,tuple(u));self.J=None

@lru_cache(maxsize=128)
def source_angular(m,L,width,b,u):
    T=transform(m,L,width,b)[0]
    return tuple(np.einsum('uci,ij->ucj',g,T,optimize=True) for g in open_angular(m,L,width,b,u))

class SourceKernel:
    def __init__(self,layout,L,width,b,order):
        self.layout=layout;self.geom=(L,width,b)
        F,ev,chosen,original=transform(layout[1],L,width,b)
        if order!=32:
            u,w=quadrature(order);v=open_angular(layout[1],L,width,b,tuple(u))
            original=[np.einsum('u,uci,ucj->ij',w,q,q,optimize=True) for q in v[:2]]
        self.H=[F.T@h@F for h in original]
    def radial(self,y,x,jac=False):
        return radial(SourceField(*self.layout,y,np.array([0.]),*self.geom),x,self.H,jac)

def lift(path,out):
    f=np.load(path);keys=f['keys'];x=f['coeff'];j,m=keys[:,:2].max(0);j+=1
    L,width,b=[float(f[k]) for k in ('length','width','b')]
    T,ev,chosen,H=transform(m,L,width,b)
    newkeys=source_keys(j,m,int(chosen.sum()));mp=dict(zip(map(tuple,keys),x))
    v=np.array([mp.get(k,0.) for k in newkeys])
    np.savez(out,keys=np.array(newkeys),coeff=v,length=L,width=width,b=b)
    y=np.array([.019,.377,.506,.633,.879])
    u=(np.arange(41)+.13)*np.pi/41
    p=OpenField(j,m,y,u,L,width,b);q=SourceField(j,m,y,u,L,width,b)
    print('eigenvalues',ev.tolist(),'retained',int(chosen.sum()),'variables',len(v),
        'nested physical six-jet maximum',max(np.max(abs(a-c)) for a,c in zip(p.fields(x),q.fields(v))),flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('parent');a.add_argument('output');args=a.parse_args();lift(args.parent,args.output)
