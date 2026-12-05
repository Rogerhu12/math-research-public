"""Global horizontal shears and radius-dependent rigid motions of one complete marked cap."""
import numpy as np


def step(x, intervals):
    lo,hi=np.asarray(intervals,dtype=float).T
    if np.any(hi<=lo):
        raise ValueError('Inverted transition interval')
    t=np.clip((x[:,None]-lo)/(hi-lo),0.,1.)
    return (t**3*(10+t*(-15+6*t)),30*t**2*(1-t)**2/(hi-lo),
            60*t*(1-t)*(1-2*t)/(hi-lo)**2)


def rotate(v,axis,angle):
    unit=np.eye(3)[axis]
    shape=(len(angle),)+(1,)*(v.ndim-1)
    sine,cosine=np.sin(angle).reshape(shape),np.cos(angle).reshape(shape)
    return v*cosine+np.cross(unit,v)*sine+(v@unit)[...,None]*unit*(1-cosine)


def translated_jets(F,height,C):
    X,T,H=F['X'],F['T'],F['acc']
    B,D,E=step(X[:,2],height)
    a,b,d=(v@C for v in (B,D,E))
    z=T[:,:,2]
    Y,U,V=X.copy(),T.copy(),H.copy()
    Y[:,:2]+=a
    U[:,:,:2]+=z[:,:,None]*b[:,None,:]
    V[:,:,:,:2]+=H[:,:,:,2,None]*b[:,None,None,:]+z[:,:,None,None]*z[:,None,:,None]*d[:,None,None,:]
    return Y,U,V


def pose(F,c,pole,height,radii):
    """Return all six jets on the same material coordinates. The pole is the physical pre-translation pole."""
    nc=2*len(height);sh=np.asarray(c[:nc]).reshape(-1,2);ang=np.asarray(c[nc:]).reshape(-1,3)
    ctr=np.asarray(pole,dtype=float).copy();ctr[:2]+=sh.sum(axis=0)
    X,T,H=translated_jets(F,height,sh)
    D=X-ctr;r=np.linalg.norm(D,axis=1)
    r_safe=np.where(r>0,r,1.)
    ri=np.einsum('ni,nji->nj',D,T)/r_safe[:,None]
    rij=(T@T.transpose(0,2,1)+np.einsum('ni,njki->njk',D,H)-ri[:,:,None]*ri[:,None,:])/r_safe[:,None,None]
    B,B1,B2=step(r,radii)
    value=(1-B)@ang;slope=-B1@ang;accel=-B2@ang
    for axis in range(3):
        a=value[:,axis];ai=slope[:,axis,None]*ri
        aij=slope[:,axis,None,None]*rij+accel[:,axis,None,None]*ri[:,:,None]*ri[:,None,:]
        unit=np.eye(3)[axis];cross_D=np.cross(unit,D);cross_T=np.cross(unit,T)
        V=(H+ai[:,:,None,None]*cross_T[:,None,:,:]+ai[:,None,:,None]*cross_T[:,:,None,:]
           +aij[:,:,:,None]*cross_D[:,None,None,:]
           +ai[:,:,None,None]*ai[:,None,:,None]*np.cross(unit,cross_D)[:,None,None,:])
        H=rotate(V,axis,a)
        T=rotate(T+ai[:,:,None]*cross_D[:,None,:],axis,a)
        D=rotate(D,axis,a)
    return dict(X=ctr+D,T=T,acc=H)


def frame(F):
    T,H=F['T'],F['acc'];G=T@T.transpose(0,2,1)
    N=np.cross(T[:,1],T[:,0]);N/=np.linalg.norm(N,axis=1)[:,None]
    II=-np.einsum('ni,njki->njk',N,H);L=np.linalg.inv(np.linalg.cholesky(G))
    return dict(**F,N=N,G=G,II=II,K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1)))


def coefficients(s,C):
    j=min(3,int(np.floor(4*s)));v=np.clip(4*s-j,0.,1.)
    w=v**3*(10+v*(-15+6*v))
    return (1-w)*C[j]+w*C[j+1]


def hard(X,N,c,pole,height,radii):
    top=X[:,2]>1.
    if np.any(X[~top,2]>=np.min(np.asarray(height)[:,0])) or np.any(X[top,2]<=np.max(np.asarray(height)[:,1])):
        raise ValueError('A donor lies outside the constant part of the horizontal field')
    nc=2*len(height);sh=c[:nc].reshape(-1,2).sum(axis=0)
    ang=c[nc:].reshape(-1,3).sum(axis=0)
    D=X[top]-pole;Q=N[top].copy()
    if max(np.linalg.norm(D,axis=1))>=np.min(np.asarray(radii)[:,0]):
        raise ValueError('A sampled hard cap point is outside the rigid inner region')
    for axis in range(3):
        a=np.full(len(D),ang[axis]);D=rotate(D,axis,a);Q=rotate(Q,axis,a)
    Y=X.copy();NN=N.copy()
    Y[top]=D+pole;Y[top,:2]+=sh;NN[top]=Q
    return Y,NN


def tangents(F,c,pole,height,radii):
    """Evaluate only the two physical tangent rows when an area or energy uses no Hessian."""
    n=2*len(height);sh=c[:n].reshape(-1,2);ang=c[n:].reshape(-1,3)
    ctr=np.asarray(pole).copy();ctr[:2]+=sh.sum(axis=0)
    B,B1,_=step(F['X'][:,2],height);D=F['X'].copy()-ctr;D[:,:2]+=B@sh
    T=F['T'].copy();T[:,:,:2]+=T[:,:,2,None]*(B1@sh)[:,None,:]
    r=np.linalg.norm(D,axis=1)
    ri=np.einsum('ni,nji->nj',D,T)/np.where(r>0,r,1)[:,None]
    B,B1,_=step(r,radii);vals=(1-B)@ang;slopes=-B1@ang
    for axis in range(3):
        ai=slopes[:,axis,None]*ri
        T=rotate(T+ai[:,:,None]*np.cross(np.eye(3)[axis],D)[:,None,:],axis,vals[:,axis])
        D=rotate(D,axis,vals[:,axis])
    return T
