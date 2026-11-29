"""One full marked R831 circle. Supply the original derivatives and signed flux density.

All samples use phi=2*pi*k/N with the original material orientation. Q is
positive toward -J(x_phi/|x_phi|), independent of which piece owns the cut.
The periodic integrands are represented by their actual real trigonometric
interpolants. The nonperiodic spin drift is integrated explicitly. This is a
finite readout, to be compared at independent refinements.
"""
import numpy as np


def _turn(x):
    return np.stack((-x[..., 1], x[..., 0]), axis=-1)


def _dot(a, b):
    return np.sum(a * b, axis=-1)


def _mv(a, b):
    return np.einsum("nij,nj->ni", a, b)


def _period_and_integrals(data):
    """Integral I and first moment J from 0 to each node, and both at 2*pi."""
    n = data.shape[0]
    shape = (n,) + (1,) * (data.ndim - 1)
    phi = (2 * np.pi * np.arange(n) / n).reshape(shape)
    k = np.fft.fftfreq(n, d=1.0 / n).reshape(shape)
    coeff = np.fft.fft(data, axis=0) / n
    first = np.zeros_like(coeff)
    second = np.zeros_like(coeff)
    first[1:] = coeff[1:] / (1j * k[1:])
    second[1:] = coeff[1:] / k[1:] ** 2
    val1 = (n * np.fft.ifft(first, axis=0)).real
    val2 = (n * np.fft.ifft(second, axis=0)).real
    mean = coeff[0].real
    integral = phi * mean + val1 - val1[0]
    moment = 0.5 * phi ** 2 * mean + phi * val1 + val2 - val2[0]
    end = 2 * np.pi
    return integral, moment, end * mean, 0.5 * end ** 2 * mean + end * val1[0]


def _field(value, shape, name):
    out = np.asarray(value, dtype=float)
    if out.shape != shape or not np.all(np.isfinite(out)):
        raise ValueError(f"invalid shape or nonfinite entries in {name}")
    return out


