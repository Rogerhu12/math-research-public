"""Curvature of a spatial partition of actual induced metrics; no third derivatives of X."""
import numpy as np

PAIRS=((0,0),(0,1),(1,1))
def dot(a,b):return np.einsum('...i,...i->...',a,b,optimize=True)


def columns(X):
    """Six coefficient jets multiply ten quadratic world-jet expressions, without conjugation."""
    X=np.asarray(X)
    T=X[...,1:3,:];D=X[...,[3,4,4,5],:].reshape(*X.shape[:-2],2,2,3)
    G=T@T.swapaxes(-1,-2)
    M=np.zeros((*X.shape[:-2],6,10),dtype=X.dtype)
    for j,(a,b) in enumerate(PAIRS):
        M[...,0,j]=G[...,a,b]
        for k in range(2):
            slot=3+2*j+k;M[...,0,slot]=dot(D[...,a,b,:],T[...,k,:])
            for i in range(2):
                M[...,1+i,slot]=.5*((i==a)*G[...,b,k]+(i==b)*G[...,a,k]-(i==k)*G[...,a,b])
    aa,ab,bb=X[...,3,:],X[...,4,:],X[...,5,:]
    pu,pv=X[...,1,:],X[...,2,:]
    M[...,0,9]=dot(aa,bb)-dot(ab,ab)
    M[...,1,9]=dot(pu,bb)-dot(pv,ab)
    M[...,2,9]=dot(pv,aa)-dot(pu,ab)
    M[...,3,9]=-G[...,1,1]/2
    M[...,4,9]=G[...,0,1]
    M[...,5,9]=-G[...,0,0]/2
    return M


def sym(v):
    return v[...,[0,1,1,2]].reshape(*v.shape[:-1],2,2)


def scalar(m):
    H=sym(m[...,:3]);iv=np.linalg.inv(H);det=np.linalg.det(H)
    aa,ab,bb=[m[...,i:i+2] for i in (3,5,7)]
    ia,ib,ic=[np.einsum('...ij,...j->...i',iv,v,optimize=True) for v in (aa,ab,bb)]
    N=m[...,9]-dot(aa,ic)+dot(ab,ib);K=N/det
    # Full directional covector for the signed curvature. Here the three
    # independent H entries are (H11,H12,H22), so the off-diagonal load doubles.
    stress=.5*(ia[...,None]*ic[...,None,:]+ic[...,None]*ia[...,None,:])-ib[...,None]*ib[...,None,:]-N[...,None,None]*iv
    grad=np.concatenate([np.stack([stress[...,0,0],2*stress[...,0,1],stress[...,1,1]],axis=-1),-ic,2*ib,-ia,
                         np.ones((*H.shape[:-2],1))],axis=-1)/det[...,None]
    return H,K,grad


def mixture(X,w):
    cols=columns(X);m=np.einsum('tprk,tpr->pk',cols,w,optimize=True)
    return (*scalar(m),m,cols)


def direct_gauss(X):
    T=X[...,1:3,:];g=T@T.swapaxes(-1,-2);normal=np.cross(T[...,0,:],T[...,1,:])
    N=normal/np.linalg.norm(normal,axis=-1)[...,None]
    h=np.einsum('...ad,...d->...a',X[...,3:,:],N,optimize=True)
    return (h[...,0]*h[...,2]-h[...,1]**2)/np.linalg.det(g)


def diagnostics(X,w,dw,dX):
    H,K,g,m,B=mixture(X,w)
    dB=columns(X.astype(complex)+1j*dX).imag
    dm=np.einsum('tprk,tpr->pk',dB,w,optimize=True)+np.einsum('tprk,tpr->pk',B,dw,optimize=True)
    dK=dot(g,dm)
    errors=[]
    for h in (.01,.003,.001,.0003):
        plus=mixture(X+h*dX,w+h*dw)[1];minus=mixture(X-h*dX,w-h*dw)[1]
        errors.append([h,float(abs((plus-minus)/(2*h)-dK).max())])
    own=np.stack([scalar(B[k,:,0])[1] for k in range(len(X))])
    return dict(single_against_world_normal=float(abs(own-direct_gauss(X)).max()),frechet_fd=errors,
                peak_gradient=float(abs(dK).max()),fit_shape=list(X.shape))
