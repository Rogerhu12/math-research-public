"""Finite Fourier diagnostic of the two *physical* polar Cauchy traces.

An optional --hu-trace CSV supplies local material theta,C,M in radians,
with positive angular curvature and the local outward meridian.  Without
it the right target is the specified leading Hu mode, only a predictor.
"""
import argparse
import json

import numpy as np
from scipy.integrate import solve_bvp, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq


def seed_field(r, state):
    f, a, b, metric = state
    radius = r / metric
    diff = b - f / r
    w = radius * b - 4 * f
    ar = radius * a
    shift = r - 4 * f**2 / r
    den = w**2 * shift - radius * a**2 * 4 * f**2 * (4 - 1 / metric)
    gamma = 4 * diff**2 * (ar**2 - w**2) / den
    return [b, (4 * diff**2 + gamma * shift) / ar,
            -4 * diff * (diff + gamma * f) / w, 2 * metric * gamma]


def visible_rim(cut, outer, angles):
    seed = solve_ivp(seed_field, (.7, cut), [.12, 1.057829067375143, .25, 2],
                     rtol=2e-12, atol=2e-14, method="DOP853")
    f, a, b, metric = seed.y[:, -1]
    root = np.sqrt(metric)
    A = cut * a / metric
    W = cut * b / metric - 4 * f
    B = 2 * cut * (b - f / cut) / root

    def rays(th):
        c, s = np.cos(2 * th), np.sin(2 * th)
        D = A + W * c
        den = D**2 + B**2 * s**2
        cb, sb = D / np.sqrt(den), B * s / np.sqrt(den)
        ps = 1 / root + 2 * B * (A * c + W) / den
        rcb = root * cut * cb
        ell = np.sqrt(rcb**2 + metric * (outer**2 - cut**2)) - rcb
        cd, sd = (root * cut + ell * cb) / (root * outer), ell * sb / (root * outer)
        first = cut * cb
        jac = first + ell * ps
        nz = np.sqrt(1 - (a + b*c)**2/metric - (2*f*s/cut)**2)
        kstar = D / (cut**2 * nz * cb**2) * first / jac
        co, si = cb * cd + sb * sd, sb * cd - cb * sd
        return th + root * np.arctan2(sd, cd), kstar * co**2, -kstar * si * co

    foot = [brentq(lambda t: rays(t)[0] - th, -1e-10, 2*np.pi+1e-10) for th in angles]
    _, C, M = rays(np.array(foot))
    return metric, C, M


def even_odd_projections(angles, m):
    modes = 2 * np.arange(1, m+1)
    cs = np.cos(np.outer(modes, angles))
    sn = np.sin(np.outer(modes, angles))

    def even(values):
        return np.vstack([values.mean(axis=0), 2 * cs @ values / len(angles)])

    def odd(values):
        return 2 * sn @ values / len(angles)
    return modes[:, None], cs, sn, even, odd


