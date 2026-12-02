"""Actual Cartesian Gram solve for the complete marked-window input.

The reference is fixed once by exact-form circumferential arclength of R9009.
The one common 768-angle rule is an evaluator of that fixed integral target;
it is never recomputed from a candidate.  Each candidate keeps both actual
cuff two-jets and therefore the two marker windows and the outer witness.
"""
import argparse
import hashlib
import importlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import LinearOperator, lsmr

from reference_audit import Field, dot, radial_metric, rot


class WindowField(Field):
    def __init__(self, source):
        super().__init__(source)
        self.window = importlib.import_module('inner_window_curve')
        self.cache = {}

    def window_delta(self, u):
        key = u.tobytes()
        if key in self.cache:
            return self.cache[key]
        C = self.window
        v = np.mod(u, C.L)
        xx = (v-C.L/2)/C.half_gap
        active = abs(xx) < 1
        f, f1 = np.zeros_like(u), np.zeros_like(u)
        x = xx[active]
        exp = np.exp(1-1/(1-x*x))
        f[active] = x*exp
        f1[active] = exp*(1-2*x*x/(1-x*x)**2)/C.half_gap
        normal = np.exp(1j*(u+C.b*f))
        curve = [C.curve(u), 1j*C.p*normal, -C.p*(1+C.b*f1)*normal]
        old = super().jets(np.array([0.]), u)
        ans = []
        for val, j in zip(curve, (old[0], old[2], old[5])):
            d = val*np.exp(-1j*u)-(j[0, :, 0]+1j*j[0, :, 1])
            ans.append(np.stack((d.real, d.imag, 0*d.real), axis=-1))
        self.cache[key] = ans
        return ans

    def jets(self, y, u):
        ans = list(super().jets(y, u))
        d0, d1, d2 = self.window_delta(u)
        t = np.clip(y/.4, 0., 1.)
        chi = (1-t)**3*(1+3*t+6*t*t)
        chi1 = -30*t*t*(1-t)**2/.4
        chi2 = -60*t*(1-t)*(1-2*t)/.4**2
        for k, w, d in zip(range(7), (chi, chi1, chi, chi2, chi1, chi, chi2),
                           (d0, d0, d1, d0, d1, d2, d1)):
            ans[k] = ans[k]+w[:, None, None]*d[None, :, :]
        return tuple(ans)


class FixedReference:
    def __init__(self, field, order=768):
        self.field = field
        self.order = order
        self.u = 2*np.pi*np.arange(order)/order

    def evaluate(self, y, u):
        full = self.field.jets(y, self.u)
        moments, warp, _ = radial_metric(full, True)
        e, g = moments[:2]
        v, w, wy = full[1], full[2], full[4]
        speed = np.sqrt(dot(w, w))
        sy = dot(w, wy)/speed
        av = speed.mean(axis=1)[:, None]
        avy = sy.mean(axis=1)[:, None]
        q = sy/av-speed*avy/av**2
        coeff = np.fft.rfft(q, axis=1)/self.order
        coeff[:, 0] = 0
        k = np.arange(1, coeff.shape[1])
        primitive = coeff[:, 1:]/(1j*k[None, :])
        weights = np.full(len(k), 2.)
        weights[-1] = 1.
        phase = np.exp(1j*k[:, None]*u[None, :])-1
        Uy = np.real((primitive*weights[None, :])@phase)
        base = self.field.jets(y, u)
        Uu = np.sqrt(dot(base[2], base[2]))/av
        # The formulas evaluate the same complete reference on every grid.
        return base, e, g, Uu, Uy/Uu


def angular(u, modes):
    desc = [(0, c, 0) for c in range(3)]
    desc += [(3*m, c, p) for m in range(1, modes+1) for c in range(3) for p in (0, 1)]
    plain = []
    for derivative in range(3):
        arr = np.zeros((len(u), len(desc), 3))
        for k, (m, c, p) in enumerate(desc):
            if m:
                angle = m*u+derivative*np.pi/2
                arr[:, k, c] = m**derivative*(np.sin(angle) if p else np.cos(angle))
            elif not derivative:
                arr[:, k, c] = 1.
        plain.append(arr)
    return desc, (plain[0], plain[1]+rot(plain[0]),
                  plain[2]+2*rot(plain[1])+rot(rot(plain[0])))


