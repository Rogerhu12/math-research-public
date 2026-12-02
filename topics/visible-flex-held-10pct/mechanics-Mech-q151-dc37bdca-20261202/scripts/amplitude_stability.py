"""Projected finite-dimensional shell tangents and local amplitude curvatures.

A physical-coordinate bordered Hessian has the inertia of its tangent block
plus (m,m,0) for m independent constraints. Dense work is capped. A projected
iterative eigenprobe is available where certified-sign sparse pivots fail.
"""
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, lobpcg, splu


def _symmetric(H):
    H = sp.csc_matrix(H, dtype=float)
    skew = H-H.T
    scale = np.max(abs(H.data), initial=0.)
    if np.max(abs(skew.data), initial=0.) > 1e-9*max(scale, 1e-30):
        raise ValueError("non-symmetric tangent")
    return ((H+H.T)*.5).tocsc()


def _rows(B,n):
    B = B.toarray() if sp.issparse(B) else np.asarray(B, dtype=float)
    if B.ndim != 2 or B.shape[1] != n:
        raise ValueError("constraint dimensions")
    norms = la.norm(B,axis=1)
    if np.any(norms==0):
        raise ValueError("zero constraint row")
    B = B/norms[:,None]
    if len(B) and la.svdvals(B)[-1] < 1e-11:
        raise ValueError("dependent constraint rows")
    return B,norms


def _border(H,B):
    B = sp.csc_matrix(B)
    return sp.bmat([[H,B.T],[B,None]],format="csc")


def _equilibrate(K):
    d = np.ones(K.shape[0])
    for _ in range(4):
        r = np.asarray(abs(K).max(axis=1).toarray()).ravel()
        if np.any(r==0):
            raise ValueError("zero bordered tangent row")
        s = 1./np.sqrt(r)
        d *= s
        K = (sp.diags(s)@K@sp.diags(s)).tocsc()
    return K,d


def _dense_signs(K):
    _,D,_ = la.ldl(K.toarray(),check_finite=False)
    v = np.diag(D).copy()
    for i in np.flatnonzero(np.diag(D,1)):
        v[i:i+2] = la.eigvalsh(D[i:i+2,i:i+2])
    tol = 32*np.finfo(float).eps*max(1., np.max(abs(v)))
    return int(sum(v < -tol)), int(sum(abs(v) <= tol))



def _sparse_ldl(K):
    """Use sparse LU only after verifying the equal-permutation LDL relation."""
    f = splu(K,permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.,
             options={"SymmetricMode":True,"Equil":False})
    d = f.U.diagonal()
    if not np.array_equal(f.perm_r,f.perm_c) or np.min(abs(d))<=1e-12:
        return None
    error = f.U-sp.diags(d)@f.L.T
    growth = max(np.max(abs(f.L.data)),np.max(abs(f.U.data)))
    if growth>=1e4 or np.max(abs(error.data),initial=0.)>=1e-9*max(1.,np.max(abs(f.U.data))):
        return None
    return f,int(np.sum(d<0))


def _border_schur_signs(K,B):
    # Delay dense enrichments, constraint columns and independent gauge
    # coordinates to a small pivoted block. The original constraints remain
    # intact; the interior and Schur complement are an exact congruence.
    n=B.shape[1]
    widths=np.diff(K.indptr)[:n]
    border=np.flatnonzero(widths>max(96,.35*n))
    local=np.setdiff1d(np.arange(n),border)
    if not len(local):
        return None
    piv=la.qr(B[:,local],pivoting=True,mode="economic")[2][:len(B)]
    border=np.unique(np.r_[border,local[piv],np.arange(n,K.shape[0])])
    if len(border)>160:
        return None
    interior=np.setdiff1d(np.arange(n),border)
    H=K[interior][:,interior].tocsc()
    fact=_sparse_ldl(H)
    if fact is None:
        return None
    f,neg=fact
    J=K[interior][:,border].toarray()
    Y=f.solve(J)
    if la.norm(H@Y-J)>1e-8*max(1.,la.norm(J)):
        return None
    S=K[border][:,border].toarray()-J.T@Y
    if la.norm(S-S.T)>1e-8*max(1.,la.norm(S)):
        return None
    sn,sz=_dense_signs(sp.csc_matrix(.5*(S+S.T)))
    return neg+sn,sz


def projected_inertia(H,B):
    H = _symmetric(H)
    B,_ = _rows(B,H.shape[0])
    K,_ = _equilibrate(_border(H,B))
    signs = None
    method = "symmetric_pivoted_ldl"
    if K.shape[0] > 280:
        try:
            simple = _sparse_ldl(K)
            if simple is not None:
                signs,method = (simple[1],0),"symmetric_sparse_ldl"
            else:
                signs = _border_schur_signs(K,B)
                if signs is not None:
                    method = "sparse_core_and_pivoted_border"
        except (RuntimeError,ValueError):
            pass
    if signs is None:
        # The 2237-unknown production mesh fits a 41 MB dense matrix. Use
        # pivoted LDL here before an iterative estimate; upper levels stay sparse.
        if K.shape[0]>3000:
            raise ArithmeticError("sparse inertia unresolved; use constrained_spectrum")
        signs = _dense_signs(K)
    neg,zero = signs
    return dict(negative=neg-len(B),near_zero=zero,positive=H.shape[0]-neg-zero,
                method=method,full_inertia_checked=True)


