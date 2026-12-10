"""Compute a candidate on the original Euclidean ball; no residual rescaling.

Use symmetric equilibration only for the linear solve. The shift remains in
the unscaled basis. No claim is made in the indefinite hard case: fail closed
and let the caller keep the historical ray if no reliable step is available.
"""
import math
import numpy as np
from scipy.linalg import cho_factor, cho_solve, LinAlgError


def try_step(H,g,rad):
    if H.shape!=(len(g),len(g)) or not math.isfinite(rad) or rad<=0 or not np.isfinite(g).all():
        raise ValueError('Different quadratic input')
    B=.5*(H+H.T)
    if not np.isfinite(B).all() or not np.any(g):
        return None,dict(reason='nonfinite matrix or zero gradient')
    d=np.diag(B)
    tally=[0,0]
    def solve(lam):
        if not np.all(d+lam>0):return None
        u=1./np.sqrt(d+lam)
        A=(u[:,None]*B)*u[None,:]
        np.fill_diagonal(A,1.)
        tally[0]+=1
        try:c=cho_factor(A,lower=True,check_finite=False)
        except LinAlgError:
            tally[1]+=1
            return None
        v=-u*cho_solve(c,u*g,check_finite=False)
        if not np.isfinite(v).all():return None
        return v
    v=solve(0.)
    lo=hi=0.
    if v is None or np.linalg.norm(v)>rad:
        hi=max(float(np.linalg.norm(g))/rad,1.e-16)
        for _ in range(96):
            v=solve(hi)
            if v is not None and np.linalg.norm(v)<=rad:break
            lo=hi
            hi*=4.
        else:return None,dict(reason='no upper shift')
        for _ in range(48):
            mid=(hi+lo)*.5
            w=solve(mid)
            if w is not None and np.linalg.norm(w)<=rad:
                hi,v=mid,w
            else:lo=mid
            if hi-lo<2.e-10*hi:break
    norm=float(np.linalg.norm(v))
    slope=float(v@g)
    Hv=B@v
    drop=-slope-.5*float(v@Hv)
    r=g+Hv+hi*v
    denom=np.maximum(abs(g)+abs(B)@abs(v)+hi*abs(v),np.finfo(float).tiny)
    error=float(np.max(abs(r)/denom))
    ok=(0<norm<=rad and slope<0 and drop>0 and error<1.e-7 and
        (hi==0 or norm>.9999*rad) and np.isfinite([slope,drop,error]).all())
    info=dict(status='candidate' if ok else 'reject unreliable solve',radius=rad,shift=hi,
        shift_lower=lo,step_norm=norm,slope_Nmm=slope,model_drop_Nmm=drop,
        scaled_backward_error=error,residual_inf=float(np.max(abs(r))),
        predicted_unshifted_inf=float(np.max(abs(g+Hv))),
        factorizations=tally[0],failed_cholesky=tally[1])
    return (v if ok else None),info
