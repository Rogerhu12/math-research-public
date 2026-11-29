"""Analytic Cartesian two-jets for lifted annular maps and inversion of genuine monotone scalar coordinates."""
import numpy as np
from harmonic_lip_coordinates import TAU

def independent(x,q):
    n=len(x);I=np.broadcast_to(np.eye(2),(n,2,2)).copy()
    H=np.zeros((n,2,2,2))
    return (np.asarray(x),I[:,0],H[:,0]),(np.asarray(q),I[:,1],H[:,1])

def unary(vals,z):
    v,first,second=vals
    _,D,H=z
    return v,first[:,None]*D,first[:,None,None]*H+second[:,None,None]*D[:,:,None]*D[:,None,:]

def binary(vals,z,w):
    a,ax,aq,axx,axq,aqq=vals
    _,dx,hx=z;_,dq,hq=w
    DD=ax[:,None]*dx+aq[:,None]*dq
    HH=ax[:,None,None]*hx+aq[:,None,None]*hq
    HH+=axx[:,None,None]*dx[:,:,None]*dx[:,None,:]+aqq[:,None,None]*dq[:,:,None]*dq[:,None,:]
    HH+=axq[:,None,None]*(dx[:,:,None]*dq[:,None,:]+dq[:,:,None]*dx[:,None,:])
    return a,DD,HH

def stack(z,w):
    return np.stack((z[0],w[0]),axis=-1),np.stack((z[1],w[1]),axis=1),np.stack((z[2],w[2]),axis=1)

def increasing(fun,target,lo,hi):
    a=np.broadcast_to(lo,np.shape(target)).astype(float).copy()
    b=np.broadcast_to(hi,np.shape(target)).astype(float).copy()
    lower=fun(a)[0];upper=fun(b)[0]
    bound=2.e-12*(1+abs(lower)+abs(upper))
    if np.any(target<lower-bound) or np.any(target>upper+bound):
        raise ArithmeticError("actual annular inversion target lies outside its endpoint range")
    denom=upper-lower
    if np.any(denom<=0):raise ArithmeticError("non-increasing actual scalar endpoint range")
    v=a+(b-a)*np.clip((target-lower)/denom,0.,1.)
    for it in range(48):
        val,der=fun(v);r=val-target
        if not np.all(np.isfinite(r)) or np.any(der<=0):raise ArithmeticError("nonpositive true scalar inverse derivative")
        done=abs(r)<3.e-14*(1+abs(target))
        if np.all(done):return v
        a=np.where(r<0,v,a);b=np.where(r>0,v,b)
        w=v-r/der
        v=np.where(done,v,np.where((w>a)&(w<b),w,(a+b)/2))
    val,_=fun(v)
    if np.max(abs(val-target))>2.e-11:raise ArithmeticError("genuine scalar inverse failed to converge")
    return v

def implicit(vals,value,target,other):
    _,dy,dq,dyy,dyq,dqq=vals
    _,dt,ht=target;_,dp,hp=other
    d=(dt-dq[:,None]*dp)/dy[:,None]
    h=ht-dq[:,None,None]*hp
    h-=dyy[:,None,None]*d[:,:,None]*d[:,None,:]+dqq[:,None,None]*dp[:,:,None]*dp[:,None,:]
    h-=dyq[:,None,None]*(d[:,:,None]*dp[:,None,:]+dp[:,:,None]*d[:,None,:])
    return value,d,h/dy[:,None,None]
