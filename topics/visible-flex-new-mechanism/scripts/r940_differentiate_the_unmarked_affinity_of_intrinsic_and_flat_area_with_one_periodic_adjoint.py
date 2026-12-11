"""Unmarked Hellinger affinity between intrinsic area and canonical flat area on a closed torus."""
import numpy as np
from affine_conformal_rows import Periods
from exact_periods import gradient,minusdiv

R=np.array([[0.,-1.],[1.,0.]])


def values(T,p=None,classes=((1,0),(0,1),(1,1)),loads=False):
    """Use only tangent rows and true periodic closed representatives."""
    if p is None:p=Periods(T)
    L=[];W=None;A=float(p.density.mean())
    for j,c in enumerate(classes):
        w=p.D@np.asarray(c,float);q=w@R.T
        Y=np.einsum('...id,...i->...d',T,q)
        length=np.linalg.norm(Y,axis=-1);avg=float(length.mean())
        en=float(np.mean(np.einsum('...i,...ij,...j->...',w,p.C,w)))
        B=avg/np.sqrt(A*en)
        L.append(dict(affinity=B,length=avg,area=A,energy=en,min_length=float(length.min())))
        if j or not loads:continue
        if length.min()<=0:raise ArithmeticError('zero discrete harmonic representative at a physical sample')
        u=Y/length[...,None]
        # d log(int |T^T Rw|)/dw.  The right hand side is minus divergence
        # because the weak Laplacian here has positive sign.
        flux=(np.einsum('...id,...d->...i',T,u)@R)/avg
        adj=gradient(p.solve(minusdiv(flux,p.k,p.l)),p.k,p.l)
        S=-.5*(adj[...,None]*w[...,None,:]+w[...,None]*adj[...,None,:])-w[...,None]*w[...,None,:]/(2*en)
        scalar=np.einsum('...ij,...ij->...',S,p.C)-p.density/(2*A)
        stress=.5*scalar[...,None,None]*p.inverse-p.density[...,None,None]*(p.inverse@S@p.inverse)
        W=B*(q[...,None]*u[...,None,:]/avg+2*stress@T)
    return L,W


def differential(T,E,p=None):
    val,w=values(T,p,loads=True)
    return val,np.einsum('nmij,knmij->k',w,E)/np.prod(T.shape[:2])


def error_limit(eps):
    if not 0<=eps<1:raise ValueError('relative metric tolerance')
    return 2*np.sqrt(2.)*eps/np.sqrt(1+np.sqrt(1-eps*eps))+2*eps/np.sqrt(1+eps*eps)
