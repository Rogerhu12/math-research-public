"""Recover saved physical section vectors by a complete column-scaled pivoted QR."""
import gc
from pathlib import Path
import numpy as np
from scipy.linalg import qr, solve_triangular, solve

import amplitude_radial_equilibrium_4f20805d as radial

_cache=None
_folder=None
_events=[]


def begin(folder):
    global _folder,_events
    _folder=Path(folder)
    _events=[]


def coefficients(model,D,R,v):
    global _cache
    if v.ndim not in (1,2) or v.shape[0]!=D.shape[0] or not np.isfinite(v).all():
        raise ValueError('Invalid saved physical vector or matrix')
    signature=radial.digest(D)
    reused=_cache is not None and _cache['signature']==signature
    if not reused:
        _cache=None
        gc.collect()
        scale=np.linalg.norm(D,axis=0)
        if not np.isfinite(scale).all() or np.any(scale<=0):
            raise ValueError('A complete section column has zero or nonfinite Euclidean length')
        Q,T,pivot=qr(np.asarray(D/scale[None,:],order='F'),mode='economic',pivoting=True,
                     overwrite_a=True,check_finite=True)
        diagonal=np.diag(T)
        if T.shape!=(D.shape[1],D.shape[1]) or not np.isfinite(diagonal).all() or np.any(diagonal==0):
            raise ValueError('The full untruncated section has a singular QR factor')
        _cache=dict(signature=signature,Q=Q,T=T,pivot=pivot,scale=scale)
    Q,T,pivot,scale=(_cache[k] for k in ('Q','T','pivot','scale'))
    def recover(rhs):
        y=solve_triangular(T,Q.T@rhs,lower=False,check_finite=True)
        c=np.empty_like(y)
        c[pivot]=y/(scale[pivot] if y.ndim==1 else scale[pivot,None])
        return c
    coeff=recover(v)
    norm=float(np.linalg.norm(v))
    error=float(np.linalg.norm(D@coeff-v))
    improvements=[]
    for _ in range(3):
        delta=recover(v-D@coeff)
        trial=coeff+delta
        measured=float(np.linalg.norm(D@trial-v))
        if not np.isfinite(measured) or measured>=error:
            break
        improvements.append(dict(before=error,after=measured))
        coeff,error=trial,measured
    old_error=None
    old_exception=None
    try:
        old=solve(R,D.T@(model._reference@v),assume_a='pos',check_finite=True)
        old_error=float(np.linalg.norm(D@old-v))
    except Exception as exc:
        old_exception=type(exc).__name__+': '+str(exc)
    event=dict(method='Complete column-scaled pivoted QR with unscaled physical residual refinement',
        D_sha256=signature,physical_sha256=radial.digest(v),shape=list(v.shape),columns=D.shape[1],
        physical_norm=norm,original_absolute_gate=1.e-9*max(1.,norm),
        recovered_absolute_error=error,recovered_coefficients_sha256=radial.digest(coeff),
        source_metric_dual_map_absolute_error=old_error,source_metric_dual_map_exception=old_exception,
        pivot_sha256=radial.digest(pivot),column_scale_sha256=radial.digest(scale),
        minimum_scaled_QR_diagonal_abs=float(np.min(abs(np.diag(T)))),
        maximum_scaled_QR_diagonal_abs=float(np.max(abs(np.diag(T)))),
        retained_columns=D.shape[1],columns_truncated=0,reused_QR=reused,refinement=improvements)
    _events.append(event)
    if _folder is not None:
        radial.save(_folder/'physical_coordinate_recovery.json',dict(events=_events,
            no_new_shell_integrals=True,no_new_complete_diagonalization=True,
            original_unscaled_physical_reconstruction_gate_unchanged=True))
    if not np.isfinite(error) or error>1.e-9*max(1.,norm):
        raise ValueError('Saved physical vector left this section after complete direct QR recovery')
    return coeff,error


def current_events():
    return list(_events)
