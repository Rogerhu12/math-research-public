"""Close the exact moving-frame annulus with its analytic angular boundary jets.

The central return interpolates the boundary departure from revolution in signed
meridian arclength. Its value and its two radial derivatives retain their exact
angular functions from the moving frame. The exterior extension reflects only
the actual protected shoulder trace before returning to the selected exterior.
"""
import argparse
from functools import lru_cache
from importlib import import_module
import hashlib
import json
import shutil
import tempfile
import zipfile
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly

B = import_module('3f95_strong_waist_finite_wing_closed_return')
F = import_module('3f95_strong_waist_straight_foot_wing')
T = import_module('3f95_strong_waist_reflected_trace_exterior')
D, R, S, C = B.D, B.R, B.S, B.C
sg = B.sg


def stream_hash(stream):
    digest = hashlib.sha256()
    for part in iter(lambda: stream.read(1 << 20), b''):
        digest.update(part)
    return digest.hexdigest()


class StoredFoot:
    def __init__(self, path, cached=None):
        with path.open('rb') as archive:
            self.sha = stream_hash(archive)
        with np.load(path, allow_pickle=False) as meta:
            self.g = str(meta['g'])
            self.divisor = int(meta['radial_divisor'])
            self.last = int(meta['last'])
            self.modes = int(meta['modes'])
            self.time_degree = int(meta['time_degree'])
            if str(meta['kind']) != 'straight-after-3/50' or self.g != F.W.TARGET:
                raise ValueError('physical field kind or target')
        self.v = F.W.uniform_knots(self.divisor, self.last)
        with zipfile.ZipFile(path) as archive, archive.open('c.npy') as member:
            if cached is None:
                self.scratch = tempfile.TemporaryDirectory(dir=path.parent)
                cached = Path(self.scratch.name)/'c.npy'
                with cached.open('wb') as out:
                    shutil.copyfileobj(member, out, 1 << 20)
            else:
                with cached.open('rb') as raw:
                    if stream_hash(raw) != stream_hash(member):
                        raise ValueError('cached coefficients differ from physical field')
        self.c = np.load(cached, mmap_mode='r', allow_pickle=False)
        shape = (self.time_degree+1, self.last+1, 3, self.modes+1, 3)
        if self.c.shape != shape or self.c.dtype != np.complex128 or np.any(self.c[:,0]):
            raise ValueError('coefficient layout or incoming two-jet')