def solve(args):
    m = args.modes
    angles = 2 * np.pi * np.arange(max(128, 16*m)) / max(128, 16*m)
    freqs, cs, sn, even, odd = even_odd_projections(angles, m)
    E, left_C, left_M = visible_rim(args.cut, args.outer, angles)
    initial_angle = np.arccos(1 / np.sqrt(E))
    knots = [[0, initial_angle], *args.knot, [1, np.pi-args.beta_right]]
    times, values = np.array(knots).T

    def angle(t):
        i = np.clip(np.searchsorted(times, t, side="right")-1, 0, len(times)-2)
        width = times[i+1]-times[i]
        u = np.clip((t-times[i])/width, 0, 1)
        delta = values[i+1]-values[i]
        return values[i]+delta*u*u*(3-2*u), delta*6*u*(1-u)/width

    rad = solve_ivp(lambda t, y: [args.length*np.cos(angle(t)[0])], (0,1),
                    [args.outer], rtol=1e-12, atol=1e-13, dense_output=True,
                    max_step=.01).sol
    right = rad(1)[0]
    if right <= 0:
        raise ValueError("nonpositive resulting outer radius")
    W = np.tan(args.beta_right)
    target_mean = np.log(np.sin(args.beta_right)/right)
    if args.hu_trace is not None:
        table = np.loadtxt(args.hu_trace, delimiter=",", ndmin=2)
        if np.any(np.diff(table[:, 0]) <= 0) or table[0, 0] != 0:
            raise ValueError("CSV angles must start at zero and increase without a duplicate endpoint")
        xp = np.r_[table[:, 0], 2*np.pi]
        trace = CubicSpline(xp, np.vstack([table[:, 1:3], table[0, 1:3]]),
                            bc_type="periodic", axis=0)(angles)
        right_log, right_M = np.log(trace[:, 0]), -trace[:, 1]
    else:
        linear_log = 6*(1+W**2)*args.hu_amplitude/W/right*(1/args.hu_cut_ratio-2)
        right_log = target_mean + linear_log*np.cos(2*angles)
        right_M = -6*args.hu_amplitude/right**2*np.sin(2*angles)
    left_coeff = even(np.log(left_C)[:, None])[:, 0]
    right_coeff = odd(right_M[:, None])[:, 0]
    reference_left = np.zeros(m+1)
    reference_left[0] = np.log(np.sin(initial_angle)/args.outer)

    def rhs(t, y):
        be, bt = angle(t)
        a = rad(t)[0]
        H, K = np.cos(be)/a, np.sin(be)*bt/(args.length*a)
        l = y[:m+1]
        v = y[m+1:]
        logC = l[0] + cs.T @ l[1:]
        M = sn.T @ v
        Mtheta = cs.T @ (freqs*v)
        ltheta = -sn.T @ (freqs*l[1:])
        ci = np.exp(-np.clip(logC, -50, 50))
        A = (M**2+K)*ci
        dl = args.length*(Mtheta*ci/a + H*(A*ci-1))
        dm = args.length*((2*M*Mtheta*ci-A*ltheta)/a-2*H*M)
        return np.vstack([even(dl), odd(dm)])

    t = np.unique(np.r_[np.linspace(0,1,33),times])
    y = np.zeros((2*m+1, len(t)))
    y[0] = np.log(np.sin(angle(t)[0])/rad(t)[0])
    for factor in np.linspace(0,1,args.stages+1):
        def bc(first, last):
            return np.r_[first[:m+1] - reference_left-factor*(left_coeff-reference_left),
                         last[m+1:] - factor*right_coeff]
        sol = solve_bvp(rhs, bc, t, y, tol=args.tol, max_nodes=2800)
        if not sol.success:
            return dict(success=False, factor=float(factor), message=sol.message,
                        max_residual=float(max(sol.rms_residuals)))
        y = sol.sol(t)
    first, last = sol.sol(np.array([0.,1.])).T
    low_left = first[m+1:] - odd(left_M[:, None])[:,0]
    low_right = last[:m+1] - even(right_log[:, None])[:,0]
    measured_m = sn.T@first[m+1:]
    measured_c = last[0] + cs.T@last[1:m+1]
    samples = np.linspace(0,1,201)
    rows = sol.sol(samples)
    be, bt = angle(samples)
    K = np.sin(be)*bt/(args.length*rad(samples)[0])
    C = np.exp(rows[0] + cs.T@rows[1:m+1])
    M = sn.T@rows[m+1:]
    A = (M*M+K)/C
    peak = .5*(abs(A+C)+np.sqrt((A-C)**2+4*M*M))
    return dict(success=True, modes=m, right_radius=float(right),
                left_mixed=low_left.tolist(), right_log=low_right.tolist(),
                full_left_sup=float(max(abs(measured_m-left_M))),
                full_right_sup=float(max(abs(measured_c-right_log))),
                min_C=float(C.min()), sampled_curvature=float(peak.max()),
                max_projected_collocation_residual=float(max(sol.rms_residuals)))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cut", type=float, default=.36)
    p.add_argument("--outer", type=float, default=.83)
    p.add_argument("--length", type=float, default=.8)
    p.add_argument("--beta-right", type=float, default=.5)
    p.add_argument("--modes", type=int, default=2)
    p.add_argument("--stages", type=int, default=12)
    p.add_argument("--tol", type=float, default=1e-5)
    p.add_argument("--knot", type=float, nargs=2, action="append", default=[],
                   metavar=("CLOCK","ANGLE"))
    p.add_argument("--hu-amplitude", type=float, default=.01)
    p.add_argument("--hu-cut-ratio", type=float, default=.65)
    p.add_argument("--hu-trace")
    print(json.dumps(solve(p.parse_args()), sort_keys=True))
