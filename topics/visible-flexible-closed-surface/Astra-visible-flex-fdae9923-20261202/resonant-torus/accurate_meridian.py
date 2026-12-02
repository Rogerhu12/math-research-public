"""Uniform partial-panel Simpson evaluation of the same exact resonant meridian."""
from functools import lru_cache
import numpy as np
from scipy.special import roots_legendre

LD=np.longdouble
PI=np.arccos(LD(-1));GG=LD(float(.1));P=LD(float(.17));HH=LD(float(.061))
C,D,K=map(LD,(-.5014824793677607,.7931279734076653,.06410821791077513))
def tangent(y):
    y=np.asarray(y,dtype=LD);left=y<=LD(.5)
    th=np.where(left,2*PI*y,PI*(2*y-1));c=np.where(left,C,D);k=np.where(left,K,0)
    s,t=np.sin(th),np.cos(th);ph=PI*y*y*(3-2*y)+c*s**3+k*s**3*t
    p1=6*PI*y*(1-y)+6*PI*c*s*s*t+2*PI*k*(3*s*s*t*t-s**4)
    a=1+GG*(np.hypot(p1,LD(.5))-4)
    return np.stack((a*np.sin(ph),a*np.cos(ph)),axis=-1)
@lru_cache(maxsize=2)
def table(N=65536):
    assert N%2==0
    y=np.arange(N+1,dtype=LD)/N;v=tangent(y);w=tangent((y[:-1]+y[1:])/2)
    p=np.concatenate((np.zeros((1,2),dtype=LD),np.cumsum((v[:-1]+4*w+v[1:])/(6*N),axis=0,dtype=LD)))
    return v,p
def positions(y,N=65536):
    yy=np.asarray(y,dtype=LD);n=np.minimum((yy*N).astype(int),N-1);l=n.astype(LD)/N
    v,p=table(N);h=(yy-l)[:,None]
    z=p[n]+h*(v[n]+4*tangent((l+yy)/2)+tangent(yy))/6
    return np.asarray(z+np.array([P,HH]),dtype=float)
def gauss(y,order,panels):
    y=np.asarray(y,dtype=LD);out=np.zeros((len(y),2),dtype=LD);x,w=roots_legendre(order)
    for l,r in zip(np.arange(panels)/panels,np.arange(1,panels+1)/panels):
        h=np.clip(y-l,0,r-l);t=l+h[:,None]*(1+x)/2
        out+=h[:,None]*np.einsum('iyc,y->ic',tangent(t),w)/2
    return np.asarray(out+np.array([P,HH]),dtype=float)
def audit():
    grid=np.unique(np.r_[0.,(np.arange(1003)+.39)/1003,.237,.573,.821,1.])
    true=positions(grid);d=2e-5;y=np.array([.237,.573,.821])
    for label,f in [('GL64-2',lambda z:gauss(z,64,2)),('GL128-2',lambda z:gauss(z,128,2)),
                     ('GL256-2',lambda z:gauss(z,256,2)),('GL16-32',lambda z:gauss(z,16,32)),('Simpson',positions)]:
        err=np.max(abs(f(grid)-true),axis=0);fd=(f(y+d)-f(y-d))/(2*d);der=np.max(abs(fd-tangent(y).astype(float)),axis=1)
        print(label,'full sampled position differences',err.tolist(),'three FD at .237/.573/.821',der.tolist(),
              'literal r/z .821',f(y)[-1].tolist(),flush=True)
if __name__=='__main__':audit()
