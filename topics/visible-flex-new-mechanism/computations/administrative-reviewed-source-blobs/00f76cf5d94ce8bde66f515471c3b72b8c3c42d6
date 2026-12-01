"""Two C2 material markings of the same closed equal-perimeter oval sphere."""
import argparse
from functools import lru_cache
import json
from pathlib import Path
from time import perf_counter_ns

import numpy as np
from scipy.integrate import quad
from scipy.special import ellipe, ellipeinc


SETUP_STARTED = perf_counter_ns()
B = 1 / 20
HALF_HEIGHT = 1 / 4
DISK = 1 / 4
TURN = 23 / 100
RAMP = 1 / 500
LENGTH = np.pi * TURN / 2 + RAMP
M = 1 - B ** 2
PERIMETER = 4 * ellipe(M)
C = 2 * np.pi * (1 - DISK) / PERIMETER
DIMPLE = 1 / 256
HEIGHT = DIMPLE ** 2 / 10000


def smooth(x):
    z = np.clip(x, 0., 1.)
    return z ** 3 * (10 + z * (-15 + 6 * z))


def smooth_derivative(x):
    z = np.clip(x, 0., 1.)
    return 30 * z ** 2 * (1 - z) ** 2


def beta(v):
    if v <= RAMP:
        z = v / RAMP
        return RAMP / TURN * z ** 4 * (2.5 - 3 * z + z * z)
    if v >= LENGTH - RAMP:
        return np.pi / 2 - beta(max(0., LENGTH - v))
    return (v - RAMP / 2) / TURN


@lru_cache(maxsize=1024)
def profile(v):
    breaks = [x for x in (RAMP, LENGTH - RAMP) if 0 < x < v]
    distance = quad(lambda q: np.sin(beta(q)), 0., v, points=breaks, epsabs=1.e-14)[0]
    height = quad(lambda q: np.cos(beta(q)), 0., v, points=breaks, epsabs=1.e-14)[0]
    return distance, height, np.sin(beta(v)), np.cos(beta(v))


END = profile(LENGTH)[0]
CORE = DISK - END
SETUP_NS = perf_counter_ns() - SETUP_STARTED


def ellipse(phi):
    cp, sp = np.cos(phi), np.sin(phi)
    support = np.sqrt(cp ** 2 + (B * sp) ** 2)
    derivative = (B ** 2 - 1) * sp * cp / support
    return support, derivative, B ** 2 / support ** 3


def ellipse_arc(phi):
    # Continuous eccentric angle from the positive horizontal semiaxis.
    alpha = np.mod(np.arctan2(B * np.sin(phi), np.cos(phi)), 2 * np.pi)
    alpha = np.where(phi >= 2 * np.pi, 2 * np.pi, alpha)
    return ellipeinc(alpha - np.pi / 2, M) + ellipe(M)


def invert_arc(a, c, p, u):
    if c == 0:
        return u.copy()
    lo = np.zeros_like(u); hi = np.full_like(u, 2 * np.pi)
    for _ in range(54):
        mid = (lo + hi) / 2
        left = a * mid + c * ellipse_arc(mid) < p * u
        lo = np.where(left, mid, lo); hi = np.where(left, hi, mid)
    return np.where(u == 0., 0., (lo + hi) / 2)


def ring(t, part, l, sign, u, marking):
    u = np.asarray(u, dtype=float)
    base_a = 1 - t + t * DISK
    base_c = t * C
    blend = 1.; blend_l = 0.
    if part == 'belt':
        a, c, p = base_a, base_c, 1.
        da = dc = dp = 0.
        z, dz = l, 1.
    elif part == 'fillet':
        d, v, ds, dv = profile(float(l))
        a, c, p = base_a - d, base_c, 1 - d
        da, dc, dp = -ds, 0., -ds
        z, dz = sign * (HALF_HEIGHT + v), sign * dv
    elif part == 'cap':
        blend = smooth(2 * l / CORE - .5)
        blend_l = 2 / CORE * smooth_derivative(2 * l / CORE - .5)
        a = l + blend * (1 - t) * (1 - DISK)
        c = blend * base_c
        p = l + blend * (1 - DISK)
        da, dc, dp = 1 + blend_l * (1 - t) * (1 - DISK), blend_l * base_c, 1 + blend_l * (1 - DISK)
        z, dz = sign * (HALF_HEIGHT + END), 0.
        if l == 0:
            X = np.zeros((len(u), 3)); X[:, 2] = z + HEIGHT
            return X, np.broadcast_to(np.eye(2), (len(u), 2, 2)).copy()
    else:
        raise ValueError(part)
    if marking == 'all_circles':
        phi = invert_arc(a, c, p, u)
    elif marking == 'outer_normal':
        outer = invert_arc(base_a, base_c, 1., u)
        phi = u + blend * (outer - u)
    else:
        raise ValueError(marking)
    e, ep, er = ellipse(phi)
    rho = a + c * er
    if marking == 'all_circles':
        angular = np.full_like(u, p)
        tangent = dc * ep + dp * u - da * phi - dc * ellipse_arc(phi)
    else:
        outer_rho = base_a + base_c * ellipse(outer)[2]
        angular = rho * (1. - blend + blend / outer_rho)
        tangent = dc * ep + rho * blend_l * (outer - u)
    n = np.column_stack((np.cos(phi), np.sin(phi)))
    unit = np.column_stack((-n[:, 1], n[:, 0]))
    xy = (a + c * e)[:, None] * n + (c * ep)[:, None] * unit
    xu = angular[:, None] * unit
    xl = (da + dc * e)[:, None] * n + tangent[:, None] * unit
    radial = np.einsum('ij,ij->i', xy, xy) / DIMPLE ** 2
    bump = np.maximum(0., 1. - radial)
    gradient = (-8 * HEIGHT / DIMPLE ** 2 * bump ** 3)[:, None] * xy
    X = np.column_stack((xy, z + HEIGHT * bump ** 4))
    J = np.stack((np.column_stack((xu, np.einsum('ij,ij->i', xu, gradient))),
                  np.column_stack((xl, dz + np.einsum('ij,ij->i', xl, gradient)))), axis=1)
    return X, J @ J.swapaxes(1, 2)


