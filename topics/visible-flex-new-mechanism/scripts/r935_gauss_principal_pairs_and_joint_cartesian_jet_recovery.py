"""Local metric frames and bounded Gauss second forms, followed by a joint periodic Cartesian spline fit."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr

from r935_whole_core_sparse_cartesian_spline_differential import Basis as FullBasis,scaled


ROOT_EPS=2.e-8


def curvature_pair(values,K,cap):
    """Compare all stationary and endpoint pairs in both eigenvalue assignments and both signs."""
    lam=np.asarray(values,float)
    if not np.isfinite(cap) or cap<=0:
        raise ValueError('nonpositive principal curvature bound')
    k=np.asarray(K,float)/cap**2
    if not np.isfinite(lam).all() or not np.isfinite(k).all():
        raise ValueError('invalid local Gauss spectrum')
    if np.any(abs(k)>1):
        raise ValueError('sampled target curvature exceeds this proposed principal bound')
    base=lam/cap
    best=np.full(len(k),np.inf)
    pair=np.empty_like(base)
    nz=k!=0
    root=np.sqrt(abs(k))
    for a,b in ((0,1),(1,0)):
        def candidate(x,usable):
            ok=usable & np.isfinite(x)
            if not np.any(ok):
                return
            v=np.zeros_like(x)
            np.divide(k,x,out=v,where=ok & nz & (x!=0))
            e=(x-base[:,a])**2+(v-base[:,b])**2
            use=ok & (e<best)
            best[use]=e[use];pair[use,a]=x[use];pair[use,b]=v[use]
        candidate(np.clip(base[:,a],-1,1),~nz)
        for sign in (1.,-1.):
            candidate(sign*root,nz)
            candidate(np.full_like(k,sign),nz)
        if np.any(nz):
            kk=k[nz];C=np.zeros((len(kk),4,4))
            C[:,1,0]=1;C[:,2,1]=1;C[:,3,2]=1
            C[:,0,3]=kk**2;C[:,1,3]=-kk*base[nz,b];C[:,3,3]=base[nz,a]
            z=np.linalg.eigvals(C)
            for j in range(4):
                x=np.zeros_like(k);x[nz]=z[:,j].real
                ok=nz.copy();ok[nz]=(abs(z[:,j].imag)<=ROOT_EPS*(1+abs(z[:,j].real)))
                ok &= (abs(x)>=root-ROOT_EPS) & (abs(x)<=1+ROOT_EPS) & (x!=0)
                x=np.sign(x)*np.maximum(root,np.minimum(1.,abs(x)))
                candidate(x,ok)
    if not np.isfinite(best).all():
        raise ArithmeticError('a principal curvature sheet was unresolved')
    return cap*pair


def frame_target(T,H,K,cap,rho,rounds):
    if not np.isfinite(T).all() or not np.isfinite(H).all() or rho<=0:
        raise ValueError('nonfinite input jets or nonpositive Hessian scale')
    left,_,right=np.linalg.svd(T,full_matrices=False)
    B=left@right
    signs=[];energies=[]
    for it in range(rounds+1):
        N=np.cross(B[:,0],B[:,1])
        q=np.einsum('nki,ni->nk',H,N)
        q=q[:,[0,1,1,2]].reshape(-1,2,2)
        vals,V=np.linalg.eigh(q)
        d=curvature_pair(vals,K,cap)
        S=(V*d[:,None,:])@V.transpose(0,2,1)
        coeff=S.reshape(-1,4)[:,[0,1,3]]
        Hstar=coeff[...,None]*N[:,None,:]
        error=np.sum((T-B)**2,axis=(1,2))+rho**2*np.einsum('nki,k,nki->n',H-Hstar,[1.,2.,1.],H-Hstar)
        energies.append(float(np.mean(error)))
        signs.append([int(np.sum(d[:,0]<0)),int(np.sum(d[:,1]<0))])
        if it<rounds:
            # Rows of R are the two tangent vectors and the oriented normal. Maximize the weighted trace in SO(3).
            force=rho**2*np.einsum('nk,k,nki->ni',coeff,[1.,2.,1.],H)
            C=np.concatenate([T,force[:,None]],axis=1)
            u,_,vh=np.linalg.svd(C)
            u[:,:,2]*=np.where(np.linalg.det(u@vh)>0,1.,-1.)[:,None]
            B=(u@vh)[:,:2]
    debt=np.max(abs(np.linalg.det(S)-K))
    meta=dict(fixed_positions_energy_sequence=energies,negative_eigenvalue_counts=signs,
              sampled_gauss_determinant_error=float(debt),sampled_max_abs_principal=float(np.max(abs(d))),
              orthonormal_frame_error=float(np.max(abs(B@B.transpose(0,2,1)-np.eye(2)))))
    return B,Hstar,error,meta


class Basis:
    def __init__(self,breaks,count):
        self.end=float(breaks[-1]);self.raw=FullBasis(np.asarray(breaks,float)/self.end,count)
        self.name=[list(breaks),count];self.count=3*self.raw.size
    def matrices(self,y,p):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        t=y.ravel()/self.end
        h=self.raw.matrices(np.clip(t,0,1),p.ravel())
        on=(t>=0)&(t<=1)
        return [scaled(M,on/self.end**k) for M,k in zip(h,(0,1,0,2,1,0),strict=True)]
    def jet(self,y,p,q):
        y,p=np.broadcast_arrays(y,p)
        return np.stack([m@q for m in self.matrices(y,p)],axis=1).reshape(*y.shape,6,3)


def operator(W,y,p,basis):
    r,ry,ryy,m,my=W.base.radial_data(y)
    K=-(ryy*m-ry*my)/(r*m**3)
    z=W.orbit(y,p,0.)['six'].reshape(-1,6,3)
    def vector(x):return x[:,None]
    T=np.stack((z[:,1]/vector(m),z[:,2]/vector(r)),axis=1)
    H=np.stack(((z[:,3]-vector(my/m)*z[:,1])/vector(m*m),
                (z[:,4]-vector(ry/r)*z[:,2])/vector(m*r),
                (z[:,5]+vector(r*ry/m**2)*z[:,1])/vector(r*r)),axis=1)
    _,ay,ap,ayy,ayp,app=basis.matrices(y,p)
    mats=[scaled(ay,1/m),scaled(ap,1/r),scaled(ayy-scaled(ay,my/m),1/m**2),
          scaled(ayp-scaled(ap,ry/r),1/(m*r)),scaled(app+scaled(ay,r*ry/m**2),1/r**2)]
    return T,H,K,mats


def fit(W,grids,basis,cap,rho,rounds,strength,limit,iterations):
    ys=[];ps=[];w=[]
    for y,p in grids:
        yy,pp=np.meshgrid(y,p,indexing='ij')
        # Quadrature of frozen positive material area, giving both independently placed grids equal total weight.
        dy=np.gradient(y);D,_,_,m,_=W.base.radial_data(y)
        a=dy*m*D
        w.append(np.broadcast_to((a/(a.sum()*len(p)))[:,None],yy.shape).ravel())
        ys.append(yy.ravel());ps.append(pp.ravel())
    y=np.concatenate(ys);p=np.concatenate(ps);weights=np.concatenate(w)/len(w)
    T,H,K,mats=operator(W,y,p,basis)
    B,Hstar,point,details=frame_target(T,H,K,cap,rho,rounds)
    weights*=1+np.minimum(12.,point/max(1.e-10,float(np.average(point,weights=weights))))
    weights/=weights.sum();w=np.sqrt(weights)
    fac=(1.,1.,rho,np.sqrt(2)*rho,rho)
    A=sparse.vstack([scaled(M,w*f) for M,f in zip(mats,fac,strict=True)],format='csr')
    residual=np.concatenate([B-T,Hstar-H],axis=1)
    b=np.concatenate([w[:,None]*f*residual[:,j] for j,f in enumerate(fac)])
    x=[];st=[]
    for j in range(3):
        a=lsmr(A,b[:,j],damp=strength,atol=1.e-9,btol=1.e-9,maxiter=iterations)
        x.append(a[0]);st.append([int(a[1]),int(a[2]),float(a[3]),float(a[6])])
    x=np.column_stack(x)
    if not np.isfinite(x).all():raise ArithmeticError('nonfinite shared spline correction')
    clip=min(1.,limit/max(1.e-15,float(np.linalg.norm(x,axis=1).max())));x*=clip
    before=float(np.sum(b*b));after=float(np.sum((A@x-b)**2))
    details.update(cap=cap,length_weight=rho,spline_scalar_controls=basis.raw.size,spatial_controls=basis.count,
                   actual_curvature_range=[float(K.min()),float(K.max())],ridge=strength,trust_factor=clip,
                   fixed_frame_cost=[before,after],lsmr=st,spatial_samples=len(y),
                   postclip_regularized_cost=after+strength**2*float(np.sum(x*x)))
    return x,details
