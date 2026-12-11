"""Intrinsic and extrinsic derivatives for a trace-free post-affine Gram change on an actual registered torus."""
import numpy as np
from scipy.spatial import cKDTree
from complete_unmarked_flat_density_thresholds import Distribution
from material_and_physical_shear_jet_rows import E,normal_rule


def square(c):
    return np.eye(3)+np.einsum('k,kij->ij',c,E)


def coords(H):
    root=np.sqrt(np.linalg.det(H))
    return np.array([np.log(H[0,0]/root),H[0,1]/root])


def intrinsic(T,c,derivative=False):
    C=np.linalg.cholesky(square(c));U=T@C
    d=Distribution(U);p=d.p;H=p.H
    value=np.r_[coords(H),d.affinity]
    if not derivative:return value
    # At the base clock, the symmetric square-root direction and the Cholesky
    # direction differ only by one infinitesimal ambient rotation.
    V=np.linalg.inv(C);S=V@E@V.T
    dU=.5*np.einsum('nmij,kjl->knmil',U,S)
    dG=np.einsum('nmia,kab,nmjb->knmij',T,E,T,optimize=True)
    tr=np.einsum('nmij,knmij->knm',p.inverse,dG)
    dP=.5*tr[...,None,None]*p.C-p.density[...,None,None]*(p.inverse@dG@p.inverse)
    dh=np.mean(p.D.swapaxes(-1,-2)@dP@p.D,axis=(1,2))
    dl=.5*np.einsum('ij,kji->k',np.linalg.inv(H),dh)
    # The negative threshold -1 is active everywhere, and J(-1)=2+2B.
    grad=d.world_gradient([-1.],[.5])
    db=np.einsum('nmij,knmij->k',grad,dU)/(T.shape[0]*T.shape[1])
    J=np.vstack((dh[:,0,0]/H[0,0]-dl,dh[:,0,1]/np.sqrt(np.linalg.det(H))-value[1]*dl,db))
    return value,J


def area_scale(U,c):
    C=np.linalg.cholesky(square(c));n,w=normal_rule(U@C)
    V=np.linalg.inv(C);S=V@E@V.T
    a=.5*(np.trace(S,axis1=1,axis2=2)-np.einsum('i,ia,kab,ib->k',w,n,S,n,optimize=True))
    return a


def tensor(T,scale,c,da,top=16):
    G=scale*scale*(T@square(c)@T.swapaxes(1,2))
    ev,W=np.linalg.eigh(G);rows=[]
    for j,sign in ((0,-1),(1,1)):
        y=sign*(ev[:,j]-1);ix=np.argsort(y)[-top:]
        wv=scale*np.einsum('ij,ijd->id',W[ix,:,j],T[ix])
        jac=np.einsum('ia,kab,ib->ik',wv,E,wv)-ev[ix,j,None]*da
        rows.append((sign*jac,y[ix]))
    return rows,np.array([1-ev[:,0].min(),ev[:,1].max()-1])


def contacts(F,c,scale,da,r,count=10):
    C=np.linalg.cholesky(square(c));ic=np.linalg.inv(C);S=ic@E@ic.T
    g=scale*(F@C);x=g[:,0];t=g[:,1:3]
    n=np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=1,keepdims=True)
    w=np.linalg.inv(np.linalg.cholesky(t@t.swapaxes(1,2)))
    b=np.einsum('nkd,nd->nk',g[:,[3,4,4,5]],n).reshape(-1,2,2)
    curvature,U=np.linalg.eigh(w@b@w.swapaxes(1,2))
    direction=U.swapaxes(1,2)@(w@t);tree=cKDTree(x)
    rows=[];scores=[r*np.abs(curvature).max()]
    def cut(y,vec,normal):
        ix=np.argsort(y)[-count:]
        nd=np.einsum('ia,kab,ib->ik',normal[ix],S,normal[ix])
        vd=np.einsum('ia,kab,ib->ik',vec[ix],S,vec[ix])
        rows.append((y[ix,None]*(.5*(nd+da)-vd),y[ix]-1))
    for j in (0,1):
        for sign in (-1,1):cut(sign*r*curvature[:,j],direction[:,j],n)
    for sign in (-1,1):
        ix=tree.query(x+sign*r*n,k=2)[1];d=x[ix]-x[:,None];dd=(d*d).sum(-1);other=ix!=np.arange(len(x))[:,None]
        if np.any(other&(dd<=0)):raise ArithmeticError('coincident different material sites')
        hit=np.divide(2*sign*r*np.einsum('nsd,nd->ns',d,n),dd,out=np.full_like(dd,-np.inf),where=other)
        j=np.argmax(hit,axis=1);i=np.arange(len(x));y=hit[i,j]
        vec=d[i,j]/np.sqrt(dd[i,j])[:,None];scores.append(max(0.,float(y.max())))
        cut(y,vec,n)
    return rows,np.array(scores)