class Grid:
    def __init__(self, reference, knots, modes, y, u, label):
        self.y, self.u, self.label = y, u, label
        n = len(knots)-6
        spline = BSpline(knots, np.eye(n), 5)
        self.B = [spline(y, nu=d)[:, 3:-3] for d in range(3)]
        self.desc, self.A = angular(u, modes)
        self.base, e, g, uu, t = reference.evaluate(y, u)
        self.ev, self.eu, self.t = np.sqrt(e), uu*np.sqrt(g), t
        self.e, self.g = e, g
        self.shape = self.B[0].shape[1], len(self.desc)
        self.npoints = len(y)*len(u)

    def change(self, c, dy, du):
        return np.einsum('yk,ukc->yuc', self.B[dy]@c, self.A[du], optimize=True)

    def state(self, c, geometry=False):
        v = self.base[1]+self.change(c, 1, 0)
        w = self.base[2]+self.change(c, 0, 1)
        P = (v-w*self.t[:, :, None])/self.ev[:, :, None]
        Q = w/self.eu[:, :, None]
        r = np.stack((dot(P, P)-1, np.sqrt(2)*dot(P, Q), dot(Q, Q)-1), axis=-1)
        norm = abs(r[:, :, 0]+r[:, :, 2])/2+np.sqrt((r[:, :, 0]-r[:, :, 2])**2/4+r[:, :, 1]**2/2)
        record = dict(gram=float(norm.max()), rms=float(np.sqrt(np.mean(r*r))), label=self.label)
        if geometry:
            x = self.base[0]+self.change(c, 0, 0)
            a = self.base[3]+self.change(c, 2, 0)
            b = self.base[4]+self.change(c, 1, 1)
            cc = self.base[5]+self.change(c, 0, 2)
            cross = np.cross(v, w)
            area = np.linalg.norm(cross, axis=-1)
            normal = cross/area[:, :, None]
            E, F, G = dot(v, v), dot(v, w), dot(w, w)
            L, M, N = dot(normal, a), dot(normal, b), dot(normal, cc)
            Kg = (L*N-M*M)/area**2
            H = (L*G-2*M*F+N*E)/(2*area**2)
            kmax = abs(H)+np.sqrt(np.maximum(0, H*H-Kg))
            record.update(curvature=float(kmax.max()), area=float(area.min()),
                          diameter_observation=float(2*np.linalg.norm(x, axis=-1).max()))
        return r, P, Q, norm, record

    def forward(self, c, P, Q):
        v, w = self.change(c, 1, 0), self.change(c, 0, 1)
        dp = (v-w*self.t[:, :, None])/self.ev[:, :, None]
        dq = w/self.eu[:, :, None]
        return np.stack((2*dot(P, dp), np.sqrt(2)*(dot(Q, dp)+dot(P, dq)), 2*dot(Q, dq)), axis=-1)

    def reverse(self, r, P, Q):
        dp = 2*r[:, :, 0, None]*P+np.sqrt(2)*r[:, :, 1, None]*Q
        dq = np.sqrt(2)*r[:, :, 1, None]*P+2*r[:, :, 2, None]*Q
        dv = dp/self.ev[:, :, None]
        dw = -self.t[:, :, None]*dv+dq/self.eu[:, :, None]
        jv = np.einsum('yuc,ukc->yk', dv, self.A[0], optimize=True)
        jw = np.einsum('yuc,ukc->yk', dw, self.A[1], optimize=True)
        return self.B[1].T@jv+self.B[0].T@jw


