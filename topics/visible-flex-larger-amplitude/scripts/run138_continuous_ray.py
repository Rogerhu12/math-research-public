"""Continuous signed real line search for the two actual full-grid Gram peaks.

A signed Rayleigh polynomial at any one marked point bounds the entire
objective from below for every real step. The upper bound always comes from
the whole original grid. Bounds in the returned record use floating arithmetic.
"""
import math
import numpy as np


def section(q, side):
    angle = 0.5 * np.arctan2(2*q[..., 1], q[..., 0]-q[..., 2])
    angle = angle + np.where(np.asarray(side) > 0, 0.0, np.pi/2)
    return np.cos(angle), np.sin(angle)


def contract(q, c, s):
    return q[..., 0]*c*c + 2*q[..., 1]*c*s + q[..., 2]*s*s


def grid_ceiling(index, bounds, peaks):
    return peaks[0] if index < bounds[1] else max(peaks)


def signed_peaks(q, bounds, old):
    """Exact two-eigenvalue search on every node of every original grid."""
    rows = []
    for group, (lo, hi) in enumerate(zip(bounds[:-1], bounds[1:])):
        part = q[lo:hi]
        m = .5*(part[:, 0]+part[:, 2])
        h = np.hypot(.5*(part[:, 0]-part[:, 2]), part[:, 1])
        cap = old[0] if group == 0 else max(old)
        for side in (1, -1):
            wall = side*m + h
            rel = int(np.argmax(wall))
            index = int(lo) + rel
            c, s = section(part[rel], side)
            rows.append((float(wall[rel]/cap), index, side, float(c), float(s)))
    return sorted(rows, key=lambda r: -r[0])


def crossing(a, b, c):
    """All real roots, with stable quadratic and linear branches."""
    if a == 0.0:
        return () if b == 0.0 else (-c/b,)
    disc = b*b - 4*a*c
    if disc < 0.0:
        if disc < -16*np.finfo(float).eps*(b*b + abs(4*a*c)):
            return ()
        disc = 0.0
    v = -.5*(b+math.copysign(math.sqrt(disc), b))
    if v == 0.0:
        return (-b/(2*a),)
    return v/a, c/v


def envelope_minimum(polynomials, left, right):
    """The minimum of a finite upper envelope on a closed interval.

    Between successive crossings the active polynomial is fixed. The only
    remaining interior possibility is its vertex. Constants are covered
    by endpoints of the pieces.
    """
    polys = np.asarray(list(polynomials.values()), dtype=float)
    candidates = [left, right, 0.0]
    for i, (c, b, a) in enumerate(polys):
        if a != 0.0:
            v = -b/(2*a)
            if left <= v <= right:
                candidates.append(v)
        for cc, bb, aa in polys[:i]:
            for v in crossing(a-aa, b-bb, c-cc):
                if left <= v <= right:
                    candidates.append(v)
    candidates = np.unique(candidates)
    best = (float("inf"), 0., 0.)
    for lo in range(0, len(candidates), 1024):
        x = candidates[lo:lo+1024]
        y = np.max(polys[:, 0, None] +
                   x*(polys[:, 1, None]+x*polys[:, 2, None]), axis=0)
        k = int(np.argmin(y))
        record = (float(y[k]), abs(float(x[k])), float(x[k]))
        if record < best:
            best = record
    return best[0], best[2]


def search(D, q, j, h, old, rounds, emit, label):
    source = {}
    actual = {}
    lower = None
    def cut(i, sg, c, s):
        cap = grid_ceiling(i, D.bounds, old)
        key = (i, sg, float(c*c).hex(), float(c*s).hex())
        source[key] = tuple(float(sg*contract(v[i], c, s)/cap) for v in (q,j,h))
        return source[key]
    def evaluate(x):
        # D.scores is also used on the saved child after full whole-geometry.
        x = float(x)
        if x in actual:
            return actual[x]
        field = q+x*(j+x*h)
        rows = signed_peaks(field, D.bounds, old)
        for _, i, sg, c, s in rows:
            cut(i, sg, c, s)
        peaks, sites = D.scores(field)
        val = max(peaks[0]/old[0], max(peaks)/max(old))
        actual[x] = (float(val), peaks, sites, rows[0][1:3])
        return actual[x]
    baseline = evaluate(0.)[0]
    # One positive Rayleigh coefficient of the true increment restricts ALL
    # possible improving real steps, including ones outside the unit interval.
    hm = .5*(h[:, 0]+h[:, 2]) + np.hypot(.5*(h[:, 0]-h[:, 2]), h[:, 1])
    i = int(np.argmax(hm))
    if hm[i] <= 0.0:
        emit("Run138-null-grid-direction", direction=label)
        return []
    c, s = section(h[i], 1)
    offset, slope, curvature = cut(i, 1, c, s)
    if not curvature > 0.0:
        raise ArithmeticError("The selected nonzero positive Gram curvature vanished")
    # Upper bound for |x| from curvature*x^2-|slope|*|x|+offset <= baseline.
    radius = (abs(slope)+math.sqrt(slope*slope +
              4*curvature*(abs(offset)+baseline)))/(2*curvature)
    radius = float(np.nextafter(radius, np.inf))
    if not np.isfinite(radius):
        raise ArithmeticError("Nonfinite whole-line enclosing interval")
    gap = None
    reason = "exchange-budget"
    for turn in range(rounds):
        lower, x = envelope_minimum(source, -radius, radius)
        was_known = x in actual
        measured = evaluate(x)
        upper = min(v[0] for v in actual.values())
        gap = upper-lower
        if gap < -2e-9*max(1.,abs(lower)):
            raise ArithmeticError("Floating envelope lower bound exceeds measured upper")
        if gap <= 2e-9:
            reason = "floating-bound-gap"; break
        if was_known:
            reason = "repeated-floating-separator"; break
    # In case a best whole-Gram step fails full spatial certification, measure
    # additional true points on its sign of the improving component. They
    # do not replace the all-real cutting search or its reported bounds.
    champion = min(actual, key=lambda x: (actual[x][0], abs(x)))
    if champion and actual[champion][0] < 1.0-1e-8:
        for divisor in (2.,4.,8.,16.):
            evaluate(champion/divisor)
    traced = []
    for x, (objective, peaks, sites, witness) in actual.items():
        traced.append(dict(alpha=x, normalized_peak=objective, group_peaks=peaks,
                           controlling_original_index=witness[0], sign=witness[1]))
    emit("Run138-continuous-all-real-nonlinear-Rayleigh-exchange", direction=label,
         finite_grid_parent_peaks=old, enclosing_radius=radius, accepted_search_domain="all real slopes",
         iterations=turn+1, model_signed_quadratics=len(source), stopping=reason,
         floating_lower=lower, measured_upper=min(v[0] for v in actual.values()),
         evaluations=traced, scope="finite original Cartesian node sets, floating bounds")
    options = [(max(v[1]),v[1][0],float(x),v[1],v[2]) for x,v in actual.items()
               if x != 0 and v[0] < 1.-1e-8]
    return sorted(options, key=lambda z:(max(z[0]/max(old),z[1]/old[0]),abs(z[2])))
