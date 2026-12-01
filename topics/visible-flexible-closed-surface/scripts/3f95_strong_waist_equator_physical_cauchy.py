"""A physical Cauchy two-jet on the moving equator of the registered R447 return.

The meridian direction follows the binormal of the actual closed space curve.
The second meridian derivative is prescribed by Gauss and the target connection.
Both jets are extended by one C2 position on the two sides of the equator.
"""
import argparse
import json
from functools import lru_cache
from importlib import import_module
from pathlib import Path

import numpy as np

C = import_module('3f95_strong_waist_equator_complete_metric')
E = import_module('3f95_strong_waist_return_small_edge')


def cross(a, b):
    return np.stack((np.cross(a[0], b[0]),
                     np.cross(a[1], b[0]) + np.cross(a[0], b[1]),
                     np.cross(a[2], b[0]) + 2*np.cross(a[1], b[1]) + np.cross(a[0], b[2])))


def dot(a, b):
    return C.product(a, b).sum(axis=-1)


def normalized(a):
    return C.product(a, C.power(dot(a, a), -.5)[..., None])


def radial_weights(s, width):
    t = s / width
    v = 1 - t*t
    w = np.array([v**3, -6*t*v*v/width, (-6*v*v+24*t*t*v)/width**2])
    return C.product(np.array([s, 1., 0.]), w), C.product(np.array([s*s/2, s, 1.]), w)


class Family:
    def __init__(self, parent, width=.32):
        if parent.physical != C.BASE or not 0 < width <= 1:
            raise ValueError('unexpected moving curve or support')
        self.base, self.belt = parent, float(width)
        self.original, self.m, self.rb = parent.original, parent.m, parent.rb
        self.flat, self.rf, self.width, self.bs = self.m.flat, self.m.rf, self.m.width, self.m.bs
        self.gamma = {}
        for j, x0 in ((0, 0.), (5, 1.)):
            g, gamma, kg = self.original.geometry(j, np.array([x0]), np.array([0.]))
            self.e = np.sqrt(g[0, 0, 0, 0])
            self.kg = float(kg[0, 0])
            self.gamma[j] = float(gamma[0, 0, 0, 0])
            if abs(g[0, 0, 0, 1]) > 1.e-12 or abs(gamma[0, 0, 0, 1]) > 1.e-12:
                raise ValueError('the equatorial target needs a mixed coordinate')
        self.identity = dict(parent=parent.physical, target=self.original.metric_id,
                             source=C.D.C.sha(__file__), width=self.belt.hex(),
                             construction='space-curve binormal and full intrinsic Gauss acceleration')
        self.physical = C.D.S.identity(self.identity)

    @lru_cache(maxsize=31)
    def traces(self, j, h):
        # The underlying moving Cartesian position and its radial derivatives
        # on this circle have frequencies at most 13, before the material inverse.
        u = 2*np.pi*np.arange(64)/64
        values = self.base.base.six(j, [float(j == 5)], u, h)[[1, 2, 3, 5], 0]
        c = np.fft.rfft(values, axis=1)[:, :14]/64
        c[:, 1:] *= 2
        return c

    def correction(self, j, u, h):
        th, th1, th2 = self.base.coordinate(u, h)
        c = self.traces(j, h)
        k = np.arange(c.shape[1])
        basis = np.exp(1j*np.outer(th, k))
        jets = np.stack([np.einsum('nk,zkd->znd', basis*(1j*k)**i, c).real
                         for i in range(4)], axis=1)
        v, tangent, accel, second = jets[:, :3]
        third = jets[3, 1:4]
        area = cross(tangent, second)
        binormal = normalized(area)
        n = cross(binormal, normalized(tangent))
        # n is orthogonal to the binormal. Dotting the derivative of the
        # normalized cross product with it removes the norm derivative.
        bprime_n = C.product(dot(n, cross(tangent, third)), C.power(dot(area, area), -.5))
        ell = self.e**2*C.product(self.kg*dot(tangent, tangent)+C.product(bprime_n, bprime_n),
                                 C.power(dot(n, second), -1))
        new_v = self.e*binormal
        new_a = C.product(ell[..., None], n) + self.gamma[j]*new_v
        def pull(q):
            y, dy, ddy = q
            return np.stack((y, dy*th1[:, None], ddy*th1[:, None]**2+dy*th2[:, None]))
        return pull(new_v-v), pull(new_a-accel)

    def six(self, j, x, u, h=0.):
        x, u = np.atleast_1d(x), np.atleast_1d(u)
        z = self.base.six(j, x, u, h)
        if j not in (0, 5):
            return z
        s = x-float(j == 5)
        active = np.flatnonzero(abs(s) < self.belt)
        if len(active) == 0:
            return z
        q1, q2 = self.correction(j, u, h)
        for i in active:
            for f, q in zip(radial_weights(float(s[i]), self.belt), (q1, q2), strict=True):
                z[:, i] += np.stack((f[0]*q[0], f[1]*q[0], f[0]*q[1],
                                     f[2]*q[0], f[1]*q[1], f[0]*q[2]))
        return z


