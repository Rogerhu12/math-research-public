"""Solve a large sparse LP by restricted masters and check every row of its original matrix."""
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import OptimizeResult, linprog as scipy_linprog

COUNTER=0


def original_matrix_digest(A,b,objective,lo,hi):
    h=hashlib.sha256()
    for v in (A.indptr,A.indices,A.data,b,objective,lo,hi):
        a=np.ascontiguousarray(v)
        h.update(str(a.shape).encode())
        h.update(a.dtype.str.encode())
        h.update(memoryview(a).cast("B"))
    return h.hexdigest()


def active_batch(violation,mask,count=240):
    pool=np.flatnonzero(mask)
    if not len(pool):return pool
    best_general=pool[np.argsort(-violation[pool])[:count]]
    largest_by_interval=[]
    for k in range(0,len(mask),96):
        local=np.flatnonzero(mask[k:k+96])+k
        if len(local):largest_by_interval.append(int(local[np.argmax(violation[local])]))
    return np.unique(np.r_[best_general,np.asarray(largest_by_interval,dtype=int)])


def linprog(c,*,A_ub,b_ub,bounds,method="highs"):
    global COUNTER
    COUNTER+=1
    stage=COUNTER;start=time.monotonic()
    A=sparse.csr_matrix(A_ub,dtype=float)
    A.sum_duplicates();A.sort_indices()
    b=np.asarray(b_ub,dtype=float)
    c=np.asarray(c,dtype=float)
    lower=np.array([-np.inf if a is None else a for a,v in bounds])
    upper=np.array([np.inf if v is None else v for a,v in bounds])
    digest=original_matrix_digest(A,b,c,lower,upper)
    name=f"complete-input-and-row-return-{stage}"
    saved=Path("verified-lp-prefix")/(name+".npz")
    selected=np.diff(A.indptr)<=3
    bound_seed=np.maximum(lower,np.minimum(upper,0.))
    raw=A@bound_seed-b
    selected[active_batch(raw,np.ones(len(b),bool),500)]=True
    trace=[]
    if saved.exists():
        previous=np.load(saved)
        if str(previous["original_digest"])!=digest:
            raise ValueError("the upstream LP prefix uses another full matrix, objective or bound")
        selected[previous["selected"]]=True
        trace=list(json.loads(str(previous["trace"])))
    sparse.save_npz(name+"-inequalities.npz",A)
    def checkpoint(x=None):
        fields=dict(original_digest=digest,selected=np.flatnonzero(selected),trace=json.dumps(trace),
                    objective=c,lower=lower,upper=upper,b=b)
        if x is not None:fields["complete_current_primal"]=x
        np.savez_compressed(name+".tmp.npz",**fields);Path(name+".tmp.npz").replace(name+".npz")
    checkpoint()
    # When the unchanged field is already feasible in phase I, its zero
    # geometry objective is exactly the bound imposed by that variable.
    # All products below are zero or the exact negation of one binary float.
    if c[-2]==1. and np.count_nonzero(c)==1 and lower[-2]==0. and np.isfinite(upper[-1]):
        scalar = A[:, -1].toarray().ravel()
        seed = np.zeros(len(c));seed[-1] = upper[-1]
        if (np.all((scalar==0.)|(scalar==-1.)) and np.all(seed>=lower) and np.all(seed<=upper)
                and np.all(np.where(scalar==-1.,-upper[-1],0.)<=b)):
            trace.append(dict(phase_one_exact_objective_lower=0,certified_primal_value=0,
                original_row_count=len(b),coefficients_in_only_nonzero_column=[-1,0]))
            checkpoint(seed)
            Path(name+".json").write_text(json.dumps(dict(original_digest=digest,trace=trace),indent=2))
            print("FULL LP EXACT UNCHANGED PHASE I",stage,digest,len(b),flush=True)
            return OptimizeResult(success=True,status=0,fun=0.,x=seed,message="Every original dyadic row accepts the unchanged zero-objective field")
    for iteration in range(80):
        ids=np.flatnonzero(selected)
        out=scipy_linprog(c,A_ub=A[ids],b_ub=b[ids],bounds=bounds,method="highs-ipm",
                         options={"time_limit":360.,"primal_feasibility_tolerance":2.e-9,
                                  "dual_feasibility_tolerance":2.e-9,"ipm_optimality_tolerance":1.e-9})
        if not out.success:
            out=scipy_linprog(c,A_ub=A[ids],b_ub=b[ids],bounds=bounds,method="highs-ds",
                             options={"time_limit":240.,"primal_feasibility_tolerance":2.e-9,"dual_feasibility_tolerance":2.e-9})
        if not out.success:
            trace.append(dict(round=iteration,selected=len(ids),solver_status=int(out.status),message=out.message))
            checkpoint();return out
        violation=A@out.x-b
        worst=max(0.,float(violation.max()),float(np.max(lower-out.x)),float(np.max(out.x-upper)))
        active_res=max(0.,float(violation[ids].max()))
        target=float(c@out.x)
        # A restricted problem gives an objective lower bound in exact arithmetic.
        # Report the explicit numerical dual objective and residual separately.
        dual=float(b[ids]@out.ineqlin.marginals)
        il=np.isfinite(lower);iu=np.isfinite(upper)
        dual+=float(lower[il]@out.lower.marginals[il]+upper[iu]@out.upper.marginals[iu])
        stationary=c-A[ids].T@out.ineqlin.marginals-out.lower.marginals-out.upper.marginals
        trace.append(dict(round=iteration,selected=len(ids),all_rows=len(b),max_full_violation=worst,
                          max_current_master_violation=active_res,primal=target,master_dual=dual,
                          numerical_duality_gap=target-dual,stationarity=float(np.max(abs(stationary))),
                          wall_seconds=time.monotonic()-start))
        print("COMPLETE LP ROW EXCHANGE",stage,trace[-1],flush=True)
        if worst<=1.e-8:
            checkpoint(out.x)
            Path(name+".json").write_text(json.dumps(dict(original_digest=digest,trace=trace),indent=2))
            return out
        added=active_batch(violation,(violation>2.e-9)&~selected)
        if not len(added):
            checkpoint(out.x)
            raise ArithmeticError(("all retained rows already included but full primal failed",worst))
        selected[added]=True;checkpoint(out.x)
    raise ArithmeticError("the genuinely distinct original LP rows have not yet all passed")