def latitudes(n):
    cap = np.unique(np.r_[np.linspace(0, CORE, n + 1), CORE / 4, 3 * CORE / 4, DIMPLE / 2])
    turns = np.unique(np.r_[np.linspace(0, LENGTH, n + 1), RAMP, LENGTH - RAMP])
    return ([('cap', w, -1) for w in cap] +
            [('fillet', v, -1) for v in turns[-2::-1]] +
            [('belt', y, 1) for y in np.linspace(-HALF_HEIGHT, HALF_HEIGHT, n + 1)[1:]] +
            [('fillet', v, 1) for v in turns[1:]] +
            [('cap', w, 1) for w in cap[-2::-1]])


def evaluate(t, marking, lat, count):
    u = np.arange(count) * (2 * np.pi / count)
    xyz = []; ids = []; worst = (-1., None); angular = 0.
    for j, (part, l, sign) in enumerate(lat):
        pole = part == 'cap' and l == 0.
        labels = u[:1] if pole else u
        X, gram = ring(t, part, l, sign, labels, marking)
        _, orig = ring(0., part, l, sign, labels, marking)
        L = np.linalg.inv(np.linalg.cholesky(orig))
        err = L @ gram @ L.swapaxes(1, 2) - np.eye(2)
        eig = np.linalg.eigvalsh(err)
        k = np.unravel_index(np.abs(eig).argmax(), eig.shape)
        if abs(eig[k]) > worst[0]:
            worst = (float(abs(eig[k])), [part, float(l), sign, float(labels[k[0]])])
        angular = max(angular, float(np.max(np.abs(gram[:, 0, 0] / orig[:, 0, 0] - 1.))))
        start = 0 if not ids else ids[-1][-1] + 1
        ids.append(list(range(start, start + len(X)))); xyz.append(X)
    faces = []
    for a, b in zip(ids, ids[1:]):
        for j in range(count):
            k = (j + 1) % count
            if len(a) == 1: faces.append((a[0], b[k], b[j]))
            elif len(b) == 1: faces.append((a[j], a[k], b[0]))
            else: faces.extend(((a[j], a[k], b[k]), (a[j], b[k], b[j])))
    return np.vstack(xyz), faces, dict(sampled_gram_operator=worst[0], material_label=worst[1],
                                      sampled_relative_angular_supremum=angular)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--meshes', type=Path)
    p.add_argument('--summary', type=Path)
    p.add_argument('--angles', type=int, default=96)
    p.add_argument('--rings', type=int, default=16)
    args = p.parse_args()
    if args.angles < 8 or args.rings < 3: raise ValueError('use at least 8 angular and 3 meridian subdivisions')
    if args.meshes: args.meshes.mkdir(parents=True, exist_ok=True)
    reports=[]; exclusive=0
    for mode in ('outer_normal','all_circles'):
        for t in (0., .25, .5, .75, 1.):
            begin=perf_counter_ns()
            X, F, rep=evaluate(t, mode, latitudes(args.rings), args.angles)
            exclusive+=perf_counter_ns()-begin
            reports.append(dict(time=t, marking=mode, vertices=len(X), triangles=len(F), **rep))
            if args.meshes:
                with (args.meshes / (mode+'-'+str(t)+'.obj')).open('w') as f:
                    for x in X: f.write('v %.13g %.13g %.13g\n' % tuple(x))
                    for row in F: f.write('f %d %d %d\n' % tuple(j+1 for j in row))
    rec=dict(exclusive_scientific_ns=SETUP_NS+exclusive, setup_ns=SETUP_NS, field_and_observer_ns=exclusive, reports=reports, complete=True,
             finite_material_and_phase_observations=True, closed_solution=False)
    if args.summary: args.summary.write_text(json.dumps(rec, indent=2)+'\n')
    print(json.dumps(rec, separators=(',',':')))


if __name__ == '__main__':
    main()
