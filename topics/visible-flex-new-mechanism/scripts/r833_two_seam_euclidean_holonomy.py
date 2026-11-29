"""R833. Read the two complete marked boundary circles of one actual positive bridge.

Both input bridge anchors and the measured deck transformation belong to ONE
development. Circle dictionaries contain r,q,h_phi,h_phiphi,p_bridge,p_cap,
cap_xy,cap_xy_phi,bridge_xy0,bridge_xy_phi0. Coordinates use increasing
material angle. The finite Fourier observations retain actual discrepancies.
"""
import numpy as np


def _real(value, shape, name):
    a = np.asarray(value, dtype=float)
    if a.shape != shape or not np.isfinite(a).all():
        raise ValueError("invalid finite input " + name)
    return a


def _xy(value, shape, name):
    a = _real(value, (*shape, 2), name)
    return a[..., 0] + 1j * a[..., 1]


def _integral(v):
    return 2.0 * np.pi * np.mean(v, axis=0)


def _primitive(v):
    n = len(v)
    phi = 2 * np.pi * np.arange(n) / n
    k = np.fft.fftfreq(n, d=1.0 / n)
    z = np.fft.fft(v)
    z[0] = 0
    z[1:] /= 1j * k[1:]
    osc = np.fft.ifft(z).real
    return osc - osc[0] + phi * np.mean(v)


def read_circle(c):
    n = len(c["p_cap"])
    if n < 5:
        raise ValueError("a complete marked circle is required")
    r = float(_real(c["r"], (), "material radius"))
    q = float(_real(c["q"], (), "radial metric"))
    if min(r, q) <= 0:
        raise ValueError("nonpositive material radius or radial metric")
    t = _real(c["h_phi"], (n,), "common height phi derivative") / r
    z = _real(c["h_phiphi"], (n,), "common height phiphi derivative") / r
    h = 1.0 - t * t
    pc = _real(c["p_cap"], (n,), "cap radial derivative")
    pb = _real(c["p_bridge"], (n,), "bridge radial derivative")
    rc, rb = q * h - pc * pc, q * h - pb * pb
    v = np.minimum(pc, pb) + q * z
    if min(np.min(h), np.min(rc), np.min(rb), np.min(v)) <= 0:
        raise ValueError("actual common marked height leaves the positive seam chart")
    sc, sb = np.sqrt(rc), np.sqrt(rb)
    cap_k = (1 + pc * z / h) / sc
    br_k = (1 + pb * z / h) / sb
    # Rationalized secant at fixed tangential height data; also valid at pb=pc.
    sec = (z / h) / sb + (1 + pc * z / h) * (pb + pc) / (sb * sc * (sb + sc))
    m = (pb - pc) * sec
    A = _primitive(m)
    xy = _xy(c["cap_xy"], (n,), "original cap horizontal positions")
    dx = _xy(c["cap_xy_phi"], (n,), "original cap horizontal tangents")
    origin = complex(_xy(c["bridge_xy0"], (), "same-bridge basepoint"))
    tangent = complex(_xy(c["bridge_xy_phi0"], (), "same-bridge tangent"))
    if min(np.min(abs(dx)), abs(tangent)) <= 0:
        raise ValueError("singular actual immersion at a seam")
    rotation = (tangent / abs(tangent)) * np.conj(dx[0] / abs(dx[0]))
    shift = origin - rotation * xy[0]
    U, Up = rotation * xy + shift, rotation * dx
    turn = np.exp(1j * A)
    V = U * turn
    delta = float(_integral(m))
    translation = -1j * _integral(V * m)
    # Use the independent actual marked cap derivative here, not the weights
    # employed in the algebraic holonomy moment.
    delta_x = _integral((turn - 1) * Up)
    translation_direct = delta_x - np.expm1(1j * delta) * origin
    phi = 2 * np.pi * np.arange(n) / n
    basis = np.column_stack((np.ones(n), np.cos(phi), np.sin(phi)))
    weights = np.column_stack((np.ones(n), V.real, V.imag))
    co = np.fft.rfft(m) / n
    low = np.array((co[0].real, 2 * co[1].real, -2 * co[1].imag))
    return {"m": m, "m_direct": br_k - cap_k, "primitive": A, "weights": weights,
            "basis": basis, "fourier": co, "low": low, "high": m - basis @ low,
            "cap_install_rotation": rotation, "cap_install_translation": shift,
            "projection_margin": float(min(np.min(rb), np.min(rc))),
            "k_slope_lower": float(np.min(v / (q * h) ** 1.5)),
            "literal_secant": sec, "literal_p_jump": pb - pc,
            "actual_cap_perimeter_displacement": _integral(Up),
            "actual_cap_turn_discrepancy": float(_integral(cap_k) - 2 * np.pi),
            "cap_speed_discrepancy": float(np.max(abs(abs(Up) - r * np.sqrt(h)))),
            "bridge_anchor_speed_discrepancy": abs(abs(tangent) - r * np.sqrt(h[0])),
            "deck_from_jump": (delta, translation),
            "translation_from_velocity": translation_direct}


