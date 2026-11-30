"""The three-coordinate polarization of the fixed metric's Darboux equations and its real Cartesian differential."""
import numpy as np
from scipy import sparse
from r935_whole_core_sparse_cartesian_spline_differential import component_columns


def symmetric_vectors(C):
    return np.stack([C[:,0,0],C[:,1,1],C[:,2,2],np.sqrt(2)*C[:,0,1],
                     np.sqrt(2)*C[:,0,2],np.sqrt(2)*C[:,1,2]],axis=1)


def tensor(T,H,K):
    P=H[:,0,:,None]*H[:,2,None,:]
    return K[:,None,None]*(T.transpose(0,2,1)@T-np.eye(3))+.5*(P+P.transpose(0,2,1))-H[:,1,:,None]*H[:,1,None,:]


def plane_diagnostic(T,H,K,y,p,floor=.03):
    C=tensor(T,H,K);V=symmetric_vectors(C)
    spec=np.linalg.eigvalsh(T@T.transpose(0,2,1))
    cases=[]
    for name,ij in (('all measured labels',np.arange(len(C))),
                    ('strictly compressed sampled labels',np.flatnonzero(spec[:,1]<1-floor))):
        if not len(ij):
            cases.append(dict(group=name,samples=0));continue
        gram=V[ij].T@V[ij]/len(ij);lam,U=np.linalg.eigh((gram+gram.T)/2)
        d=U[:,0];v=V[ij]@d;i=int(ij[np.argmax(abs(v))])
        # Recover six independent sample matrices and a small certificate candidate that can be enclosed later.
        from scipy.linalg import qr
        _,_,ids=qr(V[ij].T,mode='economic',pivoting=True)
        ids=ij[ids[:min(6,len(ij))]]
        selected=V[ids];target=np.array([1.,1.,1.,0.,0.,0.])
        coeff,_,rank,_=np.linalg.lstsq(selected.T,target,rcond=1e-12)
        mixture=np.einsum('i,ijk->jk',coeff,C[ids])
        cases.append(dict(group=name,samples=len(ij),mean_square_eigenvalues=lam.tolist(),
             rank_one_sample_peak_lower=float(np.sqrt(max(0.,lam[0]))),rank=int(rank),
             exact_identity_linear_combination_attempt=dict(coefficients=coeff.tolist(),observed_spectrum=np.linalg.eigvalsh(mixture).tolist(),
                 selected=[dict(y=float(y[j]),p=float(p[j]),sigma_upper_squared=float(spec[j,1]),C=C[j].tolist()) for j in ids]),
             soft_smallest_direction_extremum=[float(y[i]),float(p[i]),float(abs(v).max())]))
    return dict(cases=cases,sample_tensor_peak=float(abs(C).max()),minimum_compression_margin=floor,
                directed_certificate=False,scope='necessary for a fixed two-dimensional Cartesian displacement space at this center')


def differential(T,H,K,ops):
    # Columns packed component-first, as in the periodic Cartesian core differential.
    E=np.eye(3);n=len(K);u,v=T[:,0],T[:,1];a,b,c=H[:,0],H[:,1],H[:,2]
    out=[]
    for i,j,weight in ((0,0,1.),(1,1,1.),(2,2,1.),(0,1,np.sqrt(2.)),(0,2,np.sqrt(2.)),(1,2,np.sqrt(2.))):
        def sym(z):return z[:,j,None]*E[i]+z[:,i,None]*E[j]
        vals=(K[:,None]*sym(u),K[:,None]*sym(v),.5*sym(c),-sym(b),.5*sym(a))
        out.append(component_columns(ops,tuple(weight*x for x in vals)))
    return sparse.vstack(out,format='csr')
