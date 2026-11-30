"""Intrinsic arclength and actual D2 end jets for the original R395 outer wall.

Native v increases from the upper shoulder through the outer equator to the
lower shoulder. The angular-mean metric is evaluated from the original R395
position and its six jets, including the D3 contribution to the target.
"""
from pathlib import Path
import hashlib
import importlib.util

import numpy as np
from scipy.interpolate import BPoly, CubicHermiteSpline


def module(name):
    path = Path(__file__).with_name(name + '.py')
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


D2 = module('3f95_r262_waist_twofold_amplitudes')
J = module('3f95_short_waist_complete_metric_jets')


class Arc:
    def __init__(self, panels):
        if panels < 32:
            raise ValueError('outer meridian table needs at least 32 panels')
        self.exact = J.Waist()
        v = np.unique(np.r_[np.linspace(0, 1, panels + 1), self.exact.m.width])
        nodes, weights = np.polynomial.legendre.leggauss(8)
        dv = np.diff(v)
        x = v[:-1, None] + dv[:, None] * (1 + nodes) / 2
        speed = self.exact.m.target(5, x.ravel())[0]**.5
        arc = np.r_[0., np.cumsum(dv * (speed.reshape(x.shape) @ weights) / 2)]
        h, f, fs, K = self.at_v(v)
        self.half = float(arc[-1])
        self.v0 = CubicHermiteSpline(arc, v, 1 / h)
        self.turn_slope = float(fs[-1])
        fs[-1] = 0.  # exact reflection symmetry at the outer equator
        self.profile = BPoly.from_derivatives(arc, np.stack([f, fs, -K*f], axis=1))
        self.arc0 = CubicHermiteSpline(v, arc, h)
        check = v[:-1] + .381 * dv
        s = self.arc0(check)
        hv, fv, fsv, kv = self.at_v(check)
        self.table_error = dict(f=float(max(abs(self.profile(s)-fv))),
                                fs=float(max(abs(self.profile(s,1)-fsv))),
                                K=float(max(abs(-self.profile(s,2)/self.profile(s)-kv))),
                                v=float(max(abs(self.v0(s)-check))))
        self.first_radius_turn = self.find_radius_turn()

    def find_radius_turn(self):
        from scipy.optimize import brentq
        model = self.exact.m
        def derivative(v):
            return float(J.H.terms(np.array([v]), model.bs[0], 1, model.rf, model.width)[1][0])
        v = np.linspace(0, 1, 257)
        roots = [brentq(derivative, a, b) for a,b in zip(v,v[1:]) if derivative(a)*derivative(b)<0]
        return [[float(a), float(self.arc0(a))] for a in roots]

    def at_v(self, v):
        metric, gamma, K = self.exact.geometry(5, np.atleast_1d(v), [0.])
        h = np.sqrt(metric[:,0,0,0])
        f = np.sqrt(metric[:,0,1,1])
        fs = gamma[:,0,1,1] * f / h
        return h, f, fs, K[:,0]

    def arguments(self, s):
        s = np.asarray(s)
        if np.any(s < -2e-12) or np.any(s > 2*self.half + 2e-12):
            raise ValueError('Cauchy front left the two outer charts')
        s = np.clip(s, 0., 2*self.half)
        return np.minimum(s, 2*self.half-s), np.where(s<=self.half, 1., -1.)

    def parts(self, s):
        t, sign = self.arguments(s)
        f = self.profile(t)
        return f, sign*self.profile(t, 1), -self.profile(t,2)/f

    def original(self, s):
        t, sign = self.arguments(s)
        _, f, fs, K = self.at_v(np.clip(self.v0(t), 0., 1.))
        return f, sign*fs, K


