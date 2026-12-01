"""Two global material rotation axes, their four closure forms, and one Cartesian fit.

The denominator is (1 + s*s)**2 for s=tan(theta/2).  The implementation
evaluates the same rational position with bounded half-angle weights.  The
caller supplies a globally defined C2 scalar spatial basis and its real six
jets in each chart.  A finite least-squares fit yields a physical position;
whole-sphere error bounds require independent continuum residual bounds.
"""
import numpy as np


def cross_matrix(v):
    v = np.asarray(v, dtype=float)
    z = np.zeros_like(v[..., 0])
    rows = ((z, -v[..., 2], v[..., 1]),
            (v[..., 2], z, -v[..., 0]),
            (-v[..., 1], v[..., 0], z))
    return np.stack([np.stack(row, axis=-1) for row in rows], axis=-2)


def unit_axis(first):
    """Normalize (value, u, v) from the same smooth nonzero field."""
    first = np.asarray(first, dtype=float)
    length = np.linalg.norm(first[:, 0], axis=-1)
    if not np.all(np.isfinite(first)) or np.any(length <= 0.):
        raise ValueError("each input axis field must be finite and nonzero")
    axis = first[:, 0] / length[:, None]
    parallel = np.einsum("ni,ndi->nd", axis, first[:, 1:3])
    derivative = (first[:, 1:3] - parallel[:, :, None] * axis[:, None]) / length[:, None, None]
    return axis, derivative


def axis_numerator(first):
    axis, derivative = unit_axis(first)
    n = len(axis)
    eye = np.broadcast_to(np.eye(3), (n, 3, 3))
    half_turn = 2. * axis[:, :, None] * axis[:, None, :] - eye
    half_turn_d = 2. * (derivative[..., :, None] * axis[:, None, None, :]
                       + axis[:, None, :, None] * derivative[..., None, :])
    coefficients = (eye, 2. * cross_matrix(axis), half_turn)
    differentials = (np.zeros_like(half_turn_d), 2. * cross_matrix(derivative), half_turn_d)
    return coefficients, differentials


def closure_forms(first_axis, second_axis, tangents):
    """Return all M_j, M_j dX and d(M_j dX)(partial_u,partial_v).

    Both axis jets have shape (samples,3,3), with entries (n,n_u,n_v);
    tangents has shape (samples,2,3) and comes from a single immersion X.
    Curls use native chart area. Divide by the round area density when
    applying a continuum round-star bound. A pole needs a regular chart.
    """
    tangents = np.asarray(tangents, dtype=float)
    n = len(tangents)
    expected = (n, 3, 3)
    if np.shape(first_axis) != expected or np.shape(second_axis) != expected or tangents.shape != (n, 2, 3):
        raise ValueError("incompatible Cartesian material jets")
    left, dleft = axis_numerator(first_axis)
    right, dright = axis_numerator(second_axis)
    matrices = np.zeros((5, n, 3, 3))
    derivative = np.zeros((5, n, 2, 3, 3))
    for i in range(3):
        for j in range(3):
            matrices[i+j] += left[i] @ right[j]
            derivative[i+j] += dleft[i] @ right[j][:, None] + left[i][:, None] @ dright[j]
    fields = np.einsum("knab,nib->knia", matrices, tangents)
    curl = (np.einsum("knab,nb->kna", derivative[:, :, 0], tangents[:, 1])
            - np.einsum("knab,nb->kna", derivative[:, :, 1], tangents[:, 0]))
    return matrices, fields, curl


def fit_position(reference_six, scalar_six, fields, left_weight, rcond=None):
    """Project four correction forms onto exact derivatives of one global basis.

    reference_six is (n,6,3), scalar_six is (n,6,k), in the order
    value,u,v,uu,uv,vv. left_weight (n,2,2) applies the same square
    root of the positive quadrature/differential norm to each target.
    Add the actual three reference coordinate functions to the scalar
    space so a truly constant spatial rotation can be represented exactly.
    Return coefficients (4,k+3,3) and observed rank/residual diagnostics.
    """
    reference_six = np.asarray(reference_six, dtype=float)
    scalar_six = np.asarray(scalar_six, dtype=float)
    fields = np.asarray(fields, dtype=float)
    left_weight = np.asarray(left_weight, dtype=float)
    n = len(reference_six)
    if (reference_six.shape != (n, 6, 3) or scalar_six.ndim != 3
            or scalar_six.shape[:2] != (n, 6) or fields.shape != (5, n, 2, 3)
            or left_weight.shape != (n, 2, 2)):
        raise ValueError("incompatible basis, reference or covector weights")
    basis = np.concatenate((scalar_six[:, 1:3], reference_six[:, 1:3]), axis=2)
    targets = fields[1:].copy()
    targets[1] -= 2. * reference_six[:, 1:3]
    targets[3] -= reference_six[:, 1:3]
    design = np.einsum("nij,njk->nik", left_weight, basis).reshape(2*n, -1)
    rhs = np.einsum("nij,lnja->nila", left_weight, targets).reshape(2*n, 12)
    flat, _, rank, sv = np.linalg.lstsq(design, rhs, rcond=rcond)
    error = (design @ flat - rhs).reshape(n, 2, 4, 3)
    norm = np.sqrt(np.einsum("nija,nija->j", error, error))
    co = flat.reshape(basis.shape[2], 4, 3).transpose(1, 0, 2)
    return co, {"rank": int(rank), "columns": int(design.shape[1]),
                "singular_values": sv, "weighted_residuals": norm}


def physical_six(reference_six, scalar_six, coefficients, theta):
    """One true physical spatial six at each material sample for one real time."""
    reference_six = np.asarray(reference_six, dtype=float)
    basis = np.concatenate((np.asarray(scalar_six, dtype=float), reference_six), axis=2)
    co = np.asarray(coefficients, dtype=float)
    if co.shape != (4, basis.shape[2], 3):
        raise ValueError("coefficient count must match the global spatial basis")
    c, s = np.cos(.5 * theta), np.sin(.5 * theta)
    weights = np.array((c**3*s, c*c*s*s, c*s**3, s**4))
    return reference_six + np.einsum("nik,ka->nia", basis, np.einsum("j,jka->ka", weights, co))
