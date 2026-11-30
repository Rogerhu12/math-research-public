"""The two published local R935 frame/curvature functions, isolated here from its unrelated spline-world imports."""
import numpy as np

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

