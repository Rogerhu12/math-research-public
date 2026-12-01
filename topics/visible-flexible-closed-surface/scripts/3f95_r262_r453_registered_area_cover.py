"""Enclose changes of physical area of R453, independent of material registration."""
import argparse
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

import numpy as np


def local(name):
    path = Path(__file__).with_name(name + '.py')
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


G = local('3f95_r262_6c751_frozen_gram')
N, S, T, I, rat = G.N, G.S, G.T, G.I, G.rat


def plus(a, b):
    return [left + right for left, right in zip(a, b)]


def magnitude(z):
    return I(np.maximum(np.abs(z.l), np.abs(z.h)))


def radial_vector(space, q, qp, qpp, angle):
    controls = space.temporal(0, 0)
    rows = [space.radial(x, controls) for x in q]
    value, first, second = [T.stack(part) for part in zip(*rows)]
    return T.jets((value, first * qp, second * qp.square() + first * qpp), angle)


def interval_pair(z):
    return [float(z.l), float(z.h)]


class Area:
    def __init__(self, exterior, field, phase, angles, arc):
        self.native = N.Shape(exterior, arc, field.controls)
        c = self.native.correct.exact
        w = G.pweights(len(c) - 1, phase)
        w0 = G.pweights(len(c) - 1, Q())
        self.base = N.PeriodicSpace(sum(x * y for x, y in zip(w0, c))[None, ...])
        self.change = N.PeriodicSpace(sum((x - a) * y for x, a, y in zip(w, w0, c))[None, ...])
        self.n = angles
        self.az = G.M.table(angles, self.native.c.ks)
        self.correct_az = G.M.table(angles, self.base.ks)
        self.cn = G.M.trig(angles, 3, True)
        self.sn = G.M.trig(angles, 3, False)
        # The radial and angular derivatives have Cartesian degree at most
        # the position degree. The explicit extra slot is conservative
        # for any conversion between Cartesian and cylindrical components.
        self.det_degree = 4 * (1 + max(4, max(self.base.ks), max(self.native.c.ks)))
        self.power = (angles - 1) // self.det_degree
        if self.power < 4:
            raise ValueError('too few angles to enclose the square-root quadrature')
        self.norm = I(1) - (S.D.PI * int(self.det_degree) / angles).square() / 2
        if float(self.norm.l) <= 0:
            raise ValueError('angular norming factor is nonpositive')

    def batch(self, j, sub, centered=True):
        raw, q, qp, qpp, _ = self.native.native(j, sub, self.az, self.cn, self.sn)
        qp, qpp = N.expand(qp), N.expand(qpp)
        init = radial_vector(self.base, q, qp, qpp, self.correct_az)
        change = radial_vector(self.change, q, qp, qpp, self.correct_az)
        if j in (6, 7):
            # First remove the four localized Frenet disks. Their absolute
            # integrated contribution is added once after the radial sum.
            x = S.rows([S.box(a, b) for a, b in sub])
            radius = 1 + x / 50
            raw[1] = (rat(Q(1, 50)), I(0), I(0))
            raw[2] = (I(0), radius, I(0))
            raw[3] = (I(0), I(0), I(0))
            raw[4] = (I(0), rat(Q(1, 50)), I(0))
        v, u = plus(raw[1], init[1]), plus(raw[2], init[2])
        dv, du = change[1:3]
        normal0 = S.cross(v, u)
        dn = plus(plus(S.cross(v, du), S.cross(dv, u)), S.cross(dv, du))
        normal1 = plus(normal0, dn)
        det0 = S.norm2(normal0)
        det1 = S.norm2(normal1)
        if min(np.min(det0.l), np.min(det1.l)) <= 0:
            raise ArithmeticError('subdivide a radial interval with a nonpositive area box')
        initial = det0.sqrt()
        difference = (2 * S.dot(normal0, dn) + S.norm2(dn)) / (initial + det1.sqrt())

        # lambda is an arbitrary positive literal, fixed on each radial slab.
        # The midpoint of the observed determinant range gives a convenient scale.
        lower = np.minimum(np.min(det0.l, axis=1), np.min(det1.l, axis=1))
        upper = np.maximum(np.max(det0.h, axis=1), np.max(det1.h, axis=1))
        lam = I((lower + (upper - lower) / 2)[:, None])
        r = np.maximum(np.max(magnitude(det0 / lam - 1).h, axis=1),
                       np.max(magnitude(det1 / lam - 1).h, axis=1))
        r = I(r[:, None]) / self.norm
        if np.max(r.h) >= 1:
            raise ArithmeticError('determinant scale requires a smaller radial cell')
        # sqrt(1+z) has absolute Taylor coefficients <=1. The truncated
        # polynomial integrates exactly on this angular grid. Both the mean
        # and the node average of the omitted series cost at most one tail.
        tail = lam.sqrt() * S.powi(r, int(self.power + 1)) / (1 - r)
        err = I(-tail.h, tail.h)
        area0 = G.M.mean(initial) + 2 * err
        delta = G.M.mean(difference) + 4 * err
        if centered and any(a != b for a, b in sub):
            mid = [((l + h) / 2, (l + h) / 2) for l, h in sub]
            a_mid, d_mid, _ = self.batch(j, mid, centered=False)
            a = plus(raw[3], init[3])
            mixed = plus(raw[4], init[4])
            da, dm = change[3:5]
            normal_v = plus(S.cross(a, u), S.cross(v, mixed))
            dn_v = plus(plus(plus(S.cross(da, u), S.cross(a, du)), S.cross(da, du)),
                        plus(plus(S.cross(dv, mixed), S.cross(v, dm)), S.cross(dv, dm)))
            a_prime = S.dot(normal0, normal_v) / initial
            d_prime = (S.dot(normal_v, dn) + S.dot(normal1, dn_v)
                       - a_prime * difference) / det1.sqrt()
            width = S.rows([rat(h - l) for l, h in sub])
            def integrate_center(point, deriv, old, angular_error):
                slope = G.M.mean(deriv)
                spread = I(slope.h) - I(slope.l)
                bound = width * spread / 8
                est = point + I(-bound.h, bound.h) + angular_error
                low = np.maximum(est.l, old.l)
                high = np.minimum(est.h, old.h)
                if np.any(low > high):
                    raise ArithmeticError('inconsistent radial integral enclosures')
                return I(low, high)
            area0 = integrate_center(a_mid, a_prime, area0, 2 * err)
            delta = integrate_center(d_mid, d_prime, delta, 4 * err)
        lip = 0.
        if j in (6, 7):
            for vj, uj in [(v, u), (plus(v, dv), plus(u, du))]:
                trace = 2500 * S.norm2(vj) + S.norm2(uj) / radius.square()
                lip = max(lip, float((I(np.max(trace.h)) / self.norm).sqrt().h))
        return area0, delta, lip