def run(args):
    field = WindowField(args.source)
    reference = FixedReference(field, args.reference_order)
    knots = np.r_[np.zeros(6), np.arange(1, args.spans)/args.spans, np.ones(6)]
    rules = [(129, 96, .37, .0), (197, 128, .61, .29), (271, 144, .19, .43)]
    if args.small:
        rules = [(73, 72, .37, .0), (101, 84, .61, .29)]
    grids = []
    for ny, nu, sy, su in rules:
        y = np.unique(np.r_[0., (np.arange(ny)+sy)/ny, .4, .5, 1.])
        u = 2*np.pi*(np.arange(nu)+su)/nu
        grids.append(Grid(reference, knots, args.modes, y, u, f'{ny}x{nu}-{sy}-{su}'))
    shape = grids[0].shape
    c = np.zeros(shape)
    if args.parent:
        raw = np.load(args.parent)
        assert np.array_equal(raw['knots'], knots) and np.array_equal(raw['desc'], grids[0].desc)
        c = raw['coeff'].copy()
    diagonal = np.zeros(shape)
    for g in grids:
        p = np.mean(g.A[0]**2, axis=(0, 2))
        q = np.mean(g.A[1]**2, axis=(0, 2))
        diagonal += ((g.B[1]**2/g.e).mean(axis=0)[:, None]*p[None, :]
                     +(g.B[0]**2/g.g).mean(axis=0)[:, None]*q[None, :])/len(grids)
    scaling = 1/np.sqrt(np.maximum(diagonal, 1e-12))

    def observe(c):
        rows = [g.state(c, True)[-1] for g in grids]
        return rows, max(r['gram'] for r in rows), max(r['curvature'] for r in rows)

    rows, peak, curvature = observe(c)
    print(json.dumps(dict(initial=rows, variables=int(c.size), target='R9009 fixed registered mean', reference_order=args.reference_order)), flush=True)
    for step in range(args.steps):
        states = [g.state(c) for g in grids]
        weights = [np.sqrt((1+(s[3]/max(.35*peak, 1e-10))**2)/(len(grids)*g.npoints))[:, :, None]
                   for g, s in zip(grids, states)]
        lengths = [3*g.npoints for g in grids]
        def mv(z):
            dc = z.reshape(shape)*scaling
            return np.concatenate([(g.forward(dc, s[1], s[2])*w).ravel() for g, s, w in zip(grids, states, weights)])
        def rmv(z):
            ret = np.zeros(shape);start = 0
            for g, s, w, n in zip(grids, states, weights, lengths):
                rr = z[start:start+n].reshape(len(g.y), len(g.u), 3)*w
                ret += g.reverse(rr, s[1], s[2]);start += n
            return (ret*scaling).ravel()
        op = LinearOperator((sum(lengths), c.size), matvec=mv, rmatvec=rmv)
        rhs = -np.concatenate([(s[0]*w).ravel() for s, w in zip(states, weights)])
        if step == 0:
            rng = np.random.default_rng(715)
            z = rng.normal(size=c.size);z /= np.linalg.norm(z)
            w = rng.normal(size=sum(lengths));w /= np.linalg.norm(w)
            lhs, right = float(mv(z)@w), float(z@rmv(w))
            h = 1e-7
            cp, cm = c+h*z.reshape(shape)*scaling, c-h*z.reshape(shape)*scaling
            fd = np.concatenate([((g.state(cp)[0]-g.state(cm)[0])/(2*h)*wt).ravel() for g, wt in zip(grids, weights)])
            print(json.dumps(dict(adjoint_relative=abs(lhs-right)/max(abs(lhs), abs(right), 1e-30), jvp_relative=float(np.linalg.norm(fd-mv(z))/np.linalg.norm(mv(z))))), flush=True)
        solve = lsmr(op, rhs, damp=args.ridge, atol=args.tol, btol=args.tol, maxiter=args.iterations)
        direction = solve[0].reshape(shape)*scaling
        print(json.dumps(dict(linear_step=step+1, iterations=int(solve[2]), residual=float(solve[3]), normal_residual=float(solve[4]), direction_norm=float(np.linalg.norm(direction)))), flush=True)
        accepted = False
        for alpha in (1., .5, .25, .125, .0625, .03125, .015625):
            trial = c+alpha*direction
            report, p, k = observe(trial)
            area = min(r['area'] for r in report)
            D = max(r['diameter_observation'] for r in report)
            if p < peak*(1-1e-9) and k < args.curvature and area > .05 and D < 1.30:
                c, peak, curvature = trial, p, k
                path = args.output.with_name(args.output.stem+f'-{step+1}.npz')
                np.savez(path, coeff=c, knots=knots, desc=np.asarray(grids[0].desc), reference_order=args.reference_order)
                print(json.dumps(dict(accepted=step+1, alpha=alpha, grids=report, coeff_sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest(), archive_sha=hashlib.sha256(path.read_bytes()).hexdigest())), flush=True)
                accepted = True
                break
            print(json.dumps(dict(rejected=step+1, alpha=alpha, gram=p, curvature=k, area=area, diameter=D)), flush=True)
        if not accepted:
            break
    np.savez(args.output, coeff=c, knots=knots, desc=np.asarray(grids[0].desc), reference_order=args.reference_order)
    print(json.dumps(dict(final_coeff_sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest(), final=observe(c)[0])), flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--source', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--parent', type=Path)
    p.add_argument('--spans', type=int, default=24)
    p.add_argument('--modes', type=int, default=5)
    p.add_argument('--steps', type=int, default=4)
    p.add_argument('--iterations', type=int, default=140)
    p.add_argument('--tol', type=float, default=3e-8)
    p.add_argument('--ridge', type=float, default=.001)
    p.add_argument('--curvature', type=float, default=7.8)
    p.add_argument('--reference-order', type=int, default=768)
    p.add_argument('--small', action='store_true')
    run(p.parse_args())
