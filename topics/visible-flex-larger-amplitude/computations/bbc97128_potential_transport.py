"""Signed angular frame transport for the whole radial potential.

transport expects 0..1 meridian stations interleaved with their exact
midpoints, and inclusive material angles on a quadrant or the full circle.
P is ordered (P,Pt,Pu,Ptt,Ptu,Puu), radial is (r,rt,rtt), with the same
flattened (t,u) layout as Model.fields. All derivatives use a final parameter
axis. dL is dL/dz, including L for the log-length coordinate.
"""
import argparse
import json
import numpy as np
from scipy.integrate import simpson


class _Jet:
    """Forward parameter derivatives. The final axis indexes parameters."""
    def __init__(self, value, derivative):
        self.v = np.asarray(value)
        self.d = derivative

    def __add__(self, other):
        if isinstance(other, _Jet):
            return _Jet(self.v + other.v, self.d + other.d)
        return _Jet(self.v + other, self.d)

    __radd__ = __add__

    def __neg__(self):
        return _Jet(-self.v, -self.d)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if isinstance(other, _Jet):
            return _Jet(self.v * other.v,
                        self.v[..., None] * other.d + other.v[..., None] * self.d)
        return _Jet(self.v * other, self.d * np.asarray(other)[..., None])

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, _Jet):
            ratio = self.v / other.v
            return _Jet(ratio, (self.d - ratio[..., None] * other.d) / other.v[..., None])
        return _Jet(self.v / other, self.d / np.asarray(other)[..., None])

    def __rtruediv__(self, other):
        ratio = other / self.v
        return _Jet(ratio, -ratio[..., None] * self.d / self.v[..., None])


def _sqrt(x):
    value = x.v if isinstance(x, _Jet) else x
    if np.any(value <= 0) or not np.isfinite(value).all():
        raise ValueError("transport requires a positive regular star chart on the full integration grid")
    out = np.sqrt(value)
    return _Jet(out, x.d / (2 * out[..., None])) if isinstance(x, _Jet) else out


def _integral(x, u):
    if isinstance(x, _Jet):
        return _Jet(simpson(x.v, x=u), simpson(x.d, x=u, axis=0))
    return simpson(x, x=u)


def _coeff(P, radial, L):
    p, pt, pu, ptt, ptu, puu = P
    r, rt, rtt = radial
    S = 2 * p
    L2 = L * L
    R = _sqrt(S)
    W2 = S - pt * pt / L2 - pu * pu / (r * r)
    W = _sqrt(W2)
    D = L2 * S - pt * pt
    rootD = _sqrt(D)
    a = rootD / S
    b = -pt * pu / (S * rootD)
    c = L * r * W / (R * rootD)
    # This equals (a_u - b_t)/c, after the mixed P derivative cancels.
    omega = pu * L * R * (ptt - L2) / (D * r * W)
    A = 1 - ptt / L2
    B = (-ptu + rt * pu / r) / (L * r)
    C = 1 - puu / (r * r) - rt * pt / (L2 * r)
    ma = A * C - B * B + rtt * W2 / (L2 * r)
    force = ma * L * r * R / (W2 * W)
    return a, omega, force, b, c, S * a / (L * r), S / (r * r)


def _rhs(v, co):
    x, y, z = v
    a, omega, force = co[:3]
    return y * a - force, -omega * z - a * x, omega * y


def _move(v, step, k):
    return tuple(x + h * step for x, h in zip(v, k))


def _world_rows(v, co):
    _, y, z = v
    _, _, _, b, c, kxy, kyy = co
    return kxy * z, kyy * (2 * b * z - 2 * c * y + y * y + z * z)


