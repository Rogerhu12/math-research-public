"""Exact two-Lorentz-cone epigraph of a finite affine symmetric 2x2 field.

The supplied field H is already whitened by ONE fixed reference metric.
This module does not create a surface, evaluate new geometry, or certify a
continuum. Raw conic residuals and dual loads must be retained by the caller.
"""
import numpy as np
from scipy import sparse

def assemble(H, derivatives, objective, lower, upper, peak_index,
             linear_matrix=None, linear_rhs=None):
    """Return A,b,metadata for Ax+s=b with one orthant and two SOCs/point.

    H has shape (n,2,2). derivatives=(E00,E01,E11), each (n,nvar).
    The off-diagonal entry E01 is an ENTRY, not twice that entry.
    The SOC order at each point is (t+trH/2,diffH/2,H01),
    followed by (t-trH/2,diffH/2,H01).
    """
    H=np.asarray(H,float);c=np.asarray(objective,float)
    lo=np.asarray(lower,float);hi=np.asarray(upper,float)
    n=len(H);nv=len(c);peak_index=int(peak_index)
    if H.shape!=(n,2,2) or not np.all(np.isfinite(H)):
        raise ValueError('Finite symmetric 2x2 base matrices required')
    if np.max(np.abs(H-H.transpose(0,2,1)))>1e-12:
        raise ValueError('Base matrices must be symmetric')
    E00,E01,E11=[sparse.csr_matrix(E,dtype=float) for E in derivatives]
    if any(E.shape!=(n,nv) for E in (E00,E01,E11)):
        raise ValueError('Every derivative must include every variable')
    if lo.shape!=(nv,) or hi.shape!=(nv,) or np.any(lo>hi):
        raise ValueError('Invalid variable bounds')
    if not 0<=peak_index<nv:
        raise ValueError('Invalid peak index')
    blocks=[];rhs=[]
    m0=0
    if linear_matrix is not None:
        L=sparse.csr_matrix(linear_matrix,dtype=float)
        lb=np.asarray(linear_rhs,float)
        if L.shape[1]!=nv or lb.shape!=(L.shape[0],):
            raise ValueError('Invalid additional linear rows')
        blocks.append(L);rhs.append(lb);m0=L.shape[0]
    upper_ids=np.flatnonzero(np.isfinite(hi))
    lower_ids=np.flatnonzero(np.isfinite(lo))
    for ids,sign,values in ((upper_ids,1.,hi[upper_ids]),
                            (lower_ids,-1.,-lo[lower_ids])):
        blocks.append(sparse.csr_matrix((np.full(len(ids),sign),
            (np.arange(len(ids)),ids)),shape=(len(ids),nv)))
        rhs.append(values)
    L=sparse.vstack(blocks,format='csr')
    lb=np.concatenate(rhs);ml=L.shape[0]
    trace=(H[:,0,0]+H[:,1,1])/2
    diff=(H[:,0,0]-H[:,1,1])/2
    Et=(E00+E11)*.5;Ed=(E00-E11)*.5
    ep=sparse.csr_matrix((np.ones(n),(np.arange(n),np.full(n,peak_index))),
                         shape=(n,nv))
    groups=sparse.vstack((-Et-ep,-Ed,-E01,Et-ep,-Ed,-E01),format='csr')
    group_rhs=np.concatenate((trace,diff,H[:,0,1],-trace,diff,H[:,0,1]))
    order=np.arange(6*n).reshape(6,n).T.ravel()
    A=sparse.vstack((L,groups[order]),format='csc')
    b=np.concatenate((lb,group_rhs[order]))
    meta=dict(points=n,variables=nv,linear_rows=ml,old_linear_rows=m0,
              finite_upper_indices=upper_ids,finite_lower_indices=lower_ids,
              soc_count=2*n,soc_size=3,peak_index=peak_index)
    return A,b,meta

def cone_margins(vector,linear_rows):
    y=np.asarray(vector,float);ml=int(linear_rows)
    q=y[ml:].reshape(-1,3)
    return y[:ml],q[:,0]-np.linalg.norm(q[:,1:],axis=1)

def audit(A,b,c,primal,dual,slack,meta):
    """Independent raw KKT and Lorentz-margin reads; no tolerance clipping."""
    x=np.asarray(primal,float);y=np.asarray(dual,float);s=np.asarray(slack,float)
    if len(x)!=A.shape[1] or len(y)!=A.shape[0] or len(s)!=A.shape[0]:
        return dict(available=False)
    if not all(np.all(np.isfinite(v)) for v in (x,y,s)):
        return dict(available=False,reason='nonfinite solver vector')
    actual=b-A@x
    prlin,prsoc=cone_margins(actual,meta['linear_rows'])
    slin,ssoc=cone_margins(s,meta['linear_rows'])
    dlin,dsoc=cone_margins(y,meta['linear_rows'])
    def minimum(v):return float(np.min(v)) if len(v) else 0.
    stationarity=c+A.T@y
    equation=A@x+s-b
    return dict(available=True,
        primal_objective=float(c@x),dual_objective=float(-b@y),
        signed_primal_dual_gap=float(c@x+b@y),
        maximum_stationarity=float(np.max(np.abs(stationarity))),
        maximum_primal_equation=float(np.max(np.abs(equation))),
        minimum_actual_linear_margin=minimum(prlin),
        minimum_actual_soc_margin=minimum(prsoc),
        minimum_solver_linear_margin=minimum(slin),
        minimum_solver_soc_margin=minimum(ssoc),
        minimum_dual_linear_margin=minimum(dlin),
        minimum_dual_soc_margin=minimum(dsoc),
        complementarity=float(s@y),actual_complementarity=float(actual@y))

def dual_covectors(dual,meta,whitener,current_gram):
    """Finite dual Q plus the OLD frozen-Rayleigh reference convention.

    The reference load freezes each dual-eigenvector direction at the base
    tensor and differentiates only its normalized Rayleigh denominator.
    It is NOT the derivative of re-optimizing all model coefficients.
    No negative floating dual eigenvalue is clipped.
    """
    y=np.asarray(dual,float)[int(meta['linear_rows']):].reshape(-1,2,3)
    p=y[:,0];m=y[:,1];n=len(y)
    Rp=np.empty((n,2,2));Rm=np.empty((n,2,2))
    Rp[:,0,0]=(p[:,0]+p[:,1])/2;Rp[:,1,1]=(p[:,0]-p[:,1])/2
    Rp[:,0,1]=Rp[:,1,0]=p[:,2]/2
    Rm[:,0,0]=(m[:,0]-m[:,1])/2;Rm[:,1,1]=(m[:,0]+m[:,1])/2
    Rm[:,0,1]=Rm[:,1,0]=-m[:,2]/2
    S=Rm-Rp;Li=np.asarray(whitener,float)
    Q=Li.transpose(0,2,1)@S@Li
    Q0=np.zeros_like(Q);eigenvalues=[];rayleigh=[]
    for sign,R in ((1.,Rm),(-1.,Rp)):
        lam,U=np.linalg.eigh(R)
        V=Li.transpose(0,2,1)@U
        rho=np.einsum('naj,nab,nbj->nj',V,current_gram,V)
        Q0-=sign*np.einsum('nj,nj,naj,nbj->nab',lam,rho,V,V)
        eigenvalues.append(lam);rayleigh.append(rho)
    return dict(metric_covector=Q,reference_metric_covector=Q0,
        whitened_metric_covector=S,lower_psd_covector=Rp,upper_psd_covector=Rm,
        signed_rayleigh_eigenvalues=np.stack(eigenvalues),
        frozen_rayleigh_values=np.stack(rayleigh))