def load_family(field, exterior, first, second, width=.32):
    f = E.parent(Path(field), Path(exterior), [Path(first), Path(second)])
    return Family(C.M.Family(C.M.S.Family(f)), width)


def observed(f, nr, nu, nt):
    u = 2*np.pi*(np.arange(nu)+.317)/nu
    peak = np.zeros((2, 2))
    errors = np.zeros((2, 5))
    signal = np.zeros(2)
    continuity = np.zeros(6)
    signed = [np.inf, -np.inf]
    phases = np.linspace(0., np.pi/3, nt)
    for h in phases:
        corrections = f.correction(0, u, float(h))
        signal = np.maximum(signal, [np.linalg.norm(q[0], axis=-1).max() for q in corrections])
        seam = [f.six(j, [float(j == 5)], u, h) for j in (0, 5)]
        # The meridian arc coordinate has dτ/dx=e at the circle and
        # τ_xx/τ_x=Γ^x_xx. Compare both true two-jets in that coordinate.
        for j, z in zip((0,5), seam, strict=True):
            z[3] = (z[3]-f.gamma[j]*z[1])/f.e**2
            z[[1,4]] /= f.e
        cross_seam = seam[0]-seam[1]
        continuity = np.maximum(continuity, np.abs(cross_seam).max(axis=(1,2,3)))
        for j in (0, 5):
            dist = f.belt*np.unique(np.r_[0., np.linspace(.002, .998, nr), 1.])
            x = dist if j == 0 else 1-dist
            g, _, kg = f.original.geometry(j, x, u)
            for i, body in enumerate((f.base, f)):
                z = body.six(j, x, u, float(h))
                gram, curv = C.M.S.O.measure(z, g)
                peak[i] = np.maximum(peak[i], [gram.max(), abs(curv).max()])
                t = np.stack((z[1,0], z[2,0]), axis=1)
                rel = np.linalg.inv(np.linalg.cholesky(g[0]))
                res = rel @ (t @ t.swapaxes(-1, -2)) @ rel.swapaxes(-1,-2) - np.eye(2)
                errors[i] = np.maximum(errors[i], [abs(res[:,0,0]).max(), abs(res[:,0,1]).max(),
                        abs(res[:,1,1]).max(), abs((z[1,0]*z[5,0]).sum(axis=-1)).max(),
                        abs(curv[0].prod(axis=-1) - kg[0]).max()])
                if i:
                    signed[0] = min(signed[0], curv[0].min())
                    signed[1] = max(signed[1], curv[0].max())
    fd = 0.
    for j, x in ((0,.073), (5,.967)):
        p = np.array([x]); a = u[:4]; t = .367
        z = f.six(j, p, a, t)
        step = 1.e-6
        dv = (f.six(j,p+step,a,t)-f.six(j,p-step,a,t))/(2*step)
        du = (f.six(j,p,a+step,t)-f.six(j,p,a-step,t))/(2*step)
        fd = max(fd, *(abs(e-r).max() for e,r in zip((dv[0],dv[1],dv[2],du[0],du[1],du[2]),
                                                    z[[1,3,4,2,4,5]],strict=True)))
    return dict(target=f.original.metric_id, physical=f.physical, parent=f.base.physical,
                width=f.belt, equatorial_target_K=f.kg, meridian_speed=f.e, gamma_xx_x=f.gamma,
                equatorial_components_before=errors[0].tolist(), equatorial_components_after=errors[1].tolist(),
                complete_belt_gram_curvature=peak.tolist(), equatorial_principal_range=signed,
                signal=signal.tolist(), seam=continuity.tolist(), finite_difference=fd, grid=[nr, nu, nt])


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    for key in ('field','exterior','first','second'):
        p.add_argument(key, type=Path)
    p.add_argument('--width', type=float, nargs='+', default=[.32])
    p.add_argument('--grid', type=int, nargs=3, default=[19,61,9])
    o = p.parse_args()
    base = load_family(o.field, o.exterior, o.first, o.second, o.width[0]).base
    for width in o.width:
        print(json.dumps(observed(Family(base, width), *o.grid)), flush=True)