def transport(t, u, P, radial, L, dP=None, dr=None, dL=None, *, return_end=False, return_path=False):
    """Return B,C,dB,dC on endpoint stations. B,C are dimensionless.

    Integrates the actual angular frame defect with RK4. Exact continuum
    initial conditions use the period-normalized equatorial development.
    With return_end=True, append v_end=(nu,3) and dv_end=(nu,3,m) or None.
    A vanishing v_end matches the true cap frame up to one orthogonal map.
    With return_path=True, append v,dv on every endpoint, with axes (t,u,3[,m]).
    Radial and angular quadratures remain numerical and must be refined.
    """
    t, u = np.asarray(t, dtype=float), np.asarray(u, dtype=float)
    nt, nu = len(t), len(u)
    if nt < 3 or nt % 2 != 1 or np.any(np.diff(t) <= 0) or abs(t[0]) > 1e-13:
        raise ValueError("expected increasing t starting at zero with an odd number of entries")
    if not np.allclose(t[1::2], (t[:-2:2] + t[2::2]) / 2, rtol=0, atol=2e-13):
        raise ValueError("odd t stations must be the actual midpoints")
    if (nu < 3 or np.any(np.diff(u) <= 0) or abs(u[0]) > 1e-13 or
            min(abs(u[-1] - np.pi / 2), abs(u[-1] - 2 * np.pi)) > 1e-12):
        raise ValueError("expected an inclusive quadrant or full circle of material angles")
    if not (float(L) > 0 and np.isfinite(L)):
        raise ValueError("invalid meridian length")
    p = np.asarray(P).reshape(6, nt, nu)
    r = np.asarray(radial).reshape(3, nt, nu)
    if np.any(r[0] <= 0):
        raise ValueError("transport handles the regular annulus; use the exact disk at the pole")
    if max(abs(p[1, 0]).max(), abs(p[4, 0]).max(), abs(r[1, 0]).max()) > 1e-8:
        raise ValueError("period-normalized initial frame requires the mirror waist jets Pt=Ptu=rt=0")
    jac = dP is not None
    if jac != (dr is not None) or jac != (dL is not None):
        raise ValueError("supply all three derivative arrays or none")
    if jac:
        dl = np.asarray(dL).ravel()
        m = len(dl)
        dp = np.asarray(dP).reshape(6, nt, nu, m)
        dr = np.asarray(dr).reshape(3, nt, nu, m)
        length = _Jet(L, dl)
    else:
        length = float(L)

    def station(i):
        if jac:
            pp = [_Jet(p[j, i], dp[j, i]) for j in range(6)]
            rr = [_Jet(r[j, i], dr[j, i]) for j in range(3)]
        else:
            pp, rr = p[:, i], r[:, i]
        return _coeff(pp, rr, length)

    co = station(0)
    c0 = co[4]
    scale = float(u[-1]) / _integral(c0, u)
    zero = c0 * 0.
    v = zero, c0 * (1 - scale), zero
    rows = [[], []]
    derivatives = [[], []]

    saved_v, saved_dv = [], []

    def record(v, co):
        if return_path:
            saved_v.append(np.stack([item.v if jac else item for item in v], axis=1))
            if jac:
                saved_dv.append(np.stack([item.d for item in v], axis=1))
        for j, item in enumerate(_world_rows(v, co)):
            rows[j].append(item.v if jac else item)
            if jac:
                derivatives[j].append(item.d)

    record(v, co)
    for i in range(0, nt - 2, 2):
        h = float(t[i + 2] - t[i])
        middle, end = station(i + 1), station(i + 2)
        k1 = _rhs(v, co)
        k2 = _rhs(_move(v, h / 2, k1), middle)
        k3 = _rhs(_move(v, h / 2, k2), middle)
        k4 = _rhs(_move(v, h, k3), end)
        v = tuple(x + h / 6 * (a + 2 * b + 2 * c + d)
                  for x, a, b, c, d in zip(v, k1, k2, k3, k4))
        co = end
        record(v, co)
    B, C = (np.stack(items) for items in rows)
    dB, dC = (np.stack(items) for items in derivatives) if jac else (None, None)
    result = (B, C, dB, dC)
    if return_end:
        end_v = np.stack([item.v if jac else item for item in v], axis=1)
        end_d = np.stack([item.d for item in v], axis=1) if jac else None
        result += (end_v, end_d)
    if return_path:
        result += (np.stack(saved_v), np.stack(saved_dv) if jac else None)
    return result


def midpoint_grid(endpoints):
    endpoints = np.asarray(endpoints)
    grid = np.empty(2 * len(endpoints) - 1)
    grid[::2] = endpoints
    grid[1::2] = (endpoints[:-1] + endpoints[1:]) / 2
    return grid


def state_inputs(state, t, u):
    p = state.fields(t, u)
    r = np.array([np.repeat(state.rs(t, i), len(u)) for i in range(3)])
    return p, r


def jacobian_check(state):
    # Test two smooth parameter variations on actual data. The second includes
    # changes to the physical length, all radial jets, and all potential jets.
    t = midpoint_grid(np.linspace(0, 1, 35))
    u = np.linspace(0, np.pi / 2, 17)
    p, r = state_inputs(state, t, u)
    tf = np.repeat(t, len(u))
    uf = np.tile(u, len(t))
    cos, sin = np.cos(2 * uf), np.sin(2 * uf)
    d = .02 * np.stack((np.cos(tf) * cos, -np.sin(tf) * cos,
                        -2 * np.cos(tf) * sin, -np.cos(tf) * cos,
                        2 * np.sin(tf) * sin, -4 * np.cos(tf) * cos))
    dp = np.stack((d, .7 * d), axis=-1)
    dr = np.zeros((*r.shape, 2))
    dr[:, :, 1] = .013 * np.stack((np.cos(tf), -np.sin(tf), -np.cos(tf)))
    dl = np.array([0., .07 * state.L])
    _, _, db, dc, _, de = transport(t, u, p, r, state.L, dp, dr, dl, return_end=True)
    result = []
    h = 2e-6
    for j in range(2):
        sides = []
        for sign in (-1, 1):
            step = sign * h
            B, C, _, _, end, _ = transport(t, u, p + step * dp[:, :, j], r + step * dr[:, :, j],
                                          state.L * np.exp(step * dl[j] / state.L), return_end=True)
            sides.append((B, C, end))
        diffs = [(new - old) / (2 * h) for new, old in zip(sides[1], sides[0])]
        errors = [np.max(abs(fd - deriv[..., j])) / max(1., np.max(abs(fd)))
                  for fd, deriv in zip(diffs, (db, dc, de))]
        result.append(max(errors))
    if max(result) > 3e-6:
        raise ArithmeticError(f"transport chain derivative error {result}")
    return result