class Family(B.Family):
    def __init__(self, field, exterior, profile=1, offset=1., cut=.82, cache=None):
        self.wing = StoredFoot(field, cache)
        self.old = R.Parent(exterior)
        self.original, self.m, self.rb = self.old.original, self.old.m, self.old.rb
        self.flat, self.rf, self.width, self.bs = self.m.flat, self.m.rf, self.m.width, self.m.bs
        self.cut = float(cut)
        self.offset = float(offset)
        self.H = self.old.e.collar.height
        if self.original.metric_id != self.wing.g or not .06 <= self.cut <= self.wing.v[-1]:
            raise ValueError('different target or cut')
        self.sa = B.reg.arclength(self.cut) - B.reg.arclength(1.)
        self.signed = self
        self.profile = T.PROFILES[profile]
        self.identity = dict(wing=self.wing.sha, wing_source=C.sha(F.__file__),
            edge_source=C.sha(T.__file__), assembly_source=C.sha(B.__file__),
            source=C.sha(__file__), exterior=self.old.identity, g=self.original.metric_id,
            reflected_trace=[q.hex() for q in self.profile], centroid_angles=36,
            axial_offset=self.offset.hex(), cut=self.cut.hex())
        self.physical = S.identity(self.identity)

    @lru_cache(maxsize=2)
    def phase(self, h):
        return B.Local(self.wing, h), D.R.B.state(h)

    @lru_cache(maxsize=8)
    def frame(self, h, angle):
        return F.Foot(self.phase(h)[1], np.frombuffer(angle, dtype=np.float64))

    def foot_angle(self, x, u, h):
        if x >= .06:
            return u
        v = np.array([x])
        rho = F.radius(v, F.F.shape(v)[0])[0][0, 0]
        gap = (rho - F.R0) * (rho + F.R0)
        state = self.phase(h)[1]
        theta = u.copy()
        low, high = u - np.pi / 2, u + np.pi / 2
        for _ in range(56):
            beta, derivative = state.frame(theta, False)
            root = np.sqrt(F.R0**2 + (1 + beta**2) * gap)
            distance = gap / (F.R0 + root)
            res = theta + np.arctan2(-beta * distance, F.R0 + distance) - u
            if np.max(abs(res)) < 1.5e-14:
                return theta
            jac = (F.R0 + distance * (1 + beta**2 - derivative)) / root
            low = np.where(res <= 0, theta, low)
            high = np.where(res >= 0, theta, high)
            nxt = theta - res / jac
            theta = np.where((nxt > low) & (nxt < high), nxt, (low + high) / 2)
        raise ArithmeticError('material angle inversion failed')

    def incoming(self, v, u, h):
        angles = u - h
        poly, _ = self.phase(h)
        rows = []
        for x in v:
            theta = self.foot_angle(float(x), angles, h)
            foot = self.frame(h, theta.tobytes())
            base, phi = foot.chart(np.array([x]))
            coeff = B.M.value(poly, float(x), theta)[:, None] + base
            raw = foot.world(foot.material(coeff, phi))[:, 0]
            rows.append(raw)
        result = np.stack(rows, axis=1) @ R.rotation(h).T
        result[0, ..., 2] += self.H
        return result

    def trace(self, u, h):
        # Values [radial order, angular order, angle, XYZ] in world coordinates.
        theta = u - h
        foot = self.frame(h, theta.tobytes())
        poly, _ = self.phase(h)
        n = np.arange(self.wing.modes + 1)
        weight = np.full(len(n), 2.)
        weight[0] = 1.
        wave = np.exp(1j * np.outer(theta, n)) * weight
        r, z = F.F.shape([self.cut])
        out = np.empty((3, 3, len(u), 3))
        for order, slot in enumerate((0, 1, 3)):
            a = poly(self.cut, order)
            y, yt, ytt = [(wave @ (a * (1j*n[:, None])**k)).real for k in range(3)]
            y[:, 0] += float(r[slot][0, 0]) - (F.R0 if order == 0 else 0.)
            y[:, 2] += float(z[slot][0, 0])
            omega = foot.omega(y)
            local = np.stack((y, yt + omega,
                              ytt + 2*foot.omega(yt) + foot.omega(omega) + foot.omega(y, True)))
            if order == 0:
                gamma_prime = np.broadcast_to([0., F.R0, 0.], y.shape)
                local[1] += gamma_prime
                local[2] += foot.omega(gamma_prime)
            world = np.einsum('uij,kuj->kui', foot.frame, local)
            if order == 0:
                world[0] += foot.p
                world[0, :, 2] += self.H
            out[order] = world @ R.rotation(h).T
        return out

    @lru_cache(maxsize=16)
    def dz(self, h):
        u = 2*np.pi*np.arange(36)/36 + h
        actual = self.trace(u, h)[0, 0, :, 2].mean()
        expected = self.original.old._data(2, np.array([self.cut]))[1][0]
        return float(self.offset * (expected - actual))

    def edge_at(self, u, h):
        a = self.trace(u, h)
        a[0, 0, :, 2] += self.dz(h)
        ref = self.original.old._data(2, np.array([self.cut]))
        er = np.column_stack((np.cos(u), np.sin(u), np.zeros_like(u)))
        et = np.column_stack((-np.sin(u), np.cos(u), np.zeros_like(u)))
        for i, j in enumerate((0, 4, 8)):
            a[i, 0] -= ref[j][0]*er
            a[i, 0, :, 2] -= ref[j+1][0]
            a[i, 1] -= ref[j][0]*et
            a[i, 2] += ref[j][0]*er
        q, qp = D.metric(self.cut)[1:3]
        a[1] /= q
        a[2] = (a[2] - qp*a[1])/q**2
        b = a*sg
        b[1] *= -1
        return BPoly.from_derivatives([self.sa, -self.sa], [a, b])

    reflected_trace = T.Family.reflected_trace

    def outside(self, j, x, u, h):
        z = self.old.six(j, x, u, h).copy()
        r, _, _, _, rx, _, _, _, rxx, *_ = self.original.old._data(j, x)
        shoulder = (r <= self.rb + 3e-15) if j in (1, 4) else np.zeros(len(x), bool)
        if np.any(shoulder):
            z[:, shoulder] = B.reg.reflection(self, j, x[shoulder], z[:, shoulder], .52)
        active = (~shoulder) & (r >= self.rb) & (r < self.rb + sum(self.profile[-2:]))
        if np.any(active):
            diff = self.reflected_trace(r[active], u, h, j < 3)
            diff = S.apply_radial(diff, rx[active], rxx[active])
            if j in (0, 5):
                v = 1-x[active] if j == 0 else x[active]
                gate = B.reg.smoothstep(v-.58, .34)
                if j == 0:
                    gate[1] *= -1
                diff = S.multiply(diff, gate)
            z[:, active] += diff
        gate = np.stack((np.ones_like(x), np.zeros_like(x), np.zeros_like(x)))
        if j in (0, 5):
            gate = B.reg.smoothstep(1-x if j == 0 else x, 1.)
            if j == 0:
                gate[1] *= -1
        for i,d in ((0,0),(1,1),(3,2)):
            z[i,:,:,2] += ((1 if j < 3 else -1)*self.dz(h)*gate[d])[:, None]
        return z

    def six(self, j, x, u, h=0.):
        x, u = np.atleast_1d(x), np.atleast_1d(u)
        h = float(h)
        if j not in range(6) or np.any(x < 0) or np.any(x > 1) or not 0 <= h <= np.pi/3:
            raise ValueError('material chart or phase range')
        if j not in (2, 3):
            return self.outside(j, x, u, h)
        v = x if j == 2 else 1-x
        keep = v <= self.cut
        z = np.empty((6, len(x), len(u), 3))
        if np.any(keep):
            p = self.incoming(v[keep], u, h)
            p[0,:,:,2] += self.dz(h)
            if j == 3:
                p *= sg
                p[[1,4]] *= -1
            z[:,keep] = p
        if np.any(~keep):
            baseline = self.revolution(v[~keep], u)
            if j == 3:
                baseline *= sg
                baseline[[1,4]] *= -1
            line, ds, dss = self.coord(j, x[~keep])
            p = self.edge_at(u, h)
            delta = np.stack([p(line, d)[:, k] for d,k in D.pairs])
            z[:,~keep] = baseline + S.apply_radial(delta, ds, dss)
        return z


def load_family(field, exterior):
    return Family(Path(field), Path(exterior))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('field', type=Path)
    p.add_argument('exterior', type=Path)
    p.add_argument('--cache', type=Path)
    p.add_argument('--profile', type=int, default=1)
    p.add_argument('--grid', type=int, nargs=3, default=(41,83,9))
    p.add_argument('--solve', type=Path)
    p.add_argument('--kind', choices=['outer','center'], default='outer')
    p.add_argument('--fit', type=int, nargs=4, default=[14,5,5,5])
    o = p.parse_args()
    f = Family(o.field, o.exterior, o.profile, cache=o.cache)
    print(json.dumps(dict(stage='exact-foot-closed', identity=f.identity, physical=f.physical,
                          seam=C.H.H.checks(f))), flush=True)
    C.complete(f, *o.grid)
    if o.solve:
        direct = import_module('3f95_strong_waist_constrained_return_direct')
        child = direct.solve(f, o.solve, o.kind, *o.fit, 2e-7)
        print(json.dumps(dict(stage='exact-foot-closed-child', physical=child.physical,
                parent=f.physical, archive=C.sha(o.solve),
                material=direct.W.material(*direct.W.witnesses(child)))), flush=True)
        C.complete(child, *o.grid)

