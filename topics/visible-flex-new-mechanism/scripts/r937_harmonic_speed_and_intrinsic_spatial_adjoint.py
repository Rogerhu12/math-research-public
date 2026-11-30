"""Harmonic-speed objectives and one spatial adjoint on an already assembled annulus.

All numerical calls belong in the public scientific runner. The workspace contains
the actual current metric, quadrature and harmonic solve. A saved primal from a
different physical shape is not a current solution. No arrays are written here.
"""
import numpy as np
from numpy.polynomial.chebyshev import chebvander, chebval, chebder


def radial_profile(u, log_speed, mass, degree=6):
    """Finite best radial log-speed profile; this does not install a new material."""
    if int(degree) != degree or degree < 0:
        raise ValueError("nonnegative polynomial degree required")
    t = 2*np.asarray(u)-1
    basis = chebvander(t, int(degree))
    weight = np.sqrt(mass)
    co, _, rank, _ = np.linalg.lstsq(weight[:, None]*basis, weight*log_speed, rcond=None)
    value = basis@co
    derivative = 2*chebval(t, chebder(co)) if len(co) > 1 else np.zeros_like(t)
    normal = basis.T@(mass*(value-log_speed))
    info = dict(kind="fitted diagnostic radial log-speed; target metric unchanged",
                degree=int(degree), coefficients=co.tolist(), rank=int(rank),
                normal_residual=float(np.max(abs(normal))))
    return value, derivative, info


def adjoint_metric_gradient(work, target_profile=None, profile_degree=6,
                            capacity_target=None, capacity_weight=0.):
    """Return R with delta objective = sum R_ij * delta metric_ij.

    Required workspace keys:
      h: (nq,2,2) actual tangent metric;
      weights: (nq,) fixed coordinate quadrature weights;
      ids: (nq,k) global local-node indices;
      gradients: (nq,k,2) local basis gradients in those coordinates;
      values: (nq,k) local basis values;
      free: one-dimensional array of unconstrained global indices;
      node_count: total number of nodes;
      u: (nq,) actual harmonic trial including its fixed boundary lift;
      du: (nq,2) gradient of that same trial;
      solve_free: callable using the current K_ff factorization.

    target_profile(u) returns f, fprime for the specified frozen metric, or None
    selects the best radial polynomial diagnostic. Coefficients at a stationary
    radial fit have zero envelope derivative. The area variation is included.
    """
    h = np.asarray(work["h"], float)
    w = np.asarray(work["weights"], float)
    ids = np.asarray(work["ids"], int)
    gradients = np.asarray(work["gradients"], float)
    values = np.asarray(work["values"], float)
    free = np.asarray(work["free"], int)
    u = np.asarray(work["u"], float)
    du = np.asarray(work["du"], float)
    nq = len(w)
    if h.shape != (nq, 2, 2) or du.shape != (nq, 2) or u.shape != (nq,):
        raise ValueError("incompatible actual metric and harmonic quadrature")
    if ids.ndim != 2 or ids.shape[0] != nq or gradients.shape != (*ids.shape, 2) or values.shape != ids.shape:
        raise ValueError("incompatible conforming basis workspace")
    if not np.isfinite(h).all() or np.any(w <= 0):
        raise ValueError("nonfinite metric or nonpositive quadrature weight")
    determinant = np.linalg.det(h)
    if np.any(determinant <= 0) or np.any(h[:, 0, 0] <= 0):
        raise ArithmeticError("the actual metric is not positive definite")
    inverse = np.linalg.inv(h)
    area = np.sqrt(determinant)
    mass = w*area
    z = np.einsum("nij,nj->ni", inverse, du)
    speed = np.einsum("ni,ni->n", du, z)
    if not np.isfinite(speed).all() or np.any(speed <= 0):
        raise ArithmeticError("zero or nonfinite harmonic gradient on the declared quadrature")
    log_speed = np.log(speed)
    if target_profile is None:
        f, fp, profile = radial_profile(u, log_speed, mass, degree=profile_degree)
    else:
        f, fp = (np.asarray(v, float) for v in target_profile(u))
        if f.shape != u.shape or fp.shape != u.shape or not np.isfinite(f).all() or not np.isfinite(fp).all():
            raise ValueError("target profile must supply finite f(u) and fprime(u)")
        profile = dict(kind="specified frozen target radial log-speed")
    residual = log_speed-f
    local = np.einsum("nki,ni->nk", gradients, z)*(2/speed)[:, None]-values*fp[:, None]
    local *= (mass*residual)[:, None]
    rhs = np.zeros(int(work["node_count"]))
    np.add.at(rhs, ids.ravel(), local.ravel())
    p = np.zeros_like(rhs)
    p[free] = work["solve_free"](rhs[free])
    dp = np.einsum("nki,nk->ni", gradients, p[ids])
    t = np.einsum("nij,nj->ni", inverse, dp)
    zz = z[:, :, None]*z[:, None, :]
    tz = t[:, :, None]*z[:, None, :]
    inner = np.einsum("ni,ni->n", dp, z)
    density = (-residual/speed)[:, None, None]*zz
    density += (.25*residual**2-.5*inner)[:, None, None]*inverse
    density += .5*(tz+tz.swapaxes(1, 2))
    objective = .5*float(np.dot(mass, residual**2))
    capacity = float(np.dot(mass, speed))
    capacity_penalty = 0.
    if capacity_target is not None:
        if capacity_target <= 0 or capacity_weight < 0:
            raise ValueError("invalid fixed capacity target or weight")
        gap = np.log(capacity/float(capacity_target))
        capacity_penalty = .5*capacity_weight*gap*gap
        coefficient = capacity_weight*gap/capacity
        density += coefficient*(.5*speed[:, None, None]*inverse-zz)
    gradient = mass[:, None, None]*density
    if not np.isfinite(gradient).all():
        raise ArithmeticError("nonfinite harmonic-speed adjoint")
    return dict(objective=objective+capacity_penalty, speed_objective=objective,
                capacity=capacity, capacity_penalty=float(capacity_penalty),
                rms_log_speed=float(np.sqrt(np.dot(mass, residual**2)/mass.sum())),
                maximum_absolute_log_speed_residual=float(np.max(abs(residual))),
                minimum_harmonic_speed=float(speed.min()), maximum_harmonic_speed=float(speed.max()),
                minimum_harmonic_value=float(u.min()), maximum_harmonic_value=float(u.max()),
                profile=profile, metric_gradient=gradient, adjoint=p, residual=residual,
                harmonic_speed=speed, new_adjoint_solves=1,
                continuous_axisymmetry_proved=False, relative_gram_lower_bound_proved=False)