def _projected_modes(H,B,W,k):
    n = H.shape[0]
    Q = la.orth(B.T)
    def proj(x):
        return x-Q@(Q.T@x)
    if n <= 2300:
        Z = la.null_space(B)
        v,X = la.eigh(Z.T@(H@Z),Z.T@(W@Z),subset_by_index=(0,k-1),check_finite=False)
        return v,Z@X,"dense_nullspace_generalized"
    K,d = _equilibrate(_border(W,B))
    f = splu(K)
    def ri(x):
        x = np.asarray(x).reshape(n,-1)
        rhs = np.vstack((proj(x),np.zeros((len(B),x.shape[1]))))
        return proj((d[:,None]*f.solve(d[:,None]*rhs))[:n])
    def op(fn):
        return LinearOperator((n,n),dtype=float,matvec=lambda x:fn(x.reshape(n,1)).ravel(),matmat=fn)
    # Complete the metric on the excluded normal space by identity; Q remains
    # constrained in LOBPCG. No regularization enters the physical spectrum.
    Hlin = op(lambda x:proj(H@proj(x)) + Q@(Q.T@x))
    Wlin = op(lambda x:proj(W@proj(x)) + Q@(Q.T@x))
    Mlin = op(lambda x:ri(x)+Q@(Q.T@x))
    block = min(max(k+2,4), n-len(B))
    X0 = proj(np.random.default_rng(819).normal(size=(n,block)))
    vals,X = lobpcg(Hlin, X0, B=Wlin, M=Mlin, Y=Q, largest=False,
                    tol=1e-11, maxiter=140)
    vals,X = np.asarray(vals[:k]),np.asarray(X[:,:k])
    # Residual in the inverse reference metric is independent of coordinate units.
    r = proj(H@X-(W@X)*vals)
    residual = np.sqrt(np.maximum(0.,np.sum(r*ri(r),axis=0)))
    if np.any(residual > 2e-4*np.maximum(1.,abs(vals))):
        raise ArithmeticError("projected eigenprobe residual exceeds tolerance")
    return vals,X,"projected_reference_preconditioned_lobpcg"


def constrained_spectrum(hessian,constraints,metric=None,n_modes=1,**_):
    H = _symmetric(hessian)
    B,_ = _rows(constraints,H.shape[0])
    W = sp.eye(H.shape[0],format="csc") if metric is None else _symmetric(metric)
    v,_,method = _projected_modes(H,B,W,n_modes)
    return dict(method=method,minima=v.tolist())


def lowest_mode(H,B,W,need_vector=True):
    H = _symmetric(H)
    B,_ = _rows(B,H.shape[0])
    v,X,_ = _projected_modes(H,B,_symmetric(W),1)
    return float(v[0]),X[:,0] if need_vector else None


def stable_tangent(H,B,W):
    try:
        return projected_inertia(H,B)
    except ArithmeticError:
        spec = constrained_spectrum(H,B,W)
        v = spec["minima"][0]
        return dict(negative=int(v < -1e-7),near_zero=int(abs(v)<=1e-7),
                    positive=None,full_inertia_checked=False,method=spec["method"],
                    lowest_computed_eigenvalue=v)


def section_diagnostics(hessian,gauge_rows,amplitude_rows,alpha_deg,metric=None,spectrum=True):
    H = _symmetric(hessian)
    n = H.shape[0]
    G = gauge_rows.toarray() if sp.issparse(gauge_rows) else np.asarray(gauge_rows)
    A = amplitude_rows.toarray() if sp.issparse(amplitude_rows) else np.asarray(amplitude_rows)
    B,norms = _rows(np.vstack((G,A)),n)
    K = _border(H,B)
    Ke,d = _equilibrate(K)
    rhs = np.zeros((len(d),2))
    rhs[-2:] = np.diag(1./norms[-2:])
    y = d[:,None]*splu(Ke).solve(d[:,None]*rhs)
    curv = -y[-2:]/norms[-2:,None]
    skew = la.norm(curv-curv.T)/max(1.,la.norm(curv))
    rel = la.norm(K@y-rhs)/max(la.norm(rhs),1e-30)
    if skew>1e-5 or rel>5e-5:
        raise ArithmeticError("inaccurate bordered sensitivity")
    curv = (curv+curv.T)/2
    a = np.deg2rad(2*alpha_deg)
    e = np.array([np.cos(a),np.sin(a)])
    W = sp.eye(n,format="csc") if metric is None else _symmetric(metric)
    out = dict(d2U_dq2_N_per_mm=curv.tolist(),d2U_dC2_N_per_mm=float(e@curv@e),
               sensitivity_skew_rel=float(skew),bordered_residual_rel=float(rel),
               section_inertia=stable_tangent(H,B,W))
    if spectrum:
        out["section_spectrum"] = constrained_spectrum(H,B,W)
        b1 = np.vstack((G,np.array([-e[1],e[0]])@A))
        out["orientation_spectrum"] = constrained_spectrum(H,b1,W)
    return out
