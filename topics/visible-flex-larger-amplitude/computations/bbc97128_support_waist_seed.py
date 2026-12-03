"""Insert a prescribed convex waist into a complete radial-potential checkpoint.

This changes the design metric. Outside the selected meridian interval the
potential, all its jets, the metric profile, and the physical polar cap remain
the input data. The waist is a finite Fourier initial approximation.
"""
import argparse
import json
import numpy as np
from bbc97128_whole_potential import State, knots, digest


def prescribed(u, L, K0, mean_radius):
    u = np.mod(np.asarray(u), 2 * np.pi)
    lo = np.zeros_like(u)
    hi = np.full_like(u, 2 * np.pi)
    for _ in range(55):
        phi = (lo + hi) / 2
        clock = phi + (-.39 * np.sin(2 * phi) + .075 * np.sin(4 * phi)) / mean_radius
        below = clock < u
        lo = np.where(below, phi, lo)
        hi = np.where(below, hi, phi)
    phi = (lo + hi) / 2
    h = mean_radius + .26 * np.cos(2 * phi) - .02 * np.cos(4 * phi)
    hp = -.52 * np.sin(2 * phi) + .08 * np.sin(4 * phi)
    hpp = -1.04 * np.cos(2 * phi) + .32 * np.cos(4 * phi)
    rho = h + hpp
    return (h * h + hp * hp) / 2, mean_radius * hp, mean_radius**2 * hpp / rho, L * L * (1 - K0 * rho * h)


def waist_modes(state, K0, phase, mean_radius):
    K = state.K
    count = max(2048, 64 * (K + 1))
    u = np.arange(count) * 2 * np.pi / count
    p, _, _, ptt = prescribed(u + phase, state.L, K0, mean_radius)
    target = np.stack((p, ptt))
    co = 2 * np.fft.rfft(target, axis=1).real[:, :2*K + 1:2] / count
    co[:, 0] /= 2
    # Preserve both actual axis values in this finite Fourier approximation.
    parity = (-1.) ** np.arange(K + 1)
    axes = np.array([0., np.pi/2]) + phase
    pa, _, _, ptta = prescribed(axes, state.L, K0, mean_radius)
    errors = np.stack((pa, ptta)) - np.column_stack((co.sum(axis=1), co @ parity))
    co[:, 0] += (errors[:, 0] + errors[:, 1]) / 2
    co[:, 1] += (errors[:, 0] - errors[:, 1]) / 2
    return co


def profiles(J, width):
    k = knots(J)
    n = J + 5
    used = np.flatnonzero(k[np.arange(n) + 6] <= width + 2e-14)
    if len(used) < 5:
        raise ValueError("the insertion width must include five radial spans")
    last = int(used[-1])
    x = np.clip((np.arange(n) - 2.) / (last - 2.), 0., 1.)
    # Quintic B-spline coefficients, tapered in index; first three equal 1.
    w = np.where(x < 1., (1-x)**5 * (1+5*x+15*x*x+35*x**3+70*x**4), 0.)
    # Exact B-spline control coefficients of t^2/2 (quadratic blossom).
    q = np.array([sum(k[i+j] * k[i+l] for j in range(1, 6) for l in range(j+1, 6)) / 20
                  for i in range(n)])
    return w, w * q


def insert(old, width, fraction, K0, target_K=None, mean_radius=1.):
    if not np.isfinite(mean_radius) or mean_radius <= .5535:
        raise ValueError("the support radius of curvature must stay positive")
    target_K = old.K if target_K is None else target_K
    if target_K < old.K:
        raise ValueError("the new angular basis must retain the entire input state")
    if target_K > old.K:
        extended = np.pad(old.pc, ((0, 0), (0, target_K - old.K)))
        old = State(J=old.J, K=target_K, L=old.L, pc=extended, rj=old.rj, rc=old.rc,
                    p=old.p, cap=old.cap, origin=old.origin, metric_id=old.metric_id)
    if not (0 < fraction <= 1 and 0 < width < 1 and old.K >= 1):
        raise ValueError("invalid width, fraction or harmonic count")
    ends = old.fields([0.], [0., np.pi/2])[0]
    phase = 0. if ends[0] >= ends[1] else np.pi/2
    new_p, new_ptt = waist_modes(old, K0, phase, mean_radius)
    w, q = profiles(old.J, width)
    pc = old.pc + fraction * (w[:, None] * (new_p-old.ps(0.)) +
                              q[:, None] * (new_ptt-old.ps(0., 2)))
    r0, rtt = float(old.rs(0.)), float(old.rs(0., 2))
    old_K0 = -rtt / (old.L**2 * r0)
    target_r = r0 + fraction * (mean_radius-r0)
    target_K = old_K0 + fraction * (K0-old_K0)
    wr, qr = profiles(old.rj, width)
    rc = old.rc + wr * (target_r-r0) + qr * (-old.L**2 * target_r * target_K-rtt)
    return State(J=old.J, K=old.K, L=old.L, pc=pc, rj=old.rj, rc=rc,
                 p=old.p, cap=old.cap, origin=old.origin, metric_id=""), phase


def check(old, state, phase, width, K0, mean_radius):
    u = np.linspace(0, np.pi/2, 257)
    t = np.unique(np.r_[np.linspace(0, 1, 6*max(state.J, state.rj)+1), width])
    P = state.fields(t, u).reshape(6, len(t), len(u))
    r = state.rs(t)
    W2 = 2*P[0] - (P[1]/state.L)**2 - (P[2]/r[:, None])**2
    outer = np.linspace(width, 1., 17)
    a = np.asarray(prescribed(u+phase, state.L, K0, mean_radius))
    selected = P[[0, 2, 5, 3], 0]
    return dict(r0=float(r[0]), K0=float(-state.rs(0., 2)/(state.L**2*r[0])),
                minimum_sample_r=float(r.min()), minimum_sample_W2=float(W2.min()),
                maximum_sample_R=float(np.sqrt(2*P[0].max())),
                signed_axis_gap=float(np.sqrt(2*P[0,0,0])-np.sqrt(2*P[0,0,-1])),
                waist_errors_to_prescribed_P_Pu_Puu_Ptt=abs(selected-a).max(axis=1).tolist(),
                unchanged_outer_P_jets=float(abs(state.fields(outer,u)-old.fields(outer,u)).max()),
                unchanged_outer_metric_jets=max(float(abs(state.rs(outer,i)-old.rs(outer,i)).max()) for i in range(3)))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source")
    p.add_argument("out")
    p.add_argument("--width", type=float, default=.60, help="normalized meridian length of the insertion")
    p.add_argument("--fraction", type=float, default=1., help="fraction of the waist replacement")
    p.add_argument("--K0", type=float, default=-.6)
    p.add_argument("--mean-radius", type=float, default=1., help="constant support mode and metric waist radius")
    p.add_argument("--K", type=int, help="zero-extend old modes and insert the support waist at this order")
    d = p.parse_args()
    old = State(d.source)
    state, phase = insert(old, d.width, d.fraction, d.K0, d.K, d.mean_radius)
    state.save(d.out)
    print(json.dumps(dict(source_sha256=digest(d.source), output_sha256=digest(d.out), metric_id=state.metric_id,
                          phase=phase, width=d.width, fraction=d.fraction, target_K0=d.K0, harmonics=state.K,
                          target_mean_radius=d.mean_radius, target_min_plane_curvature_radius=d.mean_radius-.5535,
                          **check(old, state, phase, d.width, d.K0, d.mean_radius))), flush=True)


if __name__ == "__main__":
    main()
