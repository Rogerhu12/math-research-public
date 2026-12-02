"""Both angular polarizations, with all previously certified physical cuff traces kept."""
from functools import lru_cache
import sys
import numpy as np
from two_cuff_physical import keys,rot
from two_cuff_fast_field import FastFifth,angular_factory,radial_factory
from two_cuff_joint import radial
from two_cuff_moments import quadrature

def channels(m):
    even=[(kk,c,0) for _,kk,c in keys(1,m)]
    odd=[(mm,c,1) for mm in range(m+1) for c in range(3) if mm or c==1]
    return even,odd

def make_open_keys(j,m):
    a,b=channels(m)
    return [(jj,mm,c,k) for jj in range(j) for mm,c,k in a+b]

@lru_cache(maxsize=64)
def open_angular(m,length,width,b,ut):
    old=angular_factory(m,length,width,b,ut);even,odd=channels(m);ns=len(even)
    u=np.array(ut);extra=[[],[],[]]
    for mm,c,_ in odd:
        f=np.zeros((len(u),3));fu=f.copy()
        if c==1:f[:,c]=np.cos(2*mm*u);fu[:,c]=-2*mm*np.sin(2*mm*u)
        else:f[:,c]=np.sin(2*mm*u);fu[:,c]=2*mm*np.cos(2*mm*u)
        for col,v in zip(extra,(f,fu+rot(f),-(2*mm)**2*f+2*rot(fu)+rot(rot(f)))):col.append(v)
    return tuple(np.concatenate((v[:,:,:ns],np.stack(ex,axis=-1),v[:,:,ns:]),axis=2) for v,ex in zip(old,extra))

class OpenField(FastFifth):
    def __init__(self,j,m,y,u,length,width,b):
        self.y,self.u=y,u;self.keys=make_open_keys(j,m)
        rs,base,nc=radial_factory(j,m,length,width,tuple(y))
        self.rs=rs
        self.nc=3+6*m
        self.base=[np.c_[v[:,:nc],np.zeros((len(y),self.nc-nc)),v[:,nc:]] for v in base]
        self.ang=open_angular(m,length,width,b,tuple(u));self.J=None

class OpenKernel:
    def __init__(self,shape,length,width,b,order):
        self.shape=shape;self.geom=(length,width,b)
        u,weights=quadrature(order)
        f=open_angular(shape[1],*self.geom,tuple(u))
        self.H=[np.einsum('u,uci,ucj->ij',weights,M,M,optimize=True) for M in f[:2]]
    def radial(self,y,x,jac=False):
        return radial(OpenField(*self.shape,y,np.array([0.]),*self.geom),x,self.H,jac)

def make_seed(path,out,amplitude):
    f=np.load(path);prev=f['keys'];x=f['coeff'];j,m=prev[:,:2].max(0);j+=1
    key=make_open_keys(j,m);old=dict(zip(map(tuple,prev),x))
    v=np.array([old.get((jj,mm,c),0.) if tag==0 else 0. for jj,mm,c,tag in key])
    # Independent frequencies and radial supports, all sixth-order clamped.
    src={(0,1,0,1):1.,(1,2,2,1):-.82,(2,3,1,1):.61,(3,1,2,1):-.47,(1,4,0,1):.33}
    v+=amplitude*np.array([src.get(k,0.) for k in key])
    np.savez(out,keys=np.array(key),coeff=v,length=f['length'],width=f['width'],b=f['b'])
    return v

if __name__=='__main__':make_seed(sys.argv[1],sys.argv[2],float(sys.argv[3]))
