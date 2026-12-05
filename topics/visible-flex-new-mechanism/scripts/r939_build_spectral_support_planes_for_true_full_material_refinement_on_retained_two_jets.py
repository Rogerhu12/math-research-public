"""Sparse Chebyshev material directions from an actual already composed two-jet.

This is a local model only. The caller must evaluate complete nonlinear Gram
matrices on both working grids, keep only actual improvement, and apply the
Layer's exact global coefficient certificate. No physical image is changed.
"""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog

PER=2*np.pi

def model(F,G,layer,x,u,trust=1.,stabilization=0.,capture=None,solve_options=None):
    """Return a new innermost layer in an existing actual material composition.

    F['T'][n,i,k] and F['acc'][n,i,j,k] are the derivatives in the
    current material variables. G is one fixed reference tensor at the same
    labels. layer.c is zero; the variables are its normalized coefficients,
    with first all x coefficients and then all u/(2*pi) coefficients.
    """
    if not 0<trust<=1:raise ValueError('Trust must lie in the certified unit coefficient box')
    if np.max(abs(layer.c))!=0:raise ValueError('Support model requires a fresh zero layer')
    B,Bx,Bu,*_=layer.tensor_basis(x,u)
    T=F['T'];A=F['acc'];I=T@T.transpose(0,2,1)
    Li=np.linalg.inv(np.linalg.cholesky(G));C=Li@I@Li.transpose(0,2,1)
    eigenvalues,V=np.linalg.eigh(C)
    # Both moving eigendirections and four fixed cross directions are used.
    # The latter do not turn this finite model into a semidefinite certificate.
    angles=np.arange(4)*np.pi/4
    fixed=np.broadcast_to(np.stack((np.cos(angles),np.sin(angles))),(len(x),2,4))
    rays=np.concatenate((V,fixed),axis=2)
    U=Li.transpose(0,2,1)@rays
    constraints=[];rhs=[];records=[]
    box=layer.box
    for j in range(U.shape[2]):
        v=U[:,:,j];tv=np.einsum('ni,nik->nk',v,T)
        values=np.einsum('ni,nij,nj->n',v,I,v)
        blocks=[]
        for a,scale in enumerate((1.,PER)):
            qa=2*scale*np.einsum('nk,ni,nik->n',tv,v,A[:,:,a,:])
            da=2*scale*np.einsum('nk,nk->n',tv,T[:,a,:])
            K=(sparse.diags(qa)@B+sparse.diags(da*v[:,0])@Bx+sparse.diags(da*v[:,1])@Bu)@sparse.diags(box[:,a])
            blocks.append(K.tocsr())
        D=sparse.hstack(blocks,format='csr')
        slack=sparse.csr_matrix(-np.ones((len(x),1)))
        constraints.extend((sparse.hstack((D,slack),format='csr'),sparse.hstack((-D,slack),format='csr')))
        rhs.extend((1.-values,values-1.))
        records.append(dict(minimum=float(values.min()),maximum=float(values.max())))
    # A homogeneous coefficient-box trust region is compatible with the global
    # derivative proof. Stabilization, when used, is an epigraph L-infinity
    # coefficient size, not a post-hoc clipping of an optimized map.
    A_ub=sparse.vstack(constraints,format='csr');b_ub=np.concatenate(rhs)
    m=layer.size
    objective=np.r_[np.zeros(2*m),1.]
    bounds=[(-float(trust),float(trust))]*(2*m)+[(0.,None)]
    if stabilization:
        A_ub=sparse.hstack((A_ub,sparse.csr_matrix((A_ub.shape[0],1))),format='csr')
        Uc=sparse.hstack((sparse.eye(2*m),sparse.csr_matrix((2*m,1)),-np.ones((2*m,1))),format='csr')
        Lc=sparse.hstack((-sparse.eye(2*m),sparse.csr_matrix((2*m,1)),-np.ones((2*m,1))),format='csr')
        A_ub=sparse.vstack((A_ub,Uc,Lc),format='csr');b_ub=np.r_[b_ub,np.zeros(4*m)]
        objective=np.r_[objective,float(stabilization)];bounds.append((0.,float(trust)))
    if capture is not None:capture(A_ub,b_ub,objective,bounds)
    result=linprog(objective,A_ub=A_ub,b_ub=b_ub,bounds=bounds,method='highs-ipm',options=solve_options)
    report=dict(success=bool(result.success),status=int(result.status),message=str(result.message),
        variables=len(bounds),rows=A_ub.shape[0],nonzeros=A_ub.nnz,trust=float(trust),
        current_true_peak=float(np.max(abs(eigenvalues-1))),support_ranges=records)
    if not result.success:return None,report
    z=np.stack((result.x[:m],result.x[m:2*m]),axis=1)
    report.update(predicted_peak=float(result.x[2*m]),maximum_normalized_control=float(np.max(abs(z))),
        maximum_linear_constraint_violation=float(np.max(A_ub@result.x-b_ub)))
    return z,report

def evaluate_direction(F,layer,x,u,z):
    """Analytic derivative, for comparison to genuinely perturbed surfaces."""
    B,Bx,Bu,*_=layer.tensor_basis(x,u)
    c=z*layer.box*np.array([1.,PER]);v=B@c
    D=np.stack((Bx@c,Bu@c),axis=1)
    dT=np.einsum('ni,nrik->nrk',v,F['acc'])+D@F['T']
    return dT@F['T'].transpose(0,2,1)+F['T']@dT.transpose(0,2,1)
