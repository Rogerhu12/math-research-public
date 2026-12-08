"""Coordinate-invariant connection mismatch and its full physical directional derivative."""
import numpy as np


def dot(a,b):
    return np.einsum('...i,...i->...',a,b,optimize=True)


def target_cache(m):
    """The ten-entry first/second metric coefficient representation of the chosen H."""
    H=m[:,:3][:,[0,1,1,2]].reshape(-1,2,2)
    Hinv=np.linalg.inv(H)
    lower=m[:,3:9].reshape(-1,3,2)
    gamma=(lower@Hinv)[:,[0,1,1,2]].reshape(-1,2,2,2)
    B=np.linalg.inv(np.linalg.cholesky(H))
    return H,B,gamma


def normalized_jet(X,B,gamma):
    """World differential and H-covariant world Hessian in one H-orthonormal frame."""
    tang=X[...,1:3,:]
    hess=X[...,[3,4,4,5],:].reshape(*X.shape[:-2],2,2,3)
    cov=hess-np.einsum('pijk,...pkd->...pijd',gamma,tang,optimize=True)
    return (np.einsum('pij,...pjd->...pid',B,tang,optimize=True),
            np.einsum('pij,pkl,...pjld->...pikd',B,B,cov,optimize=True))


def connection_tensor(tang,hess):
    raw=np.einsum('...pijd,...pkd->...pijk',hess,tang,optimize=True)
    return .5*(raw+np.swapaxes(raw,-1,-2))


def residual(X,B,gamma):
    T,D=normalized_jet(X,B,gamma)
    G=T@T.swapaxes(-1,-2)
    E=connection_tensor(T,D)
    return G,E


def physical_linearization(X,dX,B,gamma):
    T,D=normalized_jet(X,B,gamma)
    v,d=normalized_jet(dX,B,gamma)
    dG=v@T.swapaxes(-1,-2)+T@v.swapaxes(-1,-2)
    dE=connection_tensor(v,D)+connection_tensor(T,d)
    return dG,dE


def invariant_speed(G,E):
    """Upper bound for the symmetric connection cost per unit H arclength at each sampled site."""
    k=np.linalg.inv(np.linalg.cholesky(G))
    z=k[...,None,:,:]@E@k.swapaxes(-1,-2)[...,None,:,:]
    # Frobenius norm is a simultaneous upper bound on all unit H directions.
    return np.sqrt(np.sum(z*z,axis=(-3,-2,-1)))


def connection_audit(X,V,B,gamma):
    dG,dE=physical_linearization(X,V,B,gamma);ret=[]
    for h in (.01,.002,.0004):
        gp,ep=residual(X+h*V,B,gamma);gm,em=residual(X-h*V,B,gamma)
        ret.append([h,float(abs((gp-gm)/(2*h)-dG).max()),float(abs((ep-em)/(2*h)-dE).max())])
    return ret