def clamped_seams(exterior, field, arc):
    count, times = 288, 48
    obj = G.Gram(exterior, arc, field, count, times)
    start = obj.half_order - 1
    gain = rat(Q('1.2272717964759067'))
    error = rat(obj.endpoint_error)
    best = None
    for chart in range(6):
        for v in (Q(0), Q(1)):
            raw, e, g = obj.intervals(chart, [(v, v)], False)
            selection = slice(start, start + times + 1)
            a, b, c = [p[selection] / scale for p, scale in zip(raw, (e, (e*g).sqrt(), g))]
            for x, y in [(0, 1), (1, 0), (1, 1), (1, -1), (2, 1), (2, -1),
                         (1, 2), (1, -2), (3, 1), (3, -1), (1, 3), (1, -3)]:
                ray = (x*x*a + 2*x*y*b + y*y*c) / (x*x + y*y)
                for sign in (-1, 1):
                    lower = ((sign*ray - error) / gain).l[:, 0]
                    kt, ku = np.unravel_index(np.argmax(lower), lower.shape)
                    val = float(lower[kt, ku])
                    if best is None or val > best['strain_lower']:
                        best = dict(strain_lower=val, chart=chart, local_parameter=str(v),
                            rotating_angular_turns=str(Q(int(ku),count)),
                            phase_fraction=str(Q(int(kt),times)), direction=[x,y], sign=sign)
    return best


