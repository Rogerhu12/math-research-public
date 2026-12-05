"""Eliminate body-frame translations at one true material latitude.

The first axis labels members of a motion. Each member supplies the same
material angles and a zero-mean body velocity W=Q_s+omega cross Q. The
reductions are finite weighted floating-point diagnostics. A stationwise
velocity must also have a smooth continuation and meet the spatial end poses.
"""

import numpy as np


def _angular_data(e, w, weights):
    e = np.asarray(e, dtype=float)
    w = np.asarray(w, dtype=float)
    if e.ndim != 3 or e.shape != w.shape or e.shape[2] != 3:
        raise ValueError("e and W must have shape (members, angles, 3)")
    if not e.shape[0] or e.shape[1] < 2:
        raise ValueError("supply at least one member and two material angles")
    if not np.isfinite(e).all() or not np.isfinite(w).all():
        raise ValueError("nonfinite angular data")
    if weights is None:
        weights = np.ones(e.shape[1])
    weights = np.asarray(weights, dtype=float)
    if weights.shape != (e.shape[1],) or not np.isfinite(weights).all() or min(weights) <= 0:
        raise ValueError("all angles need positive finite weights")
    return e, w, weights / weights.sum()


def _inverse_and_kernel(matrix, cutoff):
    if not len(matrix):
        return np.zeros((3, 0)), np.eye(3), np.zeros(3)
    # Every nonempty matrix here is tall, with three columns.
    u, s, vh = np.linalg.svd(matrix, full_matrices=False)
    rank = int(np.count_nonzero(s > cutoff))
    inverse = (vh[:rank].T / s[:rank]) @ u[:, :rank].T
    return inverse, vh[rank:].T.copy(), s


def reduce_centers(e, w, weights=None, rank_tolerance=2e-12):
    """Return affine and quadratic constraints on the first center velocity.

    In reduced coordinates y, p0=origin+basis@y. For each subsequent member,
    [1,y] @ quadrics[t-1] @ [1,y] must be zero at full rank and nonpositive
    at lower rank. The residual of the preceding linear equations is reported
    independently. The numerical rank tolerance is absolute relative to the
    original operator, including for the projected stack after cancellation.
    """
    e, w, weights = _angular_data(e, w, weights)
    if not np.isfinite(rank_tolerance) or rank_tolerance <= 0:
        raise ValueError("rank tolerance must be positive and finite")
    root = np.sqrt(weights)
    row_weights = np.tile(root, 2)
    matrices = np.concatenate((e, 2 * w), axis=1) * row_weights[None, :, None]
    speed = np.einsum("tij,tij->ti", w, w)
    mean_speed = speed @ weights
    mixed = np.einsum("tij,tij->ti", e, w)
    centered = speed - mean_speed[:, None]
    data = np.concatenate((mixed[0] - mixed, centered[0] - centered), axis=1)
    data *= row_weights
    affine = []
    offsets = []
    kernels = []
    singular_values = []
    left, right = [], []
    reference_scale = max(1., np.linalg.norm(matrices[0]))
    for matrix, rhs in zip(matrices[1:], data[1:]):
        scale = max(1., np.linalg.norm(matrix))
        inverse, kernel, singular = _inverse_and_kernel(matrix, rank_tolerance * scale)
        j = inverse @ matrices[0]
        h = inverse @ rhs
        affine.append(j)
        offsets.append(h)
        kernels.append(kernel)
        singular_values.append(singular)
        left.append(matrices[0] - matrix @ j)
        right.append(matrix @ h - rhs)
    stack = np.concatenate(left) if left else np.empty((0, 3))
    target = np.concatenate(right) if right else np.empty(0)
    cutoff = rank_tolerance * reference_scale * np.sqrt(max(1, len(left)))
    inverse, basis, projected_singular = _inverse_and_kernel(stack, cutoff)
    origin = inverse @ target
    parent = np.column_stack((origin, basis))
    quadrics = []
    for t, (j, h) in enumerate(zip(affine, offsets), 1):
        child = j @ parent
        child[:, 0] += h
        quad = child.T @ child - parent.T @ parent
        quad[0, 0] += mean_speed[t] - mean_speed[0]
        quadrics.append(quad)
    return dict(origin=origin, basis=basis, quadrics=quadrics,
                equality=np.array([k.shape[1] == 0 for k in kernels], dtype=bool),
                linear_matrix=stack, linear_target=target,
                linear_residual=stack @ origin - target,
                projected_singular_values=projected_singular,
                member_singular_values=singular_values, projected_cutoff=cutoff,
                affine=affine, offsets=offsets, kernels=kernels, D=mean_speed,
                e=e, w=w, weights=weights,
                tangent_unit_error=np.max(np.abs(np.linalg.norm(e, axis=2)-1)),
                tangent_mean=np.einsum("i,tij->tj", weights, e),
                velocity_mean=np.einsum("i,tij->tj", weights, w))


def recover_centers(reduction, coordinate=None, preferred=None):
    """Recover all actual centers at the requested point of the affine set.

    A lower-rank null component points toward the preferred velocity of that
    member if provided. All true mixed and radial entries are recomputed,
    including when the candidate violates an equality or inequality.
    """
    q = reduction
    basis = q["basis"]
    if coordinate is None:
        coordinate = np.zeros(basis.shape[1])
    coordinate = np.asarray(coordinate, dtype=float)
    if coordinate.shape != (basis.shape[1],):
        raise ValueError("coordinate dimension must equal the projected nullity")
    p0 = q["origin"] + basis @ coordinate
    p = np.empty((len(q["D"]), 3))
    p[0] = p0
    if preferred is not None:
        preferred = np.asarray(preferred, dtype=float)
        if preferred.shape != p.shape:
            raise ValueError("preferred velocities must have shape (members, 3)")
    norm_defects = []
    for t, (j, h, kernel) in enumerate(zip(q["affine"], q["offsets"], q["kernels"]), 1):
        p[t] = j @ p0 + h
        excess = q["D"][t] + p[t] @ p[t] - q["D"][0] - p0 @ p0
        norm_defects.append(excess)
        if kernel.shape[1] and excess < 0:
            direction = kernel[:, 0]
            if preferred is not None:
                vector = kernel @ (kernel.T @ preferred[t])
                norm = np.linalg.norm(vector)
                if norm > 0:
                    direction = vector / norm
            p[t] += np.sqrt(-excess) * direction
    velocity = q["w"] + p[:, None, :]
    S = np.einsum("tij,tij->ti", q["e"], velocity)
    G = np.einsum("tij,tij->ti", velocity, velocity)
    return dict(p=p, S=S, G=G, transverse_squared=G-S*S,
                mixed_difference=S-S[0], radial_difference=G-G[0],
                affine_residual=q["linear_matrix"] @ p0-q["linear_target"],
                minimum_norm_excess=np.asarray(norm_defects))
