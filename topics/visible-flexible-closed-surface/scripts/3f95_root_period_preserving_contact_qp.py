"""Full-normal contact correction in an explicitly retained period nullspace.

This module is a numerical producer, not a continuous geometric certificate.
The caller must provide the actual full normal operator, all retained contact
rows, and the original nonlinear observers. No ridge is added to the dual.
"""
from pathlib import Path
from types import SimpleNamespace
import hashlib
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import csr_matrix

def sha(value):
    return hashlib.sha256(np.ascontiguousarray(value).tobytes()).hexdigest()

def constrained_step(inverse, normal, rhs, D, r, A, b, field,
                     cutoff=1e-12, tolerance=2e-8, maxiter=12000, fraction=1.):
    if inverse.field != field or inverse.method != "literal-complete-periodic-normal-inverse":
        raise ValueError("the actual complete normal inverse and field are required")
    rhs = np.asarray(rhs, dtype=float).ravel()
    D, r = np.asarray(D, dtype=float), np.asarray(r, dtype=float).ravel()
    A, b = csr_matrix(A, dtype=float, copy=True), np.asarray(b, dtype=float).ravel()
    n = len(rhs)
    if D.shape != (len(r), n) or A.shape != (len(b), n):
        raise ValueError("different complete coefficient coordinates")
    if not 0 < cutoff < 1 or not 0 < tolerance < 1e-5 or not 0 < fraction <= 1:
        raise ValueError("invalid spectral or actual residual tolerance")
    if not all(np.all(np.isfinite(z)) for z in (rhs, D, r, A.data, b)):
        raise ValueError("nonfinite original differential or constraint")
    # Recompute the unconstrained Newton vector from the same full N.
    # A one-halfspace-corrected Newton vector is not substituted here.
    d0 = np.asarray(inverse.apply(rhs)).ravel()
    V = np.array([inverse.apply(row) for row in D])
    inverse_error = max(
        np.linalg.norm(normal(d0)-rhs)/max(np.linalg.norm(rhs), 1e-300),
        max(np.linalg.norm(normal(v)-row)/max(np.linalg.norm(row), 1e-300)
            for v, row in zip(V, D, strict=True)))
    if inverse_error > tolerance:
        raise ArithmeticError(("actual full normal inverse residual", inverse_error))
    G = D @ V.T
    scale = max(float(np.max(abs(G))), 1e-300)
    symmetry = float(np.max(abs(G-G.T))/scale)
    if symmetry > tolerance:
        raise ArithmeticError(("period normal Gram symmetry", symmetry))
    G = (G+G.T)/2
    eigen, U = np.linalg.eigh(G)
    if eigen[-1] <= 0 or eigen[0] < -tolerance*eigen[-1]:
        raise ArithmeticError("actual period Gram is not positive semidefinite")
    keep = eigen > cutoff*eigen[-1]
    basis, retained_eigen = U[:, keep], eigen[keep]
    if not len(retained_eigen):
        raise ArithmeticError("empty retained period subspace")
    pinv = lambda value: basis @ ((basis.T @ value)/retained_eigen)
    target = fraction*r
    e = d0 - V.T @ pinv(target + D @ d0)
    period_scale = max(float(np.linalg.norm(basis.T @ target)), 1e-300)
    initial_equality = float(np.linalg.norm(basis.T @ (D @ e+target))/period_scale)
    if initial_equality > 5*tolerance:
        raise ArithmeticError(("retained period equality", initial_equality))

    def restricted_inverse(row):
        value = np.asarray(inverse.apply(row)).ravel()
        return value - V.T @ pinv(D @ value)

    # Every submitted inequality is retained, including redundant rows.
    # The full dual may be singular. Regularizing it would change the problem.
    qrows = np.empty((len(b), n))
    for i in range(len(b)):
        qrows[i] = restricted_inverse(A.getrow(i).toarray().ravel())
    H = np.asarray(A @ qrows.T)
    hscale = max(float(np.max(abs(H))), 1e-300)
    dual_symmetry = float(np.max(abs(H-H.T))/hscale)
    if dual_symmetry > 5*tolerance:
        raise ArithmeticError(("period-nullspace contact Gram symmetry", dual_symmetry))
    H = (H+H.T)/2
    diagonal = np.diag(H)
    # A literal zero original coefficient row is exactly 0 <= b_i.
    # Keep it in A, H, the dual and every original KKT check. It needs no
    # division by its zero norm. A merely small nonzero row is not treated
    # as zero: its unresolved norm still stops this numerical producer.
    A.eliminate_zeros()
    literal_zero = np.diff(A.indptr) == 0
    if np.any(literal_zero & (b < 0)):
        raise ArithmeticError("an original literal zero row has a negative bound")
    # A nonpositive computed norm is never proof that the row vanishes.
    # Provisionally hold its dual multiplier at zero. The original row is
    # still present in A and every primal/dual/KKT check below. If it needs a
    # multiplier the full original checks fail and no direction is returned.
    fixed_zero_dual = diagonal <= 0
    row_scale = np.ones(len(b))
    row_scale[~fixed_zero_dual] = 1/np.sqrt(diagonal[~fixed_zero_dual])
    Hn = H*row_scale[:, None]*row_scale[None, :]
    gap = (b-np.asarray(A @ e).ravel())*row_scale
    gap_scale = max(float(np.max(abs(gap))), 1e-30)
    q = gap/gap_scale
    objective = lambda z: (float(.5*z@(Hn@z)+q@z), Hn@z+q)
    if np.all(fixed_zero_dual):
        result = SimpleNamespace(x=np.zeros(len(b)),success=True,
            message="all contact multipliers provisionally zero; original KKT pending",nit=0)
    else:
        result = minimize(objective, np.zeros(len(b)), jac=True, method="L-BFGS-B",
            bounds=[(0.,0.) if fixed else (0.,None) for fixed in fixed_zero_dual],
            options=dict(maxiter=maxiter, maxls=80, ftol=1e-15,
                         gtol=tolerance/10, maxcor=30))
    z = np.asarray(result.x)
    multipliers = row_scale*gap_scale*z
    d = e - qrows.T @ multipliers

    # Check the submitted original inequalities, not just the optimizer flag.
    actual_slack = (b-np.asarray(A @ d).ravel())*row_scale/gap_scale
    dual_gradient = Hn@z+q
    gradient_consistency = float(np.max(abs(actual_slack-dual_gradient)))
    primal = max(0., -float(np.min(actual_slack)))
    dual = max(0., -float(np.min(z)))
    projected = np.where(z > 0., actual_slack, np.minimum(actual_slack, 0.))
    projected_error = float(np.max(abs(projected)))
    complementarity = float(np.max(abs(z*actual_slack))/max(1., float(np.max(abs(z)))))
    retained_period = float(np.linalg.norm(basis.T @ (D @ d+target))/period_scale)
    Nia = np.asarray(inverse.apply(np.asarray(A.T @ multipliers).ravel())).ravel()
    eta = pinv(target+D@d0-D@Nia)
    stationarity_terms = (normal(d-d0), np.asarray(A.T @ multipliers).ravel(), D.T @ eta)
    stationarity = float(np.linalg.norm(sum(stationarity_terms)) /
        max(sum(float(np.linalg.norm(term)) for term in stationarity_terms), 1e-300))
    maximum_kkt = max(primal, dual, projected_error, complementarity,
                      stationarity, retained_period, gradient_consistency)
    report = dict(field=field, full_normal_method=inverse.method, unknowns=n,
        original_contact_rows=len(b), literal_zero_contact_rows=int(sum(literal_zero)),
        provisionally_zero_dual_rows=int(sum(fixed_zero_dual)),
        period_rows=len(r), retained_period_rank=int(sum(keep)),
        period_cutoff=cutoff, period_eigenvalues=eigen.tolist(),
        requested_period_fraction=float(fraction),
        target_period_residual_sha=sha(target),
        full_inverse_relative=inverse_error, period_gram_symmetry=symmetry,
        contact_gram_symmetry=dual_symmetry, retained_period_relative=retained_period,
        original_primal_normalized=primal, dual_negative=dual,
        projected_dual_gradient=projected_error, complementary_slackness=complementarity,
        full_normal_stationarity=stationarity, original_gradient_consistency=gradient_consistency,
        actual_kkt_max=maximum_kkt, requested_kkt_tolerance=tolerance,
        optimizer_success=bool(result.success), optimizer_message=str(result.message),
        optimizer_iterations=int(result.nit), original_rhs_sha=sha(rhs),
        period_D_sha=sha(D), period_r_sha=sha(r),
        contact_csr_data_sha=sha(A.data), contact_csr_indices_sha=sha(A.indices),
        contact_csr_indptr_sha=sha(A.indptr), contact_bound_sha=sha(b),
        direction_sha=sha(d), direction_norm=float(np.linalg.norm(d)),
        true_period_derivative=float(2*r@(D@d)),
        predicted_period_objective=float((r+D@d)@(r+D@d)),
        no_dual_ridge=True, no_original_contact_removed=True,
        retained_period_equality_only=True, nonlinear_accepted=False,
        source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    if maximum_kkt > tolerance:
        report["status"] = "unresolved-original-KKT"
        return None, report
    if report["true_period_derivative"] >= 0:
        report["status"] = "retained-period-equality-without-full-period-descent"
        return None, report
    report["status"] = "linear-original-KKT-checked"
    return d, report