def read_pair(left, right, *, measured_deck_angle, measured_deck_shift):
    """All reduced rows and all original rows. No constraint is overwritten."""
    a, b = read_circle(left), read_circle(right)
    deck_t = float(_real(measured_deck_angle, (), "actual signed lifted deck angle"))
    deck_z = complex(_xy(measured_deck_shift, (), "actual common bridge deck shift"))
    def moments(c, value):
        return _integral(c["weights"] * value[:, None])
    matrix = _integral(b["weights"][:, :, None] * b["basis"][:, None, :])
    rhs = moments(a, a["m"]) - moments(b, b["high"])
    singular = np.linalg.svd(matrix, compute_uv=False)
    low_prediction = None
    if singular[-1] > 0:
        low_prediction = np.linalg.solve(matrix, rhs)
    def observed(c):
        turn, travel = c["deck_from_jump"]
        return {"angle_minus_measured": turn - deck_t, "shift_minus_measured": travel - deck_z,
                "velocity_shift_minus_measured": c["translation_from_velocity"] - deck_z}
    return {"left": a, "right": b, "reduced_rows": (a["m"], b["high"]),
            "actual_three_annihilator_defects": moments(a, a["m"]) - moments(b, b["m"]),
            "low_matrix": matrix, "singular_values": singular,
            "right_low_recovered": low_prediction, "right_low_observed": b["low"],
            "observed_minus_recovered": None if low_prediction is None else b["low"] - low_prediction,
            "both_deck_comparisons": (observed(a), observed(b)),
            "actual_common_deck": (deck_t, deck_z)}

def prepare_one_bridge_ray(radius, radial_metric, metric_derivative, height_r,
                           height_rr, height_phi, *, initial_xy, initial_phi_direction):
    """Build both actual marked anchors using one radial ray in the bridge.

    Use independent radial refinements for this finite quadrature. All
    entries are at the same material angle zero and actual increasing r.
    """
    r = np.asarray(radius, float)
    if r.ndim != 1 or len(r) < 2 or r[0] <= 0 or np.any(np.diff(r) <= 0) or not np.isfinite(r).all():
        raise ValueError("a genuine increasing positive bridge ray is required")
    n = len(r)
    q = _real(radial_metric, (n,), "ray metric")
    qr = _real(metric_derivative, (n,), "ray metric derivative")
    p = _real(height_r, (n,), "ray radial height derivative")
    pr = _real(height_rr, (n,), "ray radial second height derivative")
    v = _real(height_phi, (n,), "ray material angular height derivative")
    x0 = complex(_xy(initial_xy, (), "initial developed point"))
    tangent = complex(_xy(initial_phi_direction, (), "initial developed direction"))
    if abs(tangent) == 0:
        raise ValueError("zero initial developed direction")
    rr = q * (1 - (v / r) ** 2) - p * p
    if np.min(rr) <= 0 or np.min(q - p * p) <= 0:
        raise ValueError("bridge ray left its actual positive projection")
    A = np.sqrt(q - p * p)
    cd = (-p * v + 1j * r * np.sqrt(rr)) / A
    beta0 = np.angle(tangent / cd[0])
    rate = -v * (q * pr - p * qr / 2) / (A * A * r * np.sqrt(rr))
    def cumulative(y):
        return np.concatenate(([0], np.cumsum(np.diff(r) * (y[:-1] + y[1:]) / 2)))
    beta = beta0 + cumulative(rate)
    direction = np.exp(1j * beta)
    xy = x0 + cumulative(A * direction)
    def as_pair(z):
        return np.array((z.real, z.imag))
    return {"left_xy0": as_pair(xy[0]), "right_xy0": as_pair(xy[-1]),
            "left_xy_phi0": as_pair(cd[0] * direction[0]),
            "right_xy_phi0": as_pair(cd[-1] * direction[-1]),
            "ray_radius": r, "ray_xy": xy, "ray_beta": beta, "ray_beta_r": rate}


def deck_on_one_bridge_circle(circle):
    """Read the deck from the bridge alone, independently of each cap."""
    p = np.asarray(circle["p_bridge"], float)
    n = len(p)
    r, q = float(circle["r"]), float(circle["q"])
    t = _real(circle["h_phi"], (n,), "bridge angular height derivative") / r
    z = _real(circle["h_phiphi"], (n,), "bridge angular Hessian") / r
    h = 1 - t * t
    R = q * h - p * p
    if min(np.min(h), np.min(R)) <= 0:
        raise ValueError("bridge circle leaves its positive projection")
    k = (1 + p * z / h) / np.sqrt(R)
    direction = complex(_xy(circle["bridge_xy_phi0"], (), "common-bridge tangent"))
    x0 = complex(_xy(circle["bridge_xy0"], (), "common-bridge point"))
    if abs(direction) == 0:
        raise ValueError("zero bridge tangent")
    phase = np.angle(direction) + _primitive(k)
    delta = float(_integral(k) - 2 * np.pi)
    shift = _integral(r * np.sqrt(h) * np.exp(1j * phase)) - np.expm1(1j * delta) * x0
    return delta, np.array((shift.real, shift.imag))
