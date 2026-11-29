"""R844. Finite readings of both signed boundary spectra and of one physical position.

The caller supplies one common marked cylinder, with x=0 at the inner rim.
A quadrature is a floating observation. Sobolev tail estimates require true
enclosures of the angular marks, coefficients, capacity and boundary data.
"""
import numpy as np


def normalized_weights(phi, weights=None):
    phi = np.asarray(phi, dtype=float)
    if phi.ndim != 1 or len(phi) < 3 or not np.isfinite(phi).all():
        raise ValueError("expected at least three finite material angles")
    if np.any(np.diff(phi) <= 0) or phi[-1] - phi[0] >= 2 * np.pi:
        raise ValueError("material lattice must be lifted, increasing and half-open")
    if weights is None:
        gaps = np.diff(np.r_[phi, phi[0] + 2 * np.pi])
        if not np.allclose(gaps, 2 * np.pi / len(phi), rtol=1e-11, atol=1e-14):
            raise ValueError("nonuniform material angles require original integral weights")
        weights = np.full(len(phi), 2 * np.pi / len(phi))
    weights = np.asarray(weights, dtype=float)
    if (weights.shape != phi.shape or np.any(weights <= 0) or not np.isfinite(weights).all()
            or not np.isclose(weights.sum(), 2 * np.pi, rtol=1e-11, atol=1e-14)):
        raise ValueError("weights must integrate one material turn")
    return weights / (2 * np.pi)


def marked_coefficients(phi, alpha, alpha_phi, position, order, weights=None,
                        directions=None):
    """A direction is (delta_position, delta_alpha, delta_alpha_phi) at fixed phi."""
    if isinstance(order, (bool, np.bool_)) or not isinstance(order, (int, np.integer)) or order < 1:
        raise ValueError("positive integer order required")
    weights = normalized_weights(phi, weights)
    alpha = np.asarray(alpha, dtype=float)
    speed = np.asarray(alpha_phi, dtype=float)
    p = np.asarray(position, dtype=complex)
    if any(x.shape != weights.shape for x in (alpha, speed, p)):
        raise ValueError("incompatible marked-ring arrays")
    if not all(np.isfinite(x).all() for x in (alpha, speed, p)) or np.min(speed) <= 0:
        raise ValueError("finite orientation-preserving marked-circle data required")
    n = np.arange(-order, order + 1)
    transform = np.exp(-1j * n[:, None] * alpha) * weights
    result = dict(n=n, coefficient=transform @ (p * speed),
                  marked_mass=float(weights @ speed), minimum_speed=float(speed.min()))
    if directions is not None:
        dp, da, ds = map(np.asarray, directions)
        if dp.ndim == 1:
            dp, da, ds = (x[None, :] for x in (dp, da, ds))
        if dp.ndim != 2 or da.shape != dp.shape or ds.shape != dp.shape or dp.shape[1] != len(p):
            raise ValueError("direction-by-material-angle arrays required")
        if any(not np.isfinite(x).all() for x in (dp, da, ds)):
            raise ValueError("non-finite boundary direction")
        direct = (dp * speed + p * ds) @ transform.T
        phase = (p * speed * da) @ transform.T
        result["direction"] = direct - 1j * n[None, :] * phase
    return result


def frequency_factors(length, count):
    if not np.isfinite(length) or length <= 0 or count <= 0:
        raise ValueError("positive capacity width and frequency count required")
    k = np.arange(1, count + 1, dtype=float)
    decay = np.exp(-k * length)
    denominator = -np.expm1(-2 * k * length)
    weight = 2 * np.pi * k / denominator
    return k, decay, denominator, weight