def transfer(x, x_phi, slope, hessian, height, height_phi, flux, new_axis,
             *, spin_at_zero, z_at_zero, strain=None, strain_spin_gradient=None):
    """Recover three periods and the complete new-axis Dirichlet/flux pair.

    slope and hessian are the first and second derivatives of the actual graph
    in the old horizontal plane. strain is half the metric variation in these
    same coordinates. strain_spin_gradient = (E12,1-E11,2,E22,1-E12,2).
    Both vanish for a fixed metric. flux is that of the scalar physical
    Darboux operator, prior to addition of the strain. z_at_zero and
    spin_at_zero retain the two horizontal translations and the yaw.
    """
    f = np.asarray(height, dtype=float)
    if f.ndim != 1 or len(f) < 3:
        raise ValueError("supply a complete circle of at least three distinct nodes")
    n = len(f)
    f = _field(f, (n,), "height")
    x = _field(x, (n, 2), "x")
    tangent = _field(x_phi, (n, 2), "x_phi")
    p = _field(slope, (n, 2), "slope")
    s = _field(hessian, (n, 2, 2), "hessian")
    fp = _field(height_phi, (n,), "height_phi")
    q = _field(flux, (n,), "flux")
    axis = _field(new_axis, (3,), "new_axis")
    if abs(float(axis @ axis) - 1) > 32 * np.finfo(float).eps:
        raise ValueError("new_axis must be an actual unit axis")
    z0 = _field(z_at_zero, (2,), "z_at_zero")
    spin0 = float(_field(spin_at_zero, (), "spin_at_zero"))
    if (strain is None) != (strain_spin_gradient is None):
        raise ValueError("supply both the physical half-strain and its spin derivative")
    metric = np.zeros_like(s) if strain is None else _field(strain, (n, 2, 2), "strain")
    curl_e = np.zeros_like(x) if strain_spin_gradient is None else _field(
        strain_spin_gradient, (n, 2), "strain_spin_gradient")
    if np.any(s[:, 0, 1] != s[:, 1, 0]) or np.any(metric[:, 0, 1] != metric[:, 1, 0]):
        raise ValueError("supply one symmetric physical Hessian and half-strain")
    width = np.linalg.norm(tangent, axis=1)
    if np.min(width) <= 0:
        raise ValueError("the marked circle must be regular")
    tau = tangent / width[:, None]
    nu = -_turn(tau)
    co = np.empty_like(s)
    co[:, 0, 0], co[:, 1, 1] = s[:, 1, 1], s[:, 0, 0]
    co[:, 0, 1], co[:, 1, 0] = -s[:, 0, 1], -s[:, 1, 0]
    row = _mv(co, nu)
    normal = _dot(row, nu)
    if np.min(normal) <= 0 or np.min(np.linalg.det(s)) <= 0:
        raise ValueError("R831 seam requires the chosen strictly positive elliptic collar")
    f_t = fp / width
    f_n = (q / width - _dot(row, tau) * f_t) / normal
    grad = f_t[:, None] * tau + f_n[:, None] * nu
    b, c = axis[:2], float(axis[2])
    a = c - p @ b
    if np.min(a) <= 0:
        raise ValueError("the second axis must give a positive physical projection")
    spin_phi = q + _dot(curl_e, tangent)
    Phi = 2 * np.pi * np.arange(n) / n
    spin_int, _, spin_period, _ = _period_and_integrals(spin_phi)
    drift = float(spin_period / (2 * np.pi))
    spin_periodic = spin0 + spin_int - drift * Phi
    spin = spin_periodic + drift * Phi
    js = _turn(tangent)
    dp = _mv(s, tangent)
    base = f[:, None] * dp + _mv(metric, tangent) + spin_periodic[:, None] * js
    z_int, _, base_period, _ = _period_and_integrals(base)
    _, jphi_int, _, jphi_period = _period_and_integrals(js)
    z = z0 + z_int + drift * jphi_int
    z_period = base_period + drift * jphi_period
    z_phi = f[:, None] * dp + _mv(metric, tangent) + spin[:, None] * js
    # grad(a f + b.z) = a grad f + E b - spin J b
    # because grad a=-S b and (Dz)^T b=f S b+E b-spin J b.
    grad_new = a[:, None] * grad + _mv(metric, np.broadcast_to(b, x.shape)) - spin[:, None] * _turn(b)
    f_new = a * f + z @ b
    q_new = width * _dot(row, grad_new) / a ** 2
    # x1,x2 tests of the fixed graph operator have fluxes dp2 and -dp1.
    W = 2 * np.pi * np.mean(np.column_stack(
        (q, x[:, 0] * q - f * dp[:, 1], x[:, 1] * q + f * dp[:, 0])), axis=0)
    strain_turn = _dot(curl_e, tangent)
    strain_row = _mv(metric, tangent)
    auxiliary = 2 * np.pi * np.mean(
        strain_row + np.column_stack((x[:, 1] * strain_turn, -x[:, 0] * strain_turn)), axis=0)
    predicted_period = np.array((W[2], -W[1])) + auxiliary + spin_period * _turn(x[0])
    return {"phi": Phi, "new_height": f_new, "new_height_phi": _dot(grad_new, tangent),
            "new_flux": q_new, "new_height_gradient_in_old_plane": grad_new,
            "projection_ratio": a, "old_height_gradient": grad, "spin": spin,
            "z": z, "physical_displacement_in_old_frame": np.column_stack((z - f[:, None] * p, f)),
            "spin_phi": spin_phi, "z_phi": z_phi, "spin_period": float(spin_period),
            "z_period": z_period, "raw_three_Wronskians": W,
            "source_boundary_moments": auxiliary, "z_period_from_Wronskians": predicted_period,
            "period_readout_difference": z_period - predicted_period,
            "input_spin_at_zero": spin0, "input_z_at_zero": z0}
