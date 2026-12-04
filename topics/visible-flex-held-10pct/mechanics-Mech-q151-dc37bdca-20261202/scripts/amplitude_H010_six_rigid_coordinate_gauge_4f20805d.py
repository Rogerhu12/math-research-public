"""Whiten all 4233 directions of the signed source metric in the original six-row physical gauge."""
import numpy as np
from scipy.linalg import cholesky, solve_triangular
from amplitude_H010_W2_complete_whitening_4f20805d import metric_gram
from amplitude_radial_equilibrium_4f20805d import digest


def require(condition, message):
    if not condition:
        raise ValueError(message)


def gram_residual(gram):
    total = np.abs(gram).sum(axis=1)-np.abs(gram.diagonal())+np.abs(gram.diagonal()-1.)
    return float(np.max(total))


def whiten(shell, gauge, destination, store_audit):
    H=shell._reference
    n=shell.size
    require(n==4239 and H.shape==(n,n) and gauge.shape==(6,n) and
            shell.parent.size==3975 and shell.basis.shape==(11,128,3) and
            shell.enrichment[:3]==[f'rigid_rotation_{i}' for i in range(3)],
            'Different signed natural source, rigid fields or meridian space')
    rigid=np.r_[0:3,shell.basis.size:shell.basis.size+3]
    kept=shell.parent_indices
    free=np.r_[np.setdiff1d(kept,rigid),np.setdiff1d(np.arange(n),kept)]
    require(len(free)==n-6 and np.array_equal(np.sort(np.r_[rigid,free]),np.arange(n)),
            'Invalid full-coordinate partition')
    # y_free gives all independent coefficients. y_rigid is determined by the six actual pose rows.
    t=np.linalg.solve(gauge[:,rigid],-gauge[:,free])
    require(np.max(abs(gauge[:,rigid]@t+gauge[:,free]))<1e-8,'Rank-six pose elimination failed')
    coupling=H[np.ix_(rigid,free)]+.5*(H[np.ix_(rigid,rigid)]@t)
    reduced=np.empty((n-6,n-6),order='F')
    for j in range(0,n-6,64):
        ids=np.arange(j,min(j+64,n-6))
        reduced[:,ids]=H[np.ix_(free,free[ids])]+coupling.T@t[:,ids]+t.T@coupling[:,ids]
    scales=np.sqrt(reduced.diagonal().copy())
    require(np.isfinite(scales).all() and min(scales)>0,'Unresolved actual natural energy direction')
    reduced/=scales[:,None]
    reduced/=scales[None,:]
    L=cholesky(reduced,lower=True,overwrite_a=True,check_finite=False)
    del reduced
    minimum_pivot=float(min(L.diagonal()))
    W=np.zeros((n,n-6),order='F')
    for j in range(0,n-6,64):
        ids=np.arange(j,min(j+64,n-6))
        e=np.zeros((len(ids),n-6))
        e[np.arange(len(ids)),ids]=1./scales[ids]
        W[free[ids]]=solve_triangular(L,e.T,lower=True,check_finite=False).T
    del L
    for j in range(0,n-6,64):
        W[rigid]+=t[:,j:j+64]@W[free[j:j+64]]
    checks=[]
    for step in range(4):
        # Verify the original physical matrix itself, including its six rigid rows.
        gram=np.empty((n-6,n-6),order='F')
        for j in range(0,n-6,64):
            sl=slice(j,j+64)
            gram[:,sl]=W.T@(H@W[:,sl])
        observed=gram_residual(gram)
        gauge_error=float(np.max(abs(gauge@W)))
        check=dict(double_gram_inf=observed,physical_gauge_max=gauge_error)
        if step>=2 and observed>=1.e-5:
            gram=metric_gram(H,W,extended=True)
            observed=gram_residual(gram)
            check['extended_gram_inf']=observed
        checks.append(check)
        audit=dict(physical_reference_sha256=digest(H),gauge_sha256=digest(gauge),coordinates=n-6,
                   new_physical_coordinates=n-shell.parent.size,rigid_coordinates=rigid.tolist(),
                   minimum_scaled_cholesky_diagonal=minimum_pivot,iterations=checks,
                   measured_whitening_identity_infinity_norm=observed,whitened_gauge_maximum=gauge_error,
                   discarded_displacement_directions=0,eigenvalue_floor_used=False)
        store_audit(destination,audit)
        if observed<1.e-5 and gauge_error<1.e-8:
            shell.last_whitened_min=float(1.-observed)
            shell.local_reference_audit=audit
            return W
        if step<3:
            L=cholesky(.5*(gram+gram.T),lower=True,check_finite=False)
            del gram
            for j in range(0,n,64):
                sl=slice(j,j+64)
                W[sl]=solve_triangular(L,W[sl].T,lower=True,check_finite=False).T
            del L
            # Represent every corrected column in the same original affine gauge.
            W[rigid]=0.
            for j in range(0,n-6,64):
                W[rigid]+=t[:,j:j+64]@W[free[j:j+64]]
    raise ValueError('All retained dimensions were tested; full natural metric/gauge remains unresolved')