def run(args):
    field = N.D.load_field(args.factory, args.exterior, args.reference, args.discovery)
    if (field.physical != '56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e'
            or field.original.metric_id != G.OWN or N.D.rank.file_sha(args.discovery) != G.ARCH):
        raise ValueError('R453 area enclosure requires the literal canonical object')
    print(json.dumps(dict(stage='fixed-two-jet-seam-strain-witness', physical=field.physical,
                          fixed_metric=field.original.metric_id,
                          witness=clamped_seams(args.exterior, field, args.arc)),
                     allow_nan=False), flush=True)
    if args.seams_only:
        return
    phase = Q(args.phase)
    if not 0 <= phase <= 1 or args.radial < 16:
        raise ValueError('invalid physical phase or radial partition')
    model = Area(args.exterior, field, phase, args.angles, args.arc)
    cuts = sorted({Q(i, args.radial) for i in range(args.radial + 1)}
                  | {S.d, Q(1, 10), Q(21, 100), Q(1, 4), Q(1, 2),
                     Q(706, 1000), Q(3, 4), Q(906, 1000)})
    initial_parts, delta_parts = [], []
    for j in range(8):
        initial, change, lip = I(0), I(0), 0.
        groups = {}
        for a, b in zip(cuts, cuts[1:]):
            groups.setdefault((b <= S.d, b <= Q(21, 100),
                               a >= Q(706, 1000) and b <= Q(906, 1000)), []).append((a, b))
        for rows in groups.values():
            for k in range(0, len(rows), 6):
                sub = rows[k:k + 6]
                a0, ad, bound = model.batch(j, sub)
                lip = max(lip, bound)
                for i, (l, h) in enumerate(sub):
                    initial = initial + rat(h - l) * a0[i, 0]
                    change = change + rat(h - l) * ad[i, 0]
        if j in (6, 7):
            # Areas throughout are divided by 2pi. In the planar material
            # metric a disk occupies at most pi*(.0099)^2.
            eta = rat(Q(696, 10**6))
            disks = 3 if j == 6 else 1
            budget = disks * rat(Q(99, 10000)**2 / 2) * (2 * I(lip) * eta + eta.square())
            error = I(-budget.h, budget.h)
            initial = initial + error
            change = change + 2 * error
        if initial.l <= 0:
            raise ArithmeticError('nonpositive lower bound for the initial area')
        initial_parts.append(initial)
        delta_parts.append(change)
        print(json.dumps(dict(piece=j, area_over_2pi=interval_pair(initial),
                              change_over_2pi=interval_pair(change)), allow_nan=False), flush=True)
    chart_initial = [initial_parts[j] for j in range(6)]
    chart_change = [delta_parts[j] for j in range(6)]
    for chart, extra in [(1, 6), (4, 7)]:
        chart_initial[chart] = chart_initial[chart] + initial_parts[extra]
        chart_change[chart] = chart_change[chart] + delta_parts[extra]
    total = sum(delta_parts, I(0)) / sum(initial_parts, I(0))
    print(json.dumps(dict(stage='whole-R453-registration-invariant-area-change',
          physical=field.physical, metric=field.original.metric_id, phase=str(phase),
          charts=[interval_pair(d / s) for d, s in zip(chart_change, chart_initial)],
          total=interval_pair(total), whole_reparametrization_strain_lower=max(0., float(total.l), -float(total.h)),
          radial_rows=len(cuts)-1, angle_nodes=args.angles, determinant_degree=int(model.det_degree),
          square_root_taylor_degree=int(model.power)), allow_nan=False), flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    for key in ('factory', 'exterior', 'reference', 'discovery'):
        p.add_argument('--' + key, type=Path, required=True)
    p.add_argument('--phase', default='1')
    p.add_argument('--seams-only', action='store_true')
    p.add_argument('--radial', type=int, default=512)
    p.add_argument('--angles', type=int, default=2048)
    p.add_argument('--arc', type=int, default=16000)
    run(p.parse_args())
