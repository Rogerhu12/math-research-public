"""Refine a full-rank congruence of the archived natural operator without omitting any shell direction."""
import json
from pathlib import Path
import time
import numpy as np
from scipy.linalg import cholesky, solve_triangular
from fold_source_checkpoint_4f20805d import atomic_json
import amplitude_radial_equilibrium_4f20805d as radial

def require(ok,message):
    if not ok:raise ValueError(message)

def sym(a):
    return .5*(a+a.T)

def metric_gram(H,Z,extended=False):
    if not extended:return Z.T@(H@Z)
    ld=np.longdouble
    require(np.finfo(ld).eps<np.finfo(float).eps/16,'Need a genuinely wider accumulation type')
    # Work in contiguous column panels. Each scalar is a sum in the wider type,
    # evaluated for the real binary64 H and the same rounded solver coordinates Z.
    a=np.ascontiguousarray(H,dtype=ld)
    zt=np.ascontiguousarray(Z.T,dtype=ld)
    out=np.empty((Z.shape[1],Z.shape[1]),dtype=float)
    for first in range(0,Z.shape[1],32):
        last=min(first+32,Z.shape[1])
        hz=np.ascontiguousarray(a@zt[first:last].T)
        out[:,first:last]=np.asarray(zt@hz,dtype=float)
    return out

def gauge_project(Z,G):
    row_norm=np.linalg.norm(G,axis=1)
    Q,_=np.linalg.qr((G/row_norm[:,None]).T,mode='reduced')
    small=G@Q
    for _ in range(2):
        rhs=np.asarray(np.asarray(G,dtype=np.longdouble)@np.asarray(Z,dtype=np.longdouble),dtype=float)
        Z-=Q@np.linalg.solve(small,rhs)
    return Z

def right_solve(T,L):
    return solve_triangular(L,T.T,lower=True,check_finite=False).T

def refine(shell,H,oldsolver,a,work):
    n=shell.size;ids=shell.parent_indices
    add=np.setdiff1d(np.arange(n),ids)
    G=shell.gauge;W=oldsolver.W
    require(n==3168 and len(ids)==2937 and len(add)==231 and W.shape==(2937,2931) and
            np.array_equal(H,H.T) and np.isfinite(H).all(),'Different measured W2 reference or source dimensions')
    contract=work['contract']
    ptr=a.out/'whitening_progress.json'
    detail=[]
    if ptr.is_file():
        rec=json.loads(ptr.read_bytes())
        zfile=a.out/rec['file']
        require(zfile.name=='W2_whitening_'+rec['coordinate_sha256']+'.npz' and
                rec['contract']==contract and rec['reference_sha256']==radial.digest(H) and
                rec['state_sha256']==radial.sha(zfile),'Incompatible full-space whitening state')
        with np.load(zfile,allow_pickle=False) as f:Z=f['Z'].copy()
        require(Z.shape==(n,n-6) and np.isfinite(Z).all(),'Bad restored physical coordinates')
        detail=rec['iterations']
    else:
        T=np.zeros((n,n-6))
        T[ids,:W.shape[1]]=W
        T[np.ix_(add,np.arange(W.shape[1],T.shape[1]))]=np.eye(len(add))
        T[ids,W.shape[1]:]=-np.linalg.pinv(oldsolver.s.gauge)@G[:,add]
        if np.max(abs(G@T))>1e-8:
            T=gauge_project(T,G)
        require(np.max(abs(G@T))<=1e-8,'Wrong physical starting nullspace')
        A=sym(metric_gram(H,T))
        scales=np.sqrt(np.diag(A))
        require(np.isfinite(scales).all() and min(scales)>0,'The archived metric has an unresolved diagonal')
        R=A/scales[:,None]/scales[None,:]
        mode='binary64'
        try:L=cholesky(R,lower=True)
        except np.linalg.LinAlgError:
            R=sym(metric_gram(H,T/scales,True))
            L=cholesky(R,lower=True)
            mode='extended-accumulation'
        Z=right_solve(T/scales,L)
        detail.append(dict(step='initial_full_cholesky',dimension=n-6,accumulation=mode,
            minimum_scaled_pivot=float(np.min(np.diag(L))),maximum_scaled_pivot=float(np.max(np.diag(L))),
            smallest_original_scale=float(min(scales)),largest_original_scale=float(max(scales))))
        del T,R,A,L
    eye=np.eye(n-6)
    def checkpoint():
        zd=radial.digest(Z)
        zfile=a.out/('W2_whitening_'+zd+'.npz')
        previous=json.loads(ptr.read_bytes())['file'] if ptr.is_file() else None
        if not zfile.is_file():
            temp=zfile.with_suffix('.tmp')
            with temp.open('wb') as f:np.savez_compressed(f,Z=Z)
            temp.replace(zfile)
        atomic_json(ptr,dict(contract=contract,reference_sha256=work['sha256'],file=zfile.name,
            coordinate_sha256=zd,state_sha256=radial.sha(zfile),iterations=detail))
        if previous and previous!=zfile.name:(a.out/previous).unlink(missing_ok=True)
    for attempt in range(4):
        if time.monotonic()>=a.deadline:
            if not ptr.exists():checkpoint()
            raise TimeoutError('Saved all W2 coordinates before another Gram evaluation')
        t0=time.monotonic()
        g64=metric_gram(H,Z)
        double_err=float(np.linalg.norm(g64-eye,ord=np.inf))
        current_pose=float(np.max(abs(G@Z)))
        record=dict(step='certify_or_refine',binary64_gram_inf=double_err,gauge_inf=current_pose)
        if double_err<1e-5 and current_pose<1e-8:
            actual_error=double_err;precision='binary64';passed=True
        else:
            gram=metric_gram(H,Z,True)
            actual_error=float(np.linalg.norm(gram-eye,ord=np.inf))
            record.update(wide_gram_inf=actual_error,wide_skew_inf=float(np.linalg.norm(gram-gram.T,ord=np.inf)),
                          regular_vs_wide_inf=float(np.linalg.norm(gram-g64,ord=np.inf)))
            precision='wide-accumulation-of-binary64-operator-and-coordinates'
            passed=actual_error<1e-5 and current_pose<1e-8
        record.update(wall_seconds=time.monotonic()-t0,passed=bool(passed))
        detail.append(record)
        if passed:
            shell._reference=H;shell.local_whitening=Z;shell.local_whitening_error=actual_error;shell.local_metric_ready=True
            checkpoint()
            audit=dict(physical_eigenvalues_clipped=False,discarded_directions=0,gauged_dimension=n-6,
                added_meridian_coordinates=len(add),new_scalar_meridian_columns=len(add)//33,
                complete_reference_gram_inf=actual_error,whitened_gauge_maximum=current_pose,
                full_gram_evaluation=precision,retained_signed_source_natural_matrix=work['sha256'],
                accepted_physical_whitener=radial.digest(Z),iterations=detail)
            atomic_json(a.out/'full_metric_whitening.json',audit)
            return audit
        if attempt==3:
            checkpoint()
            raise ValueError('Full physical W2 metric or gauge still unresolved after refinement')
        # Correct the affine gauge first, then re-evaluate the Gram of that precise basis.
        if current_pose>=1e-8:
            Z=gauge_project(Z,G)
            gram=metric_gram(H,Z,True)
        L=cholesky(sym(gram),lower=True)
        Z=right_solve(Z,L)
        checkpoint()
