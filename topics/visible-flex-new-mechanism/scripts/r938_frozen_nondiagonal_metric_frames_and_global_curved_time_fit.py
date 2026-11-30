"""Simultaneously fit the two actual tangents and three covariant Hessians in the nonaxisymmetric frozen reference."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import frame_target
from r938_an_independent_upper_rigid_motion_inside_the_full_shoulder import time_basis

def fit(grids,q,times,tau,mode,trust):
    rho,cap_scale,boost,reg=mode
    mats=[];rhs=[];local=[]
    for mesh in grids:
        I=mesh.moving;C=mesh.cov[I]
        D=np.einsum('nhr,nrk->nhk',C,mesh.b[I])
        basis=[sparse.csr_matrix(D[:,i]) for i in range(5)]
        K=mesh.K[I];requested_cap=cap_scale/tau
        cap=max(requested_cap,float(np.sqrt(np.max(abs(K))))*(1+1.e-8))
        area=mesh.area_weights[I];mweight=area/np.sum(area)
        for t in times:
            report,values=mesh.sample(q,t,tau)
            jets=values[0][I]
            U=np.einsum('nhr,nrk->nhk',C,jets)
            B,H,energy,info=frame_target(U[:,:2],U[:,2:],K,cap,rho,1)
            defects=np.concatenate([B-U[:,:2],H-U[:,2:]],axis=1)
            wr=mweight*(1+boost*np.minimum(7.,energy/max(1.e-9,np.average(energy,weights=mweight))))
            # The old nearly collapsed part stays in the objective, weighted by actual relative stretch.
            lam=values[4][I,0];wr*=1+np.minimum(4.,.12/np.sqrt(np.maximum(lam,1.e-10)))
            wr=np.sqrt(wr/(sum(wr)*len(grids)*len(times)))
            weights=time_basis(t)
            for i,x in enumerate((1.,1.,rho,np.sqrt(2)*rho,rho)):
                W=x*wr
                part=basis[i].multiply(W[:,None]).tocsr()
                mats.append(sparse.hstack([v*part for v in weights],format='csr'))
                rhs.append(W[:,None]*defects[:,i])
            local.append(dict(t=t,labels=len(I),requested_cap=requested_cap,proposal_cap=cap,
                K=[float(np.min(K)),float(np.max(K))],local_projector=info))
    A=sparse.vstack(mats,format='csr');y=np.concatenate(rhs)
    diag=1/np.maximum(.04,np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()+reg**2))
    scaled=sparse.vstack([A.multiply(diag),sparse.diags(reg*diag)],format='csr')
    sol=[];runs=[]
    for j in range(3):
        ret=lsmr(scaled,np.r_[y[:,j],np.zeros(len(diag))],atol=2.e-7,btol=2.e-7,maxiter=320)
        sol.append(diag*ret[0]);runs.append([int(ret[1]),int(ret[2]),float(ret[3])])
    v=np.stack(sol,axis=1);dz=np.zeros_like(q);dz[:,:-2]=v.reshape(dz[:,:-2].shape)
    clip=min(1.,trust/max(1.e-14,np.max(np.linalg.norm(dz,axis=-1))));dz*=clip
    return dz,dict(kind='fixed-pose global Cartesian projection on all four time functions',
        scalar_fit_shape=list(A.shape),nonzeros=int(A.nnz),rho=rho,regularization=reg,
        clipping=float(clip),residual_before=float(np.sum(y*y)),residual_after=float(np.sum((A@(v*clip)-y)**2)),
        linear_solves=runs,local=local)
