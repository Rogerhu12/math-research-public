"""Measure both Fermi shots against the original complete R9009 metric in (y,theta)."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import solve


def derivative_y(values, y, order):
    count = len(y)
    dy = (y[-1] - y[0]) / (count - 1)
    result = np.empty_like(values)
    for i in range(count):
        start = min(count - 7, max(0, i - 3))
        offsets = start + np.arange(7) - i
        systems = np.vander(offsets, N=7, increasing=True).T
        rhs = np.zeros(7)
        rhs[order] = (1 if order == 1 else 2) / dy**order
        weights = solve(systems, rhs)
        result[i] = np.tensordot(weights, values[start:start+7], axes=(0, 0))
    return result


def derivative_angle(values, order):
    count = values.shape[1]
    modes = np.fft.fftfreq(count, 1 / count)
    if order % 2 == 1 and count % 2 == 0:
        modes[count // 2] = 0
    return np.fft.ifft(np.fft.fft(values, axis=1)
                       * (1j*modes[None, :, None])**order, axis=1).real


def reference(field, ys, theta, nref):
    from reference_audit import primitive, radial_metric
    period = 2*np.pi
    u = period*np.arange(nref)/nref
    co, si = np.cos(u), np.sin(u)
    positions, metric, radii = [], [], []
    for start in range(0, len(ys), 8):
        y = np.clip(ys[start:start+8], 0, 1)
        jets = field.jets(y, u)
        (e, G, *_), (Uu, _, _), _ = radial_metric(jets, True)
        U = u[None, :] + primitive(Uu-1)
        raw = jets[0]
        projected = np.stack((co*raw[..., 0] - si*raw[..., 1],
                              si*raw[..., 0] + co*raw[..., 1], raw[..., 2]), axis=-1)
        for angular, points in zip(U, projected):
            interpolant = CubicSpline(np.r_[angular, period],
                                      np.vstack((points, points[0])),
                                      bc_type="periodic")
            positions.append(interpolant(theta))
        metric.extend(e[:, 0])
        radii.extend(np.sqrt(G[:, 0]))
    return np.asarray(positions), np.asarray(metric), np.asarray(radii)


def audit(y, X, e, rho):
    def dot(x, z):
        return np.sum(x*z, axis=-1)
    Y, T = derivative_y(X, y, 1), derivative_angle(X, 1)
    YY, YT, TT = derivative_y(X, y, 2), derivative_angle(Y, 1), derivative_angle(X, 2)
    E, F, G = dot(Y, Y), dot(Y, T), dot(T, T)
    normal = np.cross(Y, T)
    area = np.linalg.norm(normal, axis=-1)
    normal /= area[..., None]
    a, b, c = dot(YY, normal), dot(YT, normal), dot(TT, normal)
    K = (a*c-b*b)/area**2
    H = (G*a-2*F*b+E*c)/(2*area**2)
    curvature = abs(H)+np.sqrt(np.maximum(0, H*H-K))
    dE, dF, dG = E/e[:, None]-1, F/(np.sqrt(e)*rho)[:, None], G/rho[:, None]**2-1
    gram = abs(dE+dG)/2+np.hypot((dE-dG)/2, dF)
    def peak(a):
        j, k = np.unravel_index(np.argmax(abs(a)), a.shape)
        return [float(abs(a[j, k])), float(y[j]), int(k)]
    return dict(gram=peak(gram), dE=peak(dE), dF=peak(dF), dG=peak(dG),
                curvature=peak(curvature), area_lower_sample=float(area.min()),
                diameter_2maxnorm_sample=float(2*np.linalg.norm(X, axis=-1).max()),
                z_lower_sample=float(X[..., 2].min()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path(__file__).resolve().parent.parent/"resonant-torus")
    parser.add_argument("--rings", type=Path)
    parser.add_argument("--angles", type=int, default=144)
    parser.add_argument("--steps", type=int, default=180)
    parser.add_argument("--reference-order", type=int, default=768)
    parser.add_argument("--widths", type=float, nargs="*", default=[.08,.14,.22])
    args = parser.parse_args()
    sys.path.insert(0, str(args.source))
    from meridian_piecewise_evaluator import activate
    from window_fixed_fit import WindowField
    activate()
    field = WindowField(args.source)
    if args.rings:
        lines = args.rings.read_text().splitlines()
    else:
        script = Path(__file__).with_name("fermi_shoot.js")
        lines = subprocess.check_output(["node", str(script), str(args.angles),
                                         str(args.steps), "rings"], text=True).splitlines()
    data = [json.loads(line) for line in lines]
    installed = []
    for side in (0, 1):
        rows = [row for row in data if row["side"] == side]
        y = np.asarray([row["y"] for row in rows])
        final = np.asarray([row["xyz"] for row in rows])
        raw = np.asarray([row["raw"] for row in rows])
        theta = 2*np.pi*np.arange(final.shape[1])/final.shape[1]
        old, e, rho = reference(field, y, theta, args.reference_order)
        installed.append((side, y, theta, final, raw, old, e, rho))
    shift_z = .061 - installed[0][3][-1, :, 2].mean()
    for side, y, theta, final, raw, old, e, rho in installed:
        final[..., 2] += shift_z
        print(json.dumps(dict(case="full-both-shots", side=side, rho_end=rho[-1],
                              final_cuff_radius=(.5 if side else .17),
                              audit=audit(y, final, e, rho))), flush=True)
        print(json.dumps(dict(case="original-registered", side=side,
                              audit=audit(y, old, e, rho))), flush=True)
        for phase in (0, np.pi/3):
            offset = round(len(theta)*phase/(2*np.pi))
            turn = np.roll(raw, -offset, axis=1).copy()
            xy = (turn[..., 0]+1j*turn[..., 1])*np.exp(-1j*phase)
            turn[..., 0], turn[..., 1] = xy.real, xy.imag
            turn[..., 2] += old[0, :, 2].mean()-turn[0, :, 2].mean()
            for width in args.widths:
                # Both exact old cuff neighborhoods survive this compact interior replacement.
                v = np.clip((abs(y-y[0])-.006)/(width-.006), 0, 1)
                w = (1-v)**3*(1+3*v+6*v*v)
                X = old+w[:, None, None]*(turn-old)
                print(json.dumps(dict(case="short-physical-splice", side=side, phase=phase,
                                      width=width, audit=audit(y, X, e, rho))), flush=True)


if __name__ == "__main__":
    main()