def contract_spatial(metric_gradient, true_metric_jacobian):
    """Contract with the already available actual Cartesian Gram derivative."""
    R = np.asarray(metric_gradient)
    H = np.asarray(true_metric_jacobian)
    if H.shape[:3] != R.shape or H.ndim != 4:
        raise ValueError("expected actual nq by 2 by 2 by spatial-coefficient metric derivative")
    return np.einsum("nij,nijk->k", R, H, optimize=True)


def harmonic_direction_variation(work, metric_direction):
    """One optional directional solve using the same actual K, with the lift retained."""
    h = np.asarray(work["h"])
    dh = np.asarray(metric_direction)
    if dh.shape != h.shape:
        raise ValueError("incompatible actual metric direction")
    inverse = np.linalg.inv(h)
    area = np.sqrt(np.linalg.det(h))
    trace = np.einsum("nij,nji->n", inverse, dh)
    dA = area[:, None, None]*(.5*trace[:, None, None]*inverse-inverse@dh@inverse)
    forcing = np.einsum("nij,nj->ni", dA, work["du"])
    local = -np.asarray(work["weights"])[:, None]*np.einsum("nki,ni->nk", work["gradients"], forcing)
    rhs = np.zeros(int(work["node_count"]))
    np.add.at(rhs, np.asarray(work["ids"]).ravel(), local.ravel())
    answer = np.zeros_like(rhs)
    free = np.asarray(work["free"], int)
    answer[free] = work["solve_free"](rhs[free])
    return answer
