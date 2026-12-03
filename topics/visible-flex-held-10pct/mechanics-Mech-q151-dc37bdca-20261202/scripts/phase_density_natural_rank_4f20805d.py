"""Check the actual natural stiffness on the entire retained space and the 48 proposed phase directions."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve,eigh,solve_triangular

import amplitude_radial_equilibrium_4f20805d as radial
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent
from single_F5_natural_rank_4f20805d import WeightedSubset


def check(model,oldsolver,rule,guard):
    old=model.parent
    no=old.size
    count=model.size-no
    zero=np.zeros(model.size)
    W=oldsolver.W
    if rule is None:
        guard()
        H=model.reference_stiffness()
        direct=model.hessian_action(zero)
        extra=dict(reference='native finite-dimensional natural Hessian')
    else:
        support=WeightedSubset(rule)
        sampler=radial.SplitQuadrature(model,support,False)
        H=np.zeros((model.size,model.size))
        blocks=0
        for block,_,_ in sampler.blocks():
            guard()
            H+=cartesian_tangent(block,zero)
            blocks+=1
        def direct(v):
            g=np.zeros(model.size)
            for block,_,_ in sampler.blocks():
                guard()
                g+=block.hessian_action(zero)(v)
            return g
        extra=dict(reference='Actual positive subset weights of the source natural Hessian',blocks=blocks,
            positive_physical_nodes=2*len(rule.u)*sum(map(len,support.indices.values())),theta_sha256=radial.digest(rule.u),
            radial_indices_sha256={k:radial.digest(v) for k,v in support.indices.items()})
    skew=float(np.linalg.norm(H-H.T)/max(np.linalg.norm(H),1e-30))
    H=.5*(H+H.T)
    A=W.T@H[:no,:no]@W
    A=.5*(A+A.T)
    lo=float(eigh(A,subset_by_index=[0,0],eigvals_only=True)[0])
    epsilon=np.finfo(float).eps
    allowance=128*epsilon*len(A)*max(1.,np.linalg.norm(A,ord=np.inf))
    record=dict(extra,old_dof=W.shape[1],new_directions=count,symmetry_defect=skew,old_min_eigen=lo,
        previous_reference_roundoff_estimate=float(allowance),identified=False)
    if not np.isfinite(lo) or lo<=allowance or skew>1e-8:
        return dict(record,reason='Retained natural subspace unresolved')
    E=np.vstack((-np.linalg.pinv(old.gauge)@model.gauge[:,no:],np.eye(count)))
    R=E.copy()
    R[:no]-=W@cho_solve(cho_factor(A,lower=True),W.T@(H@E)[:no])
    HF=H@R
    S=R.T@HF
    S=.5*(S+S.T)
    diag=np.diag(S)
    record['new_condensed_diagonal_range']=[float(np.min(diag)),float(np.max(diag))]
    if not np.all(np.isfinite(diag)) or np.min(diag)<=0:
        return dict(record,reason='Nonpositive added natural direction before any scaling')
    scales=np.sqrt(diag)
    Z=R/scales
    S=S/scales[:,None]/scales[None,:]
    lam,V=eigh(S)
    # An approximate minimized border leaves an old-component residual.
    # Its full-matrix correction to the standardized Schur complement is
    # bounded in the assembled natural metric by ||P||2^2/lambda_min(A).
    P=W.T@(HF[:no]/scales)
    p=float(np.linalg.norm(P,ord=2))
    correction=p*p/(lo-allowance)
    weakest=Z@V[:,0]
    gv=direct(weakest)
    work=float(weakest@gv)
    gap=abs(float(lam[0])-work)
    gauge=float(np.max(abs(model.gauge@Z)))
    sr=float(128*epsilon*count*max(1.,np.linalg.norm(S,ord=np.inf)))
    lower=float(lam[0]-correction-gap-sr)
    record.update(scaled_condensed_eigen_range=[float(lam[0]),float(lam[-1])],
        direct_weak_vector_energy=work,direct_assembly_difference=gap,
        full_border_old_residual_2norm=p,residual_stiffness_correction_bound=correction,
        scaled_matrix_roundoff_estimate=sr,estimated_lower_scaled_stiffness=lower,
        independent_old_weak_vector_residual_l2=float(np.linalg.norm(W.T@gv[:no])),
        new_gauge_infinity=gauge,weakest_vector_sha256=radial.digest(weakest),
        identifiable_count=int(np.sum(lam>correction+gap+sr)),
        identified=bool(np.isfinite(lower) and lower>8*max(gap+sr,1e-30) and gauge<1e-8))
    if rule is None and record['identified']:
        # This change of coordinates is nonsingular. No eigenvalues are clipped.
        L=np.linalg.cholesky(S)
        new=solve_triangular(L,Z.T,lower=True).T
        lift=np.zeros((model.size,W.shape[1]+count))
        lift[:no,:W.shape[1]]=W
        lift[:,W.shape[1]:]=new
        B=W.T@(H@new)[:no]
        U=new.T@(H@new)
        err=float(max(np.max(abs(B)),np.max(abs(U-np.eye(count)))))
        record.update(added_whitening_max_entry_error=err,identified=bool(err<=1e-5))
        if record['identified']:
            model.whitening=lift
            model.whitening_min=min(oldsolver.whitened_natural_min,float(eigh((U+U.T)*.5,subset_by_index=[0,0],eigvals_only=True)[0]))-float(np.linalg.norm(B,2))
    return record
