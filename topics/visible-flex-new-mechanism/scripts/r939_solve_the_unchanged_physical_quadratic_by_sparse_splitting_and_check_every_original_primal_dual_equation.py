"""A sparse splitting solve of the unchanged physical quadratic, checked in original units.

This module keeps the original hard constraints and the same minimum
common slack for the remaining metric constraints. Whitening is an
invertible change of variables. No direction is returned on the basis of
a library status alone: original primal, dual, stationarity and
complementarity residuals are all checked.

OSQP API: https://osqp.org/docs/interfaces/python.html
Settings: https://osqp.org/docs/interfaces/solver_settings.html
Pinned runtime: osqp==1.1.3 (CPython 3.12 Linux ARM wheel available).
"""
import hashlib
import json
import time

import numpy as np
from scipy.linalg import cho_factor,cho_solve,solve_triangular
from scipy.optimize import linprog
from scipy.sparse import csc_matrix,eye
import osqp

_WARM={}


def solve_many_curvature_qp(H,g,C,b,hard_rows,feasibility_tolerance=2e-7,
        stationarity_tolerance=2e-6,maximum_iterations=1200):
    started=time.perf_counter_ns()
    H=np.asarray(H,dtype=float);H=.5*(H+H.T)
    g,C,b=map(lambda v:np.asarray(v,dtype=float),(g,C,b))
    n,m=len(g),len(b);hard_rows=int(hard_rows)
    if H.shape!=(n,n) or C.shape!=(m,n) or not 0<=hard_rows<=m:
        raise ValueError("Inconsistent actual quadratic dimensions")
    if not all(np.isfinite(v).all() for v in (H,g,C,b)):
        raise ValueError("A quadratic input is not finite")
    factor=cho_factor(H,lower=True,check_finite=True)
    x0=-cho_solve(factor,g)
    T=solve_triangular(factor[0],C.T,lower=True,check_finite=False).T
    lengths=np.linalg.norm(T,axis=1)
    soft=np.arange(m)>=hard_rows
    if np.any((lengths[:hard_rows]<1e-15)&(b[:hard_rows]<-feasibility_tolerance)):
        raise ArithmeticError("A zero hard row has a negative bound")
    lengths=np.maximum(lengths,1e-15)
    A=T/lengths[:,None]
    d=(b-C@x0)/lengths
    phase=linprog(np.r_[np.zeros(n),1.],
        A_ub=np.column_stack((A,-soft.astype(float)/lengths)),b_ub=d,
        bounds=[(None,None)]*n+[(0,None)],method="highs",
        options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
    if not phase.success:
        raise ArithmeticError("Unchanged hard/soft phase is infeasible: "+phase.message)
    rho=max(0.,float(phase.x[-1]))
    dual_phase=-np.asarray(phase.ineqlin.marginals)/lengths
    dual_value=-float(b@dual_phase)
    phase_errors=dict(
        phase_duality_gap=abs(rho-dual_value)/max(1.,abs(rho),abs(dual_value)),
        phase_dual_balance_error=float(np.linalg.norm(C.T@dual_phase))/
            max(1.,float(np.linalg.norm(C))*float(np.linalg.norm(dual_phase))),
        phase_dual_nonnegativity_error=float(max(0.,-dual_phase.min())) if m else 0.,
        phase_soft_dual_budget_excess=float(max(0.,dual_phase[soft].sum()-1.)))
    if max(phase_errors.values())>1e-6:
        raise ArithmeticError("Original-unit phase dual conditions failed")
    relaxed=b+rho*soft
    upper=(relaxed-C@x0)/lengths
    phase_x=x0+solve_triangular(factor[0],phase.x[:n],lower=True,trans="T",check_finite=False)
    phase_violation=max(0.,float(np.max(C@phase_x-relaxed))) if m else 0.
    absolute=feasibility_tolerance*max(1.,float(np.max(abs(relaxed)))) if m else feasibility_tolerance
    hard_absolute=feasibility_tolerance*max(1.,float(np.max(abs(b[:hard_rows])))) if hard_rows else absolute
    phase_read=dict(hard_rows=hard_rows,total_rows=m,
        minimum_common_curvature_shortfall=rho,
        maximum_phase_inequality_violation=phase_violation,
        phase_iterations=int(phase.nit),phase_dual_multipliers=dual_phase.tolist(),
        phase_dual_value=dual_value,**phase_errors,
        phase_is_an_ordinary_floating_point_LP_not_a_directed_certificate=True,
        phase_vector_is_never_used_to_initialize_the_quadratic_solver=True)
    print("SPLITTING_QP_PHASE_I",json.dumps(phase_read),flush=True)
    identity=hashlib.sha256(H.tobytes()+g.tobytes()).hexdigest()
    solver=osqp.OSQP()
    solver.setup(P=eye(n,format="csc"),q=np.zeros(n),A=csc_matrix(A),
        l=np.full(m,-np.inf),u=upper,verbose=False,
        eps_abs=1e-10,eps_rel=1e-10,eps_prim_inf=1e-10,eps_dual_inf=1e-10,
        max_iter=max(20000,100*int(maximum_iterations)),time_limit=90.,
        polishing=True,polish_refine_iter=10,scaled_termination=False,
        adaptive_rho=True,adaptive_rho_interval=50,check_termination=25)
    warm_used=_WARM.get("identity")==identity
    if warm_used:
        L=np.tril(factor[0])
        solver.warm_start(x=L.T@(_WARM["physical_direction"]-x0))
    result=solver.solve(raise_error=False)
    if result.x is None or result.y is None or not np.isfinite(result.x).all() or not np.isfinite(result.y).all():
        raise ArithmeticError("Splitting quadratic returned no finite primal-dual pair")
    attempts=[dict(method="whitened_OSQP",status=str(result.info.status),
        iterations=int(result.info.iter),polishing_status=int(result.info.status_polish),
        internal_primal_residual=float(result.info.prim_res),
        internal_dual_residual=float(result.info.dual_res),
        warm_started_at_a_previous_checked_direction=warm_used)]

    def assess(y,normalized_multipliers):
        x=x0+solve_triangular(factor[0],y,lower=True,trans="T",check_finite=False)
        original_dual=np.asarray(normalized_multipliers)/lengths
        dual_negative=max(0.,float(-original_dual.min())) if m else 0.
        multipliers=np.maximum(0.,original_dual)
        gradient=H@x+g;dualgrad=C.T@multipliers
        residual=C@x-relaxed
        station=float(np.linalg.norm(gradient+dualgrad))/max(
            1.,float(np.linalg.norm(gradient)),float(np.linalg.norm(dualgrad)))
        comp=max(0.,float(np.max(abs(multipliers*residual)))) if m else 0.
        comp/=max(1.,abs(float(x@gradient)),abs(float(multipliers@relaxed)))
        violation=max(0.,float(residual.max())) if m else 0.
        hard_violation=max(0.,float((C@x-b)[:hard_rows].max())) if hard_rows else 0.
        rec=dict(maximum_inequality_violation=violation,
            maximum_hard_boundary_violation=hard_violation,
            stationarity_relative_error=station,complementarity_relative_error=comp,
            original_dual_nonnegativity_error=dual_negative,
            quadratic_value=float(.5*x@(H@x)+g@x),
            active_rows=np.flatnonzero(multipliers>0).tolist(),
            multipliers=multipliers.tolist(),linear_residual=(C@x).tolist(),
            original_requested_upper=b.tolist(),relaxed_requested_upper=relaxed.tolist())
        good=(np.isfinite(x).all() and violation<=absolute and hard_violation<=hard_absolute
            and station<=stationarity_tolerance and comp<=stationarity_tolerance
            and dual_negative<=stationarity_tolerance)
        return x,rec,bool(good)

    x,read,good=assess(np.asarray(result.x),np.asarray(result.y))
    if not good:
        # The library's active-set polish can miss nearly redundant rows.
        # An independent SVD of the proposed positive-dual rows is assessed in the
        # ORIGINAL objective and every original inequality, including inactive rows.
        dual=np.maximum(0.,np.asarray(result.y))
        active=np.flatnonzero(dual>1e-10*max(1.,float(dual.max())))
        if len(active):
            U,s,Vh=np.linalg.svd(A[active],full_matrices=False)
            keep=s>max(1e-13,1e-11*float(s[0]))
            z=U[:,keep].T@upper[active]
            y=Vh[keep].T@(z/s[keep])
            mu=-U[:,keep]@(z/(s[keep]*s[keep]))
            if np.min(mu)>=-1e-9:
                proposed=np.zeros(m);proposed[active]=np.maximum(0.,mu)
                xx,rd,ok=assess(y,proposed)
                attempts.append(dict(method="independent_active_row_SVD",rows=len(active),
                    rank=int(keep.sum()),original_KKT_passed=ok))
                if ok:x,read,good=xx,rd,True
    read.update(phase_read)
    read.update(solver_success=good,
        solver_message="original KKT accepted" if good else "original KKT rejected",
        solver_attempts=attempts,solver_iterations=int(result.info.iter),
        wall_ns=time.perf_counter_ns()-started,
        exact_same_physical_quadratic=True,quadratic_is_not_a_finite_shape_certificate=True)
    print("SPLITTING_QP_ORIGINAL_KKT",json.dumps(read),flush=True)
    if not good:
        raise ArithmeticError("The splitting solve failed the unchanged original-unit KKT gate")
    _WARM.clear();_WARM.update(identity=identity,physical_direction=x.copy())
    return x,read