def boundary_rows(length, inner, outer, directions=None):
    """Return signed complex residuals. Real and imaginary parts are separate rows."""
    inner, outer = np.asarray(inner, complex), np.asarray(outer, complex)
    if inner.shape != outer.shape or inner.ndim != 1 or len(inner) % 2 != 1:
        raise ValueError("inner/outer coefficients must be [-N,...,0,...,N]")
    if not np.isfinite(inner).all() or not np.isfinite(outer).all():
        raise ValueError("non-finite boundary coefficient")
    order = len(inner) // 2
    k, q, den, w = frequency_factors(length, order)
    ip, op = inner[order + 1:], outer[order + 1:]
    im, om = inner[order - 1::-1], outer[order - 1::-1]
    zero_factor, factor = np.sqrt(np.pi / length), np.sqrt(w)
    zero = (outer[order] - inner[order]) * zero_factor
    plus = factor * (ip - q * op)
    minus = factor * (om - q * im)
    rows = np.r_[zero, plus, minus]
    value = dict(residual=rows, finite_sum=float(np.vdot(rows, rows).real),
                 positive=plus, negative=minus)
    if directions is not None:
        dl, di, do = directions
        di, do = np.atleast_2d(di), np.atleast_2d(do)
        dl = np.atleast_1d(dl).reshape(-1, 1)
        if di.shape != do.shape or di.shape != (len(dl), len(inner)):
            raise ValueError("incompatible derivative block")
        dq = -k * q * dl
        df_over_f = q * dq / den
        dzero = zero_factor * (do[:, order] - di[:, order]) - dl[:, 0] * zero / (2 * length)
        dplus = factor * (di[:, order + 1:] - q * do[:, order + 1:] - dq * op) + df_over_f * plus
        dminus = factor * (do[:, order - 1::-1] - q * di[:, order - 1::-1] - dq * im) + df_over_f * minus
        value["direction"] = np.column_stack((dzero, dplus, dminus))
    return value


def pose_statistics(length, inner, outer):
    """Truncated, true-angle pose formula. A fixed yaw is always left to the caller."""
    inner, outer = np.asarray(inner, complex), np.asarray(outer, complex)
    boundary_rows(length, inner, outer)
    order = len(inner) // 2
    _, q, _, w = frequency_factors(length, order)
    cross = np.sum(w * q * (inner[order + 1:] * outer[order + 1:].conj()
                           + inner[order - 1::-1] * outer[order - 1::-1].conj()))
    yaw = None if abs(cross) == 0 else -float(np.angle(cross))
    return dict(relative_translation_at_fixed_yaw_zero=outer[order] - inner[order],
                cross=cross, free_yaw=yaw,
                relative_translation_at_free_yaw=(None if yaw is None else
                    outer[order] - np.exp(1j * yaw) * inner[order]))


def literal_quadrature_pose(length, inner, outer, inner_constant, fixed_yaw=0.):
    """Exact least-squares elimination in the displayed finite residual.

    Supply the coefficients of the actual quadrature applied to the constant
    function one on the inner circle, including its nonzero alias modes.
    """
    i, o, one = (np.asarray(x, complex) for x in (inner, outer, inner_constant))
    if one.shape != i.shape:
        raise ValueError("the constant row must use the same order as the true inner rim")
    zero = np.zeros_like(i)
    v = boundary_rows(length, zero, o)["residual"]
    a = boundary_rows(length, i, zero)["residual"]
    b = boundary_rows(length, one, zero)["residual"]
    norm = np.vdot(b, b).real
    if not np.isfinite(norm) or norm <= 0:
        raise ValueError("relative translation does not have a positive finite column")
    project = lambda row: row - b * (np.vdot(b, row) / norm)
    cross = np.vdot(project(v), project(a))
    def read(angle):
        u = np.exp(1j * angle)
        c = -np.vdot(b, v + u * a) / norm
        rows = v + u * a + c * b
        return dict(angle=angle, center=c, rows=rows, cost=float(np.vdot(rows, rows).real))
    chosen = None if abs(cross) == 0 else float(np.angle(-np.conj(cross)))
    return dict(fixed_world_yaw=read(fixed_yaw), free_world_yaw=None if chosen is None else read(chosen),
                translation_column=b)


def tail_formula(width_lower, retained, exponent, seminorm_upper):
    """Mathematical tail formula evaluated in ordinary floating arithmetic."""
    if not all(np.isfinite(x) for x in (width_lower, exponent, seminorm_upper)):
        raise ValueError("finite positive-width Sobolev data required")
    if (width_lower <= 0 or exponent <= 0.5 or seminorm_upper < 0 or retained < 0
            or int(retained) != retained):
        raise ValueError("invalid Sobolev tail data")
    k = int(retained) + 1
    return 2 * np.pi * seminorm_upper * k ** (1 - 2 * exponent) / np.tanh(k * width_lower)


