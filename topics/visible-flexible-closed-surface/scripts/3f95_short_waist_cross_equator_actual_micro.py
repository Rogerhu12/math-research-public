"""Evaluate a common material map across the equator of the complete cooriented R395 surface."""
import argparse
from fractions import Fraction
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


def module(name):
    path = Path(__file__).with_name(name + ".py")
    spec = importlib.util.spec_from_file_location(name, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


S = module("3f95_short_waist_rolled_cross_equator_chart")
I = module("3f95_short_waist_rolled_inverse_material_observer")
D = S.D


K0 = Fraction(69009, 4000000)


def angular_seed(z, u, h, limit):
    """A compact C² angular slide that fixes the six equally spaced material labels."""
    ratio = z / limit
    x = np.maximum(0., 1.-ratio**2)
    window = x**3
    slope = -6 * ratio * x**2 / limit
    wave = np.sin(6*(u-h)) + np.sin(6*h)
    scale = -float(K0)/12
    return scale*window*wave, scale*slope*wave, 6*scale*window*np.cos(6*(u-h))


def install_seed(mesh, chart, h):
    for block in mesh.blocks:
        for physical, addition in zip(block.base, angular_seed(block.z[:,None], block.u[None,:], h, chart.limit)):
            physical[...,1] += addition


def exact_bound(chart, controls, six_anchors):
    """Row-sum Lipschitz norm of z times a clamped Fourier spline, including both derivatives."""
    q = Fraction
    cut = q(chart.cut)
    limit = q(5, 4) * (1 - cut) * (1 + cut - q(9, 200))
    knots = list(map(q, chart.knots))
    frequencies = [0, *map(int, chart.k), *map(int, chart.k)]
    net = np.pad(controls, ((3, 3), (0, 0), (0, 0)))
    bounds = []
    for component in range(2):
        rows = [[q(a) for a in row] for row in net[:, :, component]]
        value = max(sum(map(abs, row)) for row in rows)
        angle = max(sum(k * abs(a) for k, a in zip(frequencies, row)) for row in rows)
        derivative = max(
            5 * sum(abs(y - x) for x, y in zip(a, b)) / (knots[i+6] - knots[i+1])
            for i, (a, b) in enumerate(zip(rows, rows[1:]))
        )
        bounds.append(value + derivative / 2 + limit * angle)
    if six_anchors:
        bounds[1] += K0 * (1/limit + Fraction(1, 2))
    result = max(bounds)
    if result >= 1:
        raise ArithmeticError("The global contraction bound failed")
    return result


class Active:
    def __init__(self, mesh):
        self.mesh = mesh
        self.blocks = mesh.blocks

    def error(self, controls):
        return max(float(S.E.peak(block.state(c)).max()) for block, c in zip(self.blocks, controls))


def paired(chart, c, z, u, h, six_anchors):
    radial, angular = chart.tables(z, u, h)
    def evaluate(r, a):
        return np.column_stack([np.sum((r @ component) * a, axis=1) for component in c.transpose(2, 0, 1)])
    values = [evaluate(radial[0], angular[0]), evaluate(radial[1], angular[0]), evaluate(radial[0], angular[1])]
    if six_anchors:
        for value, addition in zip(values, angular_seed(z, u, h, chart.limit)):
            value[:,1] += addition
    return values


def radial_parameter(j, z):
    v = (S.DECAY + np.sqrt((2-S.DECAY)**2 - 4 * abs(z) / S.HEIGHT)) / 2
    return 1-v if j == 0 else v


def matched(mesh, field, xyz, chart, c, h, six_anchors):
    start = end = residual = calibration = 0.
    count = 0
    for B in mesh.blocks:
        Z, U = np.meshgrid(B.z, B.u, indexing="ij")
        for offset in range(0, Z.size, 128):
            sl = slice(offset, offset + 128)
            w, angle = Z.ravel()[sl], U.ravel()[sl]
            z, u = w.copy(), angle.copy()
            for _ in range(56):
                disp = paired(chart, c, z, u, h, six_anchors)[0]
                nz, nu = w-disp[:, 0], angle-disp[:, 1]
                if np.array_equal(nz, z) and np.array_equal(nu, u):
                    break
                z, u = nz, nu
            disp, ds, du = paired(chart, c, z, u, h, six_anchors)
            residual = max(residual, np.max(abs(z+disp[:, 0]-w)), np.max(abs(u+disp[:, 1]-angle)))
            e, g, _, _ = S.target(field.ref, B.j, w)
            def tangents(signed_height, longitude):
                t = radial_parameter(B.j, signed_height)
                a = S.height(B.j, t)[1]
                v, vangle = I.physical(field, xyz, B.j, t, longitude, h)
                return v/a[:, None], vangle
            def errors(v, vangle):
                E, F, G = S.E.dot(v, v), S.E.dot(v, vangle), S.E.dot(vangle, vangle)
                return S.E.peak(np.column_stack((E/e-1, np.sqrt(2/(e*g))*F, G/g-1))).max()
            v0, u0 = tangents(w, angle)
            for x, stored in zip((S.E.dot(v0,v0), S.E.dot(v0,u0), S.E.dot(u0,u0)), (B.e, B.f, B.g)):
                calibration = max(calibration, np.max(abs(x-stored.ravel()[sl])))
            start = max(start, errors(v0, u0))
            v1, u1 = tangents(z, u)
            a, b = 1+ds[:, 0], du[:, 0]
            p, d = ds[:, 1], 1+du[:, 1]
            det = (a*d - b*p)[:, None]
            end = max(end, errors((d[:, None]*v1-p[:, None]*u1)/det, (a[:, None]*u1-b[:, None]*v1)/det))
            count += len(w)
    if residual > 5e-13 or calibration > 1e-11:
        raise ArithmeticError((residual, calibration))
    return dict(count=count, parent_active=start, child_active=end, complement=mesh.fixed,
                parent_whole=max(mesh.fixed, start), child_whole=max(mesh.fixed, end),
                inverse_residual=residual, paired_gram_check=calibration)


def main(o):
    canonical = D.module("3f95_strong_waist_cooriented_full_seed")
    parent = canonical.Outer()
    parent.ra, parent.rb = 1.02, 1.068
    parent.outside = 1.44
    field = D.Bands(parent, 8, 3)
    xyz = np.zeros((field.nr * field.nu, 3))
    previous = S.E.Chart(4, 1, .35)
    zero = np.zeros(previous.shape)
    chart = S.SharedChart(o.spans, o.modes, previous.cut, 0., zero)
    c = np.zeros(chart.shape)
    configs = [(29, 53, .317, 0.), (34, 63, .627, 1.), (40, 73, .415, .36), (46, 83, .733, .83),
               (55, 97, .581, .271), (62, 111, .489, .917)]
    phases = [p * np.pi/3 for _, _, _, p in configs]
    meshes = [S.Mesh(field, xyz, previous, zero, chart, n, nu, off, h)
              for (n, nu, off, _), h in zip(configs, phases)]
    active = [Active(m) for m in meshes]
    before = [m.error(c) for m in active]
    print("start", json.dumps(dict(target=D.TARGET, model_sha=hashlib.sha256(Path(canonical.__file__).read_bytes()).hexdigest(),
                                   active=before, complement=[m.fixed for m in meshes], grids=configs)), flush=True)
    if o.six_anchors:
        for mesh,h in zip(meshes,phases):
            install_seed(mesh, chart, h)
        chart.base_bound = float(K0)*(1/chart.limit + .5)
        before = [m.error(c) for m in active]
        print("six-label seed", json.dumps(dict(active=before, whole=[m.error(c) for m in meshes],
              equator=[[float(S.E.peak(b.state(cj))[np.argmin(abs(b.z))].max()) for b,cj in zip(m.blocks,c)] for m in meshes])),flush=True)
    green = S.JointGreen(chart)
    steps = 0
    for i in range(o.steps):
        candidate = S.C.propose(chart, green, active[:4], c, steps=3)
        if candidate is None:
            print("no four-net improvement", i+1, flush=True)
            break
        _, trial, scores, info = candidate
        assert np.array_equal(trial[0], trial[1]) and all(x<y for x,y in zip(scores, before))
        c, before = trial, scores
        steps += 1
        print("accepted", steps, D.X.sha(c[0]), json.dumps(dict(fit=scores, independent=[m.error(c) for m in active[4:]], **info)), flush=True)
    lip = exact_bound(chart, c[0], o.six_anchors)
    checks = [matched(meshes[i], field, xyz, chart, c[0], phases[i], o.six_anchors) for i in (0, 4, 5)]
    print("final", json.dumps(dict(accepted=steps, map_sha=D.X.sha(c[0]), full_bound=str(lip),
          bound=float(lip), fixed_equator=not o.six_anchors, six_fixed_material_labels=True,
          analytic_angular_k0=str(K0) if o.six_anchors else "0",
          equator=[[float(S.E.peak(b.state(cj))[np.argmin(abs(b.z))].max()) for b,cj in zip(m.blocks,c)] for m in meshes],
          matched=checks, material_rms=D.material(field, xyz))), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--spans", type=int, default=12)
    parser.add_argument("--modes", type=int, default=7)
    parser.add_argument("--steps", type=int, default=6)
    parser.add_argument("--six-anchors", action="store_true")
    main(parser.parse_args())