class Inlet:
    def __init__(self, amplitude, path):
        self.model = D2.model(amplitude)
        self.shoulder = self.model.Shoulder(path)
        self.amplitude = str(amplitude)
        self.archive = hashlib.sha256(Path(path).read_bytes()).hexdigest()
        self.end = float(self.shoulder.radii[-1])
        self.h = self.shoulder.metric.parts(self.end)[0]
        Eprime = self.shoulder.metric.E.deriv()(1.) / self.shoulder.metric.length
        self.hr = Eprime/(2*self.h)

    def table(self, u):
        """Actual end X, X_s, X_ss and the first two angular derivatives of each."""
        s = self.shoulder
        (gamma, e, a), Fourier = s.angles(u)
        dt = self.end - s.radii[0]
        table = np.empty((3, 3, len(u), 3))
        for j in range(3):
            rows = [gamma[j] + dt*e[j] + .5*dt**2*a[j], e[j] + dt*a[j], a[j]]
            x, xr, xrr = [row + (Fourier[j] @ s.co[-1,i]).real for i,row in enumerate(rows)]
            table[:,j] = [x, xr/self.h, xrr/self.h**2-xr*self.hr/self.h**3]
        return table


class Front:
    """Periodic tilted Cauchy coordinates (tau,u) with positive s_tau."""
    def __init__(self, length, tilt, phase):
        self.length, self.tilt, self.phase = length, tilt, phase
        if abs(tilt)*np.pi/length >= .9:
            raise ValueError('front derivative can approach zero')

    def jets(self, tau, u):
        k = np.pi / self.length
        q = k*tau
        c, d = np.cos(2*u-self.phase), np.sin(2*u-self.phase)
        w = self.tilt*np.sin(q)**2
        dw = self.tilt*k*np.sin(2*q)
        ddw = self.tilt*2*k*k*np.cos(2*q)
        return tau+w*c, 1+dw*c, -2*w*d, ddw*c, -2*dw*d, -4*w*c


def reference(table, s, p, q, pp, pq, qq):
    s, p, q = (np.asarray(x)[...,None] for x in (s,p,q))
    pp, pq, qq = (np.asarray(x)[...,None] for x in (pp,pq,qq))
    def val(j):
        return table[0,j]+s*table[1,j]+.5*s*s*table[2,j]
    V = table[1,0] + s*table[2,0]
    Vu = table[1,1]+s*table[2,1]
    A = table[2,0]
    return np.array([val(0), p*V, val(1)+q*V, p*p*A+pp*V,
                     p*Vu+p*q*A+pq*V, val(2)+2*q*Vu+q*q*A+qq*V])


ORDERS = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


class OuterField:
    """Clamped physical Fourier-Hermite correction to the actual inlet two-jet."""
    def __init__(self, path, inlet):
        self.inlet = inlet
        with np.load(path, allow_pickle=False) as f:
            if str(f['shoulder']) != inlet.archive or str(f['metric']) != 'R395-original-angular-mean':
                raise ValueError('foreign physical inlet or material metric')
            self.nodes, self.coeff = f['tau'], f['coeff']
            self.front = Front(float(f['length']), float(f['tilt']), float(f['phase']))
            if len(self.nodes)<2 or not np.all(np.diff(self.nodes)>0) or np.any(self.coeff[0]):
                raise ValueError('invalid physical correction or inlet two-jet')
        self.k = np.arange(self.coeff.shape[2])

    def stencil(self, u):
        waves = np.exp(1j*np.outer(u,self.k))
        waves[:,1:] *= 2
        return self.inlet.table(u), [waves*(1j*self.k)**j for j in range(3)]

    def jets(self, tau, u, stencil):
        if not self.nodes[0] <= tau <= self.nodes[-1]:
            raise ValueError('coordinate outside this computed field')
        i = min(np.searchsorted(self.nodes, tau, side='right')-1, len(self.nodes)-2)
        h = self.nodes[i+1]-self.nodes[i]
        z = (tau-self.nodes[i])/h
        Hermite = self.inlet.model.field.HERMITE
        table, waves = stencil
        out = reference(table, *self.front.jets(tau,u))
        C = self.coeff[i:i+2].reshape(6, len(self.k), 3)
        scales = np.tile([1., h, h*h], 2)
        for n in range(3):
            poly = np.polynomial.polynomial.polyder(Hermite.T,m=n,axis=0)
            w = np.polynomial.polynomial.polyval(z, poly)*scales/h**n
            cc = np.tensordot(w,C,axes=1)
            for row,(a,b) in enumerate(ORDERS):
                if a == n:
                    out[row] += (waves[b]@cc).real
        return out
