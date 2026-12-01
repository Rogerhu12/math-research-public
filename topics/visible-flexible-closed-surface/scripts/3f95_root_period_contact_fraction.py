"""Find an explicitly reported feasible retained-period fraction.

This is a finite floating-point LP on the submitted original contact rows.
An LP status is not a proof of geometric or exact linear infeasibility.
No returned fraction is a nonlinear accepted field.
"""
from pathlib import Path
import hashlib
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack

def sha(value):
    return hashlib.sha256(np.ascontiguousarray(value).tobytes()).hexdigest()

def choose_fraction(D, r, basis, A, b, field, tolerance=2e-8,
                    safety=.9, minimum_fraction=1e-7):
    D, r = np.asarray(D,dtype=float), np.asarray(r,dtype=float).ravel()
    basis = np.asarray(basis,dtype=float)
    A, b = csr_matrix(A,dtype=float,copy=True), np.asarray(b,dtype=float).ravel()
    if D.ndim!=2 or D.shape[0]!=len(r) or A.shape!=(len(b),D.shape[1]):
        raise ValueError("different original coefficient coordinates")
    if basis.ndim!=2 or basis.shape[0]!=len(r) or basis.shape[1]==0:
        raise ValueError("an explicit nonempty retained period basis is required")
    if not (0<tolerance<1e-5 and 0<safety<=1 and 0<minimum_fraction<1):
        raise ValueError("invalid actual feasibility tolerance or fraction range")
    if not all(np.all(np.isfinite(z)) for z in (D,r,basis,A.data,b)):
        raise ValueError("nonfinite original finite problem")
    orthogonality = float(np.max(abs(basis.T@basis-np.eye(basis.shape[1]))))
    if orthogonality>tolerance:
        raise ValueError("retained period basis is not orthonormal")
    C, q = basis.T@D, basis.T@r
    qnorm = float(np.linalg.norm(q))
    if qnorm==0:
        return None,dict(status="zero-retained-period-residual",field=field,
                         nonlinear_accepted=False)
    # This Euclidean vector only equilibrates the LP variables. It is neither
    # the final direction nor a replacement for the complete normal inverse.
    scale_vector = np.linalg.lstsq(C,-q,rcond=1e-13)[0]
    coefficient_scale = max(float(np.max(abs(scale_vector))),1e-15)
    row_size = np.asarray(abs(A).max(axis=1).toarray()).ravel()
    row_scale = np.maximum.reduce((abs(b),row_size*coefficient_scale,
                                  np.full(len(b),1e-30)))
    An = A.multiply((coefficient_scale/row_scale)[:,None]).tocsr()
    Aub = hstack((An,csr_matrix((len(b),1))),format="csr")
    # An additional true full-period descent requirement includes the
    # discarded period complement; retained equality alone does not do so.
    descent = np.r_[2*(r@D)*coefficient_scale/(qnorm*qnorm),1.]
    Aub = vstack((Aub,csr_matrix(descent.reshape(1,-1))),format="csr")
    bub = np.r_[b/row_scale,0.]
    Aeq = csr_matrix(np.column_stack((C*coefficient_scale/qnorm,q/qnorm)))
    objective = np.zeros(D.shape[1]+1)
    objective[-1] = -1.
    result = linprog(objective,A_ub=Aub,b_ub=bub,A_eq=Aeq,
        b_eq=np.zeros(len(q)),bounds=[(None,None)]*D.shape[1]+[(0.,1.)],
        method="highs",options=dict(primal_feasibility_tolerance=1e-9,
                                   dual_feasibility_tolerance=1e-9))
    report = dict(field=field,unknowns=D.shape[1],original_contact_rows=len(b),
        retained_period_rank=basis.shape[1],retained_basis_orthogonality=orthogonality,
        period_D_sha=sha(D),period_r_sha=sha(r),retained_basis_sha=sha(basis),
        contact_csr_data_sha=sha(A.data),contact_csr_indices_sha=sha(A.indices),
        contact_csr_indptr_sha=sha(A.indptr),contact_bound_sha=sha(b),
        coefficient_scale=coefficient_scale,original_row_scale_sha=sha(row_scale),
        extra_true_period_descent_row=True,original_contact_rows_removed=0,
        lp_status=int(result.status),lp_message=str(result.message),
        lp_success=bool(result.success),lp_iterations=int(result.nit),
        requested_original_tolerance=tolerance,nonlinear_accepted=False,
        exact_infeasibility_proved=False,
        source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    if not result.success or result.x is None:
        report["status"]="unresolved-finite-contact-period-LP"
        return None,report
    beta = float(result.x[-1])
    d = np.asarray(result.x[:-1])*coefficient_scale
    if not np.isfinite(beta) or not 0<beta<=1 or not np.all(np.isfinite(d)):
        report.update(status="no-positive-finite-period-fraction",lp_fraction=beta)
        return None,report
    # Scaling toward zero preserves every original inequality only if zero
    # itself satisfies all original bounds. Otherwise retain the LP fraction.
    zero_anchor = bool(np.all(b>=0))
    contraction = safety if zero_anchor else 1.
    beta *= contraction
    d *= contraction
    linear = D@d
    primal = max(0.,float(np.max((np.asarray(A@d).ravel()-b)/row_scale)))
    equality = float(np.linalg.norm(basis.T@(linear+beta*r))/(beta*qnorm))
    derivative = float(2*r@linear)
    descent_violation = max(0.,(derivative+beta*qnorm*qnorm)/(beta*qnorm*qnorm))
    maximum = max(primal,equality,descent_violation)
    report.update(lp_maximum_fraction=float(result.x[-1]),
        requested_period_fraction=beta,zero_satisfies_all_original_bounds=zero_anchor,
        applied_fraction_safety=contraction,original_primal_normalized=primal,
        retained_period_relative=equality,full_period_descent_violation=descent_violation,
        actual_feasibility_max=maximum,true_full_period_derivative=derivative,
        feasibility_direction_sha=sha(d),feasibility_direction_norm=float(np.linalg.norm(d)))
    if maximum>tolerance or beta<minimum_fraction or derivative>=0:
        report["status"]="unresolved-original-fraction-feasibility"
        return None,report
    report["status"]="finite-original-fraction-feasibility-checked"
    return beta,report