def summary(B, C, t, u):
    spec = abs(C) / 2 + np.hypot(C / 2, B)
    i, j = np.unravel_index(np.argmax(spec), spec.shape)
    return dict(Bmax=float(abs(B).max()), Cmax=float(abs(C).max()), spectral_max=float(spec[i, j]),
                peak_tu=[float(t[i]), float(u[j])], signed_at_peak=[float(B[i, j]), float(C[i, j])])


def diagnose(state, nt, nu, subdivisions, world_path, check_jac):
    if nt < 3 or nu < 8 or nu % 4 or subdivisions < 1:
        raise ValueError("need nt>=3, nu divisible by four, and at least one radial subinterval")
    t0 = np.linspace(0., 1., nt)
    u = np.linspace(0., np.pi / 2, nu // 4 + 1)
    def run(sub):
        t = midpoint_grid(np.linspace(0, 1, (nt - 1) * sub + 1))
        p, r = state_inputs(state, t, u)
        B, C, _, _, end, _ = transport(t, u, p, r, state.L, return_end=True)
        return B[::sub], C[::sub], end
    coarse_B, coarse_C, coarse_end = run(subdivisions)
    B, C, end = run(2 * subdivisions)
    out = dict(metric_id=state.metric_id, grid=[nt, nu], finer_RK_subintervals=2 * subdivisions,
               **summary(B, C, t0, u), refinement_BC_max=[float(abs(B - coarse_B).max()), float(abs(C - coarse_C).max())],
               terminal_v_component_max=abs(end).max(axis=0).tolist(),
               terminal_frame_variation_quadrant=float(simpson(np.linalg.norm(end, axis=1), x=u)),
               terminal_v_refinement_max=float(abs(end - coarse_end).max()))
    if world_path is not None:
        with np.load(world_path, allow_pickle=False) as world:
            if (str(world["metric_id"]) != state.metric_id or not np.allclose(world["t"], t0, atol=1e-13, rtol=0) or
                    len(world["u"]) != nu or not np.allclose(world["u"][:len(u)], u, atol=1e-13, rtol=0)):
                raise ValueError("world and scalar files must have the same metric ID and comparison grid")
            xx = world["X"][:, :len(u), :]
            target_norm2 = 2 * state.fields(t0, u)[0].reshape(nt, len(u))
            norm_error = float(abs((xx * xx).sum(axis=-1) - target_norm2).max())
            if norm_error > 2e-7:
                raise ValueError(f"world file does not develop this potential (squared-radius error {norm_error})")
            out["world_squared_radius_match"] = norm_error
            rr = world["metric_r"]
            Xt = world["Xt"][:, :len(u), :]
            Xu = world["Xu"][:, :len(u), :]
            bw = (Xt * Xu).sum(axis=-1) / (state.L * rr)
            cw = (Xu * Xu).sum(axis=-1) / rr**2 - 1
            out["fourier_world"] = summary(bw, cw, t0, u)
            out["transport_minus_fourier_BC_max"] = [float(abs(B - bw).max()), float(abs(C - cw).max())]
    if check_jac:
        out["chain_rule_fixed_design_errors"] = jacobian_check(state)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="initial.npz or solved.npz produced by the potential solver")
    parser.add_argument("--world", help="corresponding developed.npz from the independent Fourier/ODE check")
    parser.add_argument("--nt", type=int, default=161)
    parser.add_argument("--nu", type=int, default=192, help="number of intervals on a full circle")
    parser.add_argument("--subdivisions", type=int, default=1)
    parser.add_argument("--jac-check", action="store_true")
    args = parser.parse_args()
    from bbc97128_whole_potential import State
    print(json.dumps(diagnose(State(args.source), args.nt, args.nu, args.subdivisions, args.world, args.jac_check)),
          flush=True)


if __name__ == "__main__":
    main()