def cylinder_jet(length, inner, outer, x, alpha):
    """Horizontal H,Hx,Halpha,Hxx,Hxalpha,Halphaalpha from one finite field."""
    inner, outer = np.asarray(inner, complex), np.asarray(outer, complex)
    boundary_rows(length, inner, outer)
    x, alpha = np.broadcast_arrays(np.asarray(x, float), np.asarray(alpha, float))
    if np.any(~np.isfinite(x)) or np.any(~np.isfinite(alpha)) or np.any((x < 0) | (x > length)):
        raise ValueError("point lies outside the specified closed capacity cylinder")
    order = len(inner) // 2
    arc = (outer[order] - inner[order]) / length
    ans = [np.array(inner[order] + x * arc, dtype=complex),
           np.full(x.shape, arc, complex)] + [np.zeros(x.shape, complex) for _ in range(4)]
    for k in range(1, order + 1):
        den = -np.expm1(-2 * k * length)
        def sinh_ratio(t):
            pos = np.exp(k * (t - length))
            return pos * (-np.expm1(-2 * k * t)) / den, k * pos * (1 + np.exp(-2 * k * t)) / den
        si, di = sinh_ratio(length - x)
        so, do = sinh_ratio(x)
        for n in (k, -k):
            e = np.exp(1j * n * alpha)
            i, o = inner[order + n], outer[order + n]
            y = e * (si * i + so * o)
            yx = e * (-di * i + do * o)
            ans[0] += y
            ans[1] += yx
            ans[2] += 1j * n * y
            ans[3] += n * n * y
            ans[4] += 1j * n * yx
            ans[5] -= n * n * y
    return tuple(ans)


def material_position(length, inner, outer, coord_x, coord_alpha, height):
    """All inputs and outputs in (value,r,phi,rr,rphi,phiphi), unscaled derivatives."""
    x, xr, xp, xrr, xrp, xpp = coord_x
    a, ar, ap, arr, arp, app = coord_alpha
    h, hx, ha, hxx, hxa, haa = cylinder_jet(length, inner, outer, x, a)
    def second(xi, ai, xj, aj, xij, aij):
        return hxx * xi * xj + hxa * (xi * aj + ai * xj) + haa * ai * aj + hx * xij + ha * aij
    horizontal = (h, hx*xr+ha*ar, hx*xp+ha*ap, second(xr, ar, xr, ar, xrr, arr),
                  second(xr, ar, xp, ap, xrp, arp), second(xp, ap, xp, ap, xpp, app))
    if len(height) != 6:
        raise ValueError("six unscaled actual height jets required")
    return tuple(np.stack(np.broadcast_arrays(y.real, y.imag, z), axis=-1)
                 for y, z in zip(horizontal, height))


def physical_readings(position, target_metric, inner_axis, outer_axis=(0., 0., 1.)):
    """Sampled three-Gram operator norm, two curvatures and both true projections."""
    _, fr, fp, frr, frp, fpp = position
    dot = lambda x, y: np.sum(x * y, axis=-1)
    def form(a, b, c):
        return np.stack((np.stack((a, b), -1), np.stack((b, c), -1)), -2)
    actual = form(dot(fr, fr), dot(fr, fp), dot(fp, fp))
    g = np.broadcast_to(np.asarray(target_metric), actual.shape)
    if not np.isfinite(g).all() or not np.allclose(g, g.swapaxes(-1, -2), rtol=1e-14, atol=0):
        raise ValueError("actual symmetric target metric required")
    def whiten(frame, matrix):
        chol = np.linalg.cholesky(frame)
        first = np.linalg.solve(chol, matrix)
        both = np.linalg.solve(chol, first.swapaxes(-1, -2)).swapaxes(-1, -2)
        return (both + both.swapaxes(-1, -2)) / 2
    error = np.linalg.eigvalsh(whiten(g, actual - g))
    cross = np.cross(fr, fp)
    size = np.linalg.norm(cross, axis=-1)
    if np.any(size <= 0) or not np.isfinite(size).all():
        raise ValueError("physical surface has a singular sampled jet")
    normal = cross / size[..., None]
    second = form(dot(normal, frr), dot(normal, frp), dot(normal, fpp))
    principal = np.linalg.eigvalsh(whiten(actual, second))
    axes = [np.asarray(v, float) for v in (outer_axis, inner_axis)]
    if any(v.shape != (3,) or not np.isclose(np.linalg.norm(v), 1., rtol=1e-12, atol=1e-14)
           for v in axes):
        raise ValueError("two actual unit cap axes required")
    return dict(gram=actual, target=g, normalized_eigenvalues=error,
                eta_sampled=np.max(abs(error), axis=-1), principal_curvatures=principal,
                outer_projection=dot(normal, axes[0]), inner_projection=dot(normal, axes[1]))
