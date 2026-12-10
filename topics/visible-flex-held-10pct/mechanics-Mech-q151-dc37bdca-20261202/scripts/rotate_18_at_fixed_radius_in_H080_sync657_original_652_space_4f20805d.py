"""Preserve the 652-dimensional ball and rotate the ill-scaled last shell block.

The dense 18 by 18 congruence uses exact dyadic products of the actual
binary64 matrix and rotation entries; its output is rounded once to binary64.
No degree of freedom or contact term is removed.
"""
import numpy as np
from scipy.linalg import eigh
from equilibrate_coupled_ball_step_at_the_original_radius_4f20805d import try_step as solve


def dyadic(a):
    pairs=[float(v).as_integer_ratio() for v in a.ravel()]
    base=max(d for n,d in pairs)
    return np.asarray([n*(base//d) for n,d in pairs],dtype=object).reshape(a.shape),base


def congruence(M,Q):
    h,u=dyadic(M)
    q,v=dyadic(Q)
    p=q.T@(h@q)
    return np.asarray(p/(u*v*v),dtype=np.float64)


def rotate(H,g):
    if H.shape!=(652,652) or g.shape!=(652,):
        raise ValueError('Different 657 shell/finger model')
    B=.5*(H+H.T)
    I=slice(632,650)
    L=B[I,I]
    _,Q=eigh(L,driver='evd')
    R=congruence(L,Q)
    # A second diagonalization of the small trailing spectrum must not
    # rediscover the roundoff of the largest eigenpair.
    high=np.flatnonzero(abs(np.diag(R))>1.e10)
    low=np.flatnonzero(abs(np.diag(R))<=1.e10)
    if len(low)>1 and len(high)>0:
        _,A=eigh(R[np.ix_(low,low)],driver='evd')
        Q[:,low]=Q[:,low]@A
        R=congruence(L,Q)
    gap=float(np.linalg.norm(Q.T@Q-np.eye(18),ord=np.inf))
    if gap>=1.e-11:raise ValueError('Rotation lost orthogonality')
    C=B.copy()
    C[:,I]=np.asarray(B[:,I],np.longdouble)@np.asarray(Q,np.longdouble)
    C[I,:]=C[:,I].T.copy()
    C[I,I]=R
    a=g.copy()
    a[I]=Q.T@g[I]
    return B,C,Q,a,gap


def try_step(H,g,rad):
    B,C,Q,a,gap=rotate(H,g)
    y,info=solve(C,a,rad*(1.-1.e-12))
    info['radius']=rad
    info['orthogonality_inf']=gap
    info['rotated_diagonal']=np.diag(C)[632:650].tolist()
    if y is None:return None,info
    v=y.copy()
    v[632:650]=Q@y[632:650]
    n=float(np.linalg.norm(v))
    cv=float(v@(B@v))
    s=float(v@g)
    actual_drop=-s-.5*cv
    predicted=info['model_drop_Nmm']
    mismatch=abs(actual_drop-predicted)/predicted
    action=B@v+g
    info.update(original_norm=n,original_model_drop_Nmm=actual_drop,
         original_prediction_error=mismatch,predicted_original_inf=float(max(abs(action))),
         rounding_residual=float(max(abs(action+info['shift']*v))))
    if n>rad or not np.isfinite([cv,s,mismatch,n]).all() or s>=0 or mismatch>1.e-3:
        info['status']='reject after conversion to original displacement coordinates'
        return None,info
    return v,info
