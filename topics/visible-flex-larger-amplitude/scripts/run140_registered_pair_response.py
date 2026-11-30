"""Six physical, unwhitened tangent covectors at the two registered R1122 events."""
from fractions import Fraction
from types import SimpleNamespace
import numpy as np

T = Fraction(214506763968220055360839843288449, 10384593717069655257060992658440192)
TANGENT = Fraction(175083, 1048576)
INDICES = np.array([151, 331], dtype=int)
EPSILON = 1e-6


def tangent_rows(F, W, modes):
    material_t = np.full(2, float(T))
    material_q = (INDICES + .5) * np.pi / (3 * 1024)
    raw_t, phase, J = F.coords(material_t, material_q)
    radial_weight = float(TANGENT) * J[:, 0] + J[:, 2]
    angular_weight = float(TANGENT) * J[:, 1] + J[:, 3]
    physical_r, physical_q = F.original_jets(raw_t, phase)
    at_origin = radial_weight[:, None] * physical_r + angular_weight[:, None] * physical_q
    active = (raw_t >= 0) & (raw_t <= F.cap)
    s = np.clip(raw_t / F.cap, 0, 1)
    rad = F.br.radial(s, F.nw, 0)
    dr = F.br.radial(s, F.nw, 1) / (F.L * F.cap)
    val = F.br.angular(F.desc, phase, 0)
    der = F.br.angular(F.desc, phase, 1)
    rows = (np.einsum("p,pi,pcj->pcij", active * radial_weight, dr, val)
            + np.einsum("p,pi,pcj->pcij", active * angular_weight, rad, der))
    # F.original_jets retains the full coarse/fine origin tensors. D reflects
    # the latest accepted position, so add the *entire* actual coefficient delta.
    actual = at_origin + np.einsum("pcij,ij->pc", rows, W - F.W)
    columns = np.flatnonzero(np.asarray(F.desc, dtype=int)[:, 1] <= 3 * modes)
    return actual, rows.reshape(6, *F.W.shape)[:, :, columns], columns, {
        "normalized_radial_exact": str(T), "angles": ["303*pi/6144", "663*pi/6144"],
        "literal_material_tangent": [str(TANGENT), "1"],
        "actual_normalized_material_coordinates": [material_t.tolist(), material_q.tolist()],
        "actual_physical_chart_coordinates": [raw_t.tolist(), phase.tolist()],
        "unwhitened_map_jacobian": J.tolist(), "radial_weight": radial_weight.tolist(),
        "angular_weight": angular_weight.tolist(),
    }


def physical_riesz(F, columns, kernel, smoothing):
    local = SimpleNamespace(nw=F.nw, W=F.W[:, columns], br=F.br,
                            desc=[F.desc[int(i)] for i in columns], L=F.L, cap=F.cap)
    return kernel.RadialRiesz(local, smoothing)


def symmetric(A):
    return .5 * (A + A.T)


def positive_modes(G):
    eig, U = np.linalg.eigh(symmetric(G))
    scale = float(np.max(np.abs(eig), initial=0))
    tol = 128 * np.finfo(float).eps * max(1, len(eig)) * scale
    return eig, U, eig > tol, tol


def six_dimensional(rows, representatives, point, epsilon=EPSILON):
    """An S-orthonormal basis of this actual Riesz span and its physical pair operator."""
    G = symmetric(rows.reshape(6, -1) @ representatives.reshape(6, -1).T)
    eig, U, used, tol = positive_modes(G)
    weights = np.repeat([1 - epsilon, -1 - epsilon], 3)
    v = point.ravel()
    constant = float(v @ (weights * v))
    if np.any(used):
        keep = eig[used]
        Y = U[:, used] * np.sqrt(keep)
        span = np.einsum("ja,jxy->axy", U[:, used] / np.sqrt(keep), representatives)
        linear = 2 * Y.T @ (weights * v)
        quadratic = symmetric(Y.T @ (weights[:, None] * Y))
        vals = np.linalg.eigvalsh(quadratic)
    else:
        span = np.empty((0, *rows.shape[1:]))
        linear = np.empty(0)
        quadratic = np.empty((0, 0))
        vals = np.empty(0)
    mu = max(0., -float(vals.min(initial=0.)))
    Lstar = float(np.linalg.norm(linear))
    floor = 0.
    if constant > 0:
        denom = Lstar + np.hypot(Lstar, 2*np.sqrt(mu * constant))
        floor = float(2 * constant / denom) if denom > 0 else None
    return span, linear, quadratic, {
        "six_by_six": G.tolist(), "six_eigenvalues": eig.tolist(), "support_tolerance": tol,
        "support_dimension": int(used.sum()), "quadratic_eigenvalues_on_support": vals.tolist(),
        "dual_linear_norm": Lstar, "maximum_negative_curvature": mu,
        "old_squared_lengths": np.einsum("pi,pi->p", point, point).tolist(),
        "old_physical_tangents": point.tolist(), "actual_signed_contrast": constant,
        "necessary_norm_from_computed_contrast": floor,
        "arithmetic": "floating-point measurements on this actual marked field and indicated free subspace",
    }


def project_rows(riesz, pair_rows, pair_reps, walls):
    """Project actual dual pair rows away from the observed active first derivatives."""
    if len(walls) == 0:
        return pair_reps, {"positive_wall_directions": 0, "constraint_rows": 0}
    A = walls.reshape(len(walls), -1)
    AR = riesz.inverse_rows(walls).reshape(len(walls), -1)
    G = symmetric(A @ AR.T)
    norms = np.sqrt(np.maximum(0, np.diag(G)))
    nonzero = norms > 0
    if not np.any(nonzero):
        return pair_reps, {"positive_wall_directions": 0, "constraint_rows": len(walls)}
    A = A[nonzero] / norms[nonzero, None]
    AR = AR[nonzero] / norms[nonzero, None]
    eig, U, used, tol = positive_modes(A @ AR.T)
    pair_flat = pair_reps.reshape(6, -1)
    K = A @ pair_flat.T
    beta = U[:, used] @ ((U[:, used].T @ K) / eig[used, None])
    projected = pair_flat - beta.T @ AR
    return projected.reshape(pair_rows.shape), {
        "constraint_rows": len(walls), "positive_wall_directions": int(used.sum()),
        "correlation_eigenvalues": eig.tolist(), "constraint_tolerance": tol,
        "maximum_residual_normalized_first_derivative": float(np.max(np.abs(A @ projected.T))),
    }


def pack(F, columns, restricted):
    out = np.zeros_like(F.W)
    out[:, columns] = restricted
    amount = float(np.max(np.abs(out), initial=0.))
    return None if amount == 0 else (2e-4 / amount) * out
