"""A proposal in the saved allowed coordinates. This module does not select iterates.

An unchanged 2bc direction is the input. Its shift is not a shift of the
rescaled vector. The radius is the original coupled 652-coordinate radius.
Only a future, as yet uncommitted search can use this proposal; the calling
solver must still use full original pose, feasibility and paired-work tests.
"""
from hashlib import sha256
import math

import numpy as np

SCHEMA = 'q151-H080-sync657-same-shifted-ray-proposal-v1'
DIRECTION = ['scripts/contact_phase_fine_trust_4f20805d.py',
             '2bc104bf1ad538264fac8eb68cf0803c2d363c541fc61e753a72257dca464a6a']


def raw(v):
    return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


def finite(x):
    return float(x) if np.isfinite(x) else None


def proposal(H, g, delta, shift, radius):
    """Return a possible longer step on the same descent ray, and its algebra.

    No clipping of individual coordinates, projection, new solve, trial
    construction, acceptance, model update or change of the nominal radius.
    An unusable extrapolation leaves the original step untouched.
    """
    if (H.shape != (652, 652) or g.shape != (652,) or delta.shape != (652,)
            or any(a.dtype != np.float64 or not np.isfinite(a).all() for a in (H, g, delta))
            or not math.isfinite(shift) or shift < 0
            or not math.isfinite(radius) or radius <= 0):
        raise ValueError('Expected the complete original coupled proposal')
    n = float(np.linalg.norm(delta))
    slope = float(delta @ g)
    curvature = float(delta @ (H @ delta))
    if not (math.isfinite(n) and n > 0 and math.isfinite(slope) and slope < 0):
        raise ValueError('No finite original descent step')
    row = dict(schema=SCHEMA, original_direction=DIRECTION, matrix=raw(H), gradient=raw(g),
               original_delta=raw(delta), original_shift=float(shift), radius=float(radius),
               original_norm=n, original_slope_Nmm=slope, original_curvature_Nmm=finite(curvature),
               length_cap=None, convex_ray_minimum=None, extrapolated=False, multiplier=1.,
               inverse_multiplier=1., candidate=raw(delta), norm=n, slope_Nmm=slope,
               curvature_Nmm=finite(curvature), actual_work_Nmm=None, accepted=None)

    def unchanged(reason):
        row['selection'] = reason
        return delta.copy(), row

    if not math.isfinite(curvature):
        return unchanged('Original curvature unavailable')
    if n >= radius:
        return unchanged('No radial slack')
    cap = float(radius) / n
    row['length_cap'] = finite(cap)
    if curvature > 0:
        optimal = -slope / curvature
        row['convex_ray_minimum'] = finite(optimal)
        cap = min(cap, optimal)
    if not math.isfinite(cap) or cap <= 1.:
        return unchanged('No finite model extension')
    # Aim at the same radius. Round inward when the norm reduction lands over it.
    scale = cap
    for _ in range(8):
        trial = scale * delta
        size = float(np.linalg.norm(trial))
        if size <= radius:
            break
        scale = math.nextafter(scale, 1.)
    else:
        return unchanged('Candidate norm exceeds radius after rounding')
    if scale <= 1. or not n < size <= radius:
        return unchanged('No longer representable step')
    sl = float(trial @ g)
    cv = float(trial @ (H @ trial))
    before = -(slope + .5 * curvature)
    after = -(sl + .5 * cv)
    if not (math.isfinite(sl) and sl < 0 and math.isfinite(cv)
            and math.isfinite(before) and math.isfinite(after) and after > max(0., before)):
        return unchanged('Rounded proposal did not improve the unshifted model')
    row.update(selection='Same-ray minimum or original radius', extrapolated=True,
               multiplier=scale, inverse_multiplier=1. / scale, candidate=raw(trial),
               norm=size, slope_Nmm=sl, curvature_Nmm=cv)
    return trial, row
