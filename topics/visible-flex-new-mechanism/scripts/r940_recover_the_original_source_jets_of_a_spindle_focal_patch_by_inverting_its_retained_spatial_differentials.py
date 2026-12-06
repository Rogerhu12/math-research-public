"""Recover a retained incoming spatial two-jet from its exact outgoing physical chart."""
import numpy as np


def differential(X,fields,co,order):
    n=len(X)
    d=np.zeros_like(X);J=np.broadcast_to(np.eye(3),(n,3,3)).copy() if order else None
    H=np.zeros((n,3,3,3)) if order>=2 else None
    for f,c in zip(fields,co):
        if not c:continue
        radius=max(f.r,getattr(f,'rz',f.r));ids=np.flatnonzero(np.sum((X-f.C)**2,axis=1)<radius**2*(1+2e-14))
        if not len(ids):continue
        jet=f.read(X[ids],order);axis=c*f.e
        d[ids]+=jet[0][:,None]*axis
        if order:J[ids]+=axis[None,:,None]*jet[1][:,None,:]
        if order>=2:H[ids]+=axis[None,:,None,None]*jet[2][:,None,:,:]
    return d,J,H


def inverse_layer(W,N,fields,co):
    source=W[0].copy()
    for it in range(48):
        d,_,_=differential(source,fields,co,0);nxt=W[0]-d
        if np.max(abs(nxt-source))<1e-14:break
        source=nxt
    d,J,H=differential(source,fields,co,2)
    if np.max(abs(source+d-W[0]))>1.1e-13 or np.min(np.linalg.det(J))<=0:
        raise ArithmeticError("Previous compact ambient map has no verified numerical inverse here")
    Ji=np.linalg.inv(J)
    out=W.copy();out[0]=source;out[1:3]=np.einsum('nij,knj->kni',Ji,W[1:3])
    for k,(a,b) in enumerate(((1,1),(1,2),(2,2)),3):
        h=np.einsum('ndij,ni,nj->nd',H,out[a],out[b])
        out[k]=np.einsum('nij,nj->ni',Ji,W[k]-h)
    normal=np.einsum('nji,nj->ni',J,N)
    normal/=np.linalg.norm(normal,axis=1)[:,None]
    return out,normal


def inverse_height(W,N,law):
    z=W[0,:,2].copy()
    for _ in range(18):
        v,d,g=law(z)
        if np.min(v)<=0:raise ArithmeticError("Nonpositive height speed")
        res=z+g-W[0,:,2]
        if np.max(abs(res))<5e-15:break
        z-=res/v
    v,d,g=law(z)
    if np.max(abs(z+g-W[0,:,2]))>1e-13:raise ArithmeticError("The outgoing height does not invert")
    out=W.copy();out[0,:,2]=z;out[1:3,:,2]/=v
    for k,(a,b) in enumerate(((1,1),(1,2),(2,2)),3):
        out[k,:,2]=(W[k,:,2]-d*out[a,:,2]*out[b,:,2])/v
    n=N.copy();n[:,2]*=v;n/=np.linalg.norm(n,axis=1)[:,None]
    return out,n


def graph_vectors(X,N):
    axis=np.eye(3)[np.argmin(abs(N),axis=1)]
    U=np.cross(N,axis);U/=np.linalg.norm(U,axis=1)[:,None];V=np.cross(N,U)
    return np.stack((X,U,V,np.zeros_like(X),np.zeros_like(X),np.zeros_like(X)))


def restore(W,N,stages,M,t,after_height):
    Y,n=inverse_height(W,N,lambda z:M.law(t,z)) if after_height else (W.copy(),N.copy())
    for fs,owners,c in reversed(stages):Y,n=inverse_layer(Y,n,fs,c)
    return Y,n
