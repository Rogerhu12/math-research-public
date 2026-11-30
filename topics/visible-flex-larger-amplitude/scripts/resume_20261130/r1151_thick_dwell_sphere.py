"""The R1151 sphere. All derivatives are Cartesian derivatives of the indicated chart.
The only approximated analytic primitives are one-dimensional integrals. The sine and
cosine jets below are the true analytic integrands, with quadrature split at every
polynomial piece. Keep the input fixed when the evaluation order is increased.
"""
from functools import lru_cache, partial
from math import pi
import numpy as np
from numpy.polynomial.legendre import leggauss

A, S, ANGLE, DELTA = 1.04, 3.11, .272, 1.e-7
RC, ETA, RH, SEED = 1.01, 1.e-6, 1.015, .002
DWELL, ZETA, FRONT_EDGE = 1.70, .002, .28
OMEGA, WIDTH, MARK = ANGLE + DELTA, .55, 1.e-7
AFFINE = np.array([1.003, .997, 1.])
CHARTS = tuple(range(5))
HALF_PI = pi / 2


def clock(x):
    y = np.clip(x, 0., 1.)
    return y**3 * (10. + y * (-15. + 6.*y))


def clock_d(x):
    y = np.clip(x, 0., 1.)
    return 30.*y*y*(1.-y)**2


def clock_dd(x):
    y = np.clip(x, 0., 1.)
    return 60.*y*(1.-y)*(1.-2.*y)


def dwell_density(x):
    scaled=(np.asarray(x)-.5)/ZETA
    b=np.maximum(1.-scaled**2,0.)
    return (35./(32.*ZETA))*b**3


def dwell_derivative(x):
    scaled=(np.asarray(x)-.5)/ZETA
    b=np.maximum(1.-scaled**2,0.)
    return -(210./(32.*ZETA**2))*scaled*b**2


def clock_integral(x):
    y = np.clip(x, 0., 1.)
    return y**4*(2.5+y*(-3.+y)) + np.maximum(np.asarray(x)-1., 0.)


def smooth_clip(u):
    u = np.asarray(u, float)
    w = RC * ANGLE
    v = np.clip((w - np.abs(u))/ETA, -1., 1.)
    # G(v) = integral_{-1}^v (v-y) K(y) dy and its derivative.
    # This factored primitive is stable at both edges of the small convolution layer.
    y = v + 1.
    g = (15./16.) * y**4 * (1./3. + y*(-1./5. + y/30.))
    dg = (15./16.) * y**3 * (4./3. + y*(-1. + y/5.))
    inner = np.abs(u) <= w - ETA
    angle = np.where(inner, u/RC, np.sign(u)*(ANGLE-ETA*g/RC))
    rate = np.where(inner, 1./RC, dg/RC)
    return angle, rate


@lru_cache(maxsize=32)
def rule(order):
    nodes, weights = leggauss(int(order))
    return (nodes+1.)/2., weights/2.


class Prefix:
    """Separate physical panels, including both 2*ETA smoothing intervals."""
    def __init__(self, knots, fun, quadrature):
        self.fun = fun
        self.knots = np.array(knots, float)
        if np.any(np.diff(self.knots) <= 0.):
            raise ValueError("physical primitive knots must increase")
        self.g, self.w = rule(int(quadrature))
        increments = self._integrate(self.knots[:-1], self.knots[1:])
        self.prefix = np.vstack([np.zeros((1, increments.shape[-1])),
                                 np.cumsum(increments, axis=0)])

    def _integrate(self, a, b):
        x = a[..., None] + (b-a)[..., None]*self.g
        return (b-a)[..., None] * np.einsum('...ij,i->...j', self.fun(x), self.w)

    def __call__(self, x):
        x = np.asarray(x, float)
        values, inverse = np.unique(x.ravel(), return_inverse=True)
        ids = np.searchsorted(self.knots, values, side='right')-1
        ids = np.clip(ids, 0, self.knots.size-2)
        p = self.prefix[ids]+self._integrate(self.knots[ids], values)
        p[values == self.knots[-1]] = self.prefix[-1]
        return p[inverse].reshape(x.shape+(p.shape[-1],))


class Meridian:
    def __init__(self, alpha, order):
        if not (-1.e-14 <= alpha <= HALF_PI+1.e-14):
            raise ValueError("R1151 phase outside [0,pi/2]")
        self.alpha = float(alpha)
        self.center = (S-FRONT_EDGE)-(S-2.*FRONT_EDGE)*(2.*alpha/pi)
        w = RC*ANGLE
        # Core constant-slope section is a separate physical panel.
        self.lcuts = [0., self.center-w-ETA, self.center-w+ETA,
                      self.center+w-ETA, self.center+w+ETA, S]
        self.lane = Prefix(self.lcuts, self._laned, order)
        self.width, self.rise = self.lane.prefix[-1]
        self.turns = {}
        for sign in (-1, 1):
            psi0 = sign*OMEGA
            def seed_velocity(v, psi0=psi0):
                p = psi0+(pi-2.*psi0)*clock(v)
                return (SEED+DWELL*dwell_density(v))[...,None]*np.stack((np.cos(p),np.sin(p)),axis=-1)
            seed = Prefix([0., .125, .25, .375, .5-ZETA, .5], seed_velocity, order)
            height = 2.*(seed.prefix[-1, 1]+RH*np.cos(psi0))
            self.turns[sign] = seed, height
        self.starts = [0.]
        for j in range(2):
            sign = 1 if j % 2 == 0 else -1
            self.starts.append(self.starts[-1]+self.rise)
            if j < 1:
                self.starts.append(self.starts[-1]+self.turns[sign][1])

    def lane_angle(self, l):
        a, da = smooth_clip(l-self.center)
        return a+DELTA*(2.*clock(l/S)-1.), da+(2.*DELTA/S)*clock_d(l/S)

    def _laned(self, l):
        angle, _ = self.lane_angle(l)
        return np.stack((np.cos(angle), np.sin(angle)), axis=-1)

    def radial(self, chart, x):
        x = np.asarray(x, float)
        if chart == 0 or chart == 4:
            top = chart == 4
            r = A*(1.-x if top else x)
            rx = -A if top else A
            sig = 1 if top else -1
            radius = .11 if top else .075
            zv = self.starts[-1] if top else 0.
            u = (r-A+WIDTH)/WIDTH
            h = np.maximum(1.-(r/radius)**2, 0.)
            k = sig*np.tan(OMEGA)
            z = zv+k*WIDTH*(clock_integral(u)-.5)+sig*MARK*h**3
            zr = k*clock(u)-sig*6.*MARK*r*h*h/radius**2
            zrr = k*clock_d(u)/WIDTH + sig*MARK*(
                -6.*h*h/radius**2+24.*r*r*h/radius**4)
            return np.stack((r,z,np.full_like(x,rx),zr*rx,
                             np.zeros_like(x),zrr*rx**2), axis=-1)

        z0 = self.starts[chart-1]
        if chart % 2:
            sign = 1 if chart % 4 == 1 else -1
            l = S*(x if sign == 1 else 1.-x)
            prim = self.lane(l)
            a, da = self.lane_angle(l)
            ca, sa = np.cos(a), np.sin(a)
            r = A+prim[...,0]
            z = z0+(prim[...,1] if sign == 1 else self.rise-prim[...,1])
            return np.stack((r,z,sign*S*ca,S*sa,-S*S*sa*da,
                             sign*S*S*ca*da), axis=-1)

        sign = 1 if chart % 4 == 2 else -1
        seed, height = self.turns[sign]
        psi0 = sign*OMEGA
        d = pi-2.*psi0
        w = np.minimum(x, 1.-x)
        half = seed(w)
        p = psi0+d*clock(w)
        dr = sign*(half[...,0]+RH*(np.sin(p)-np.sin(psi0)))
        dz = half[...,1]+RH*(np.cos(psi0)-np.cos(p))
        dz = np.where(x <= .5, dz, height-dz)
        p = psi0+d*clock(x)
        pd, pdd = d*clock_d(x), d*clock_dd(x)
        vel = SEED+DWELL*dwell_density(x)+RH*pd
        dv = DWELL*dwell_derivative(x)+RH*pdd
        co, si = np.cos(p), np.sin(p)
        r = (A+self.width if sign == 1 else A)+dr
        return np.stack((r,z0+dz,sign*co*vel,si*vel,
                         sign*(co*dv-si*pd*vel),si*dv+co*pd*vel), axis=-1)


@lru_cache(maxsize=768)
def fixed_meridian(order, alpha):
    # The named donor, including its full fixed parameters, is common to all
    # physical trials. No spatial coefficient or fitted coordinate is cached here.
    return Meridian(float(alpha),int(order))


class World:
    charts=CHARTS
    mark_radii=(.075,.11)
    cap_radius=A
    def __init__(self, order=32):
        self.order = int(order)
        self.model = partial(fixed_meridian,self.order)

    def read(self, chart, x, q, alpha):
        x, q = np.broadcast_arrays(np.asarray(x,float), np.asarray(q,float))
        r,z,rx,zx,rxx,zxx = np.moveaxis(self.model(float(alpha)).radial(chart,x), -1, 0)
        er = np.stack((np.cos(q),np.sin(q),np.zeros_like(q)), axis=-1)*AFFINE
        ep = np.stack((-np.sin(q),np.cos(q),np.zeros_like(q)), axis=-1)*AFFINE
        ez = np.array([0.,0.,1.])
        def vector(l, y):
            return l[...,None]*er+y[...,None]*ez
        return np.stack((vector(r,z),vector(rx,zx),r[...,None]*ep,
                         vector(rxx,zxx),rx[...,None]*ep,-r[...,None]*er), axis=-2)

    def pole(self, which, alpha):
        if which not in (0,4):
            raise ValueError("pole chart is 0 or 4")
        top = which==4
        radius = .11 if top else .075
        sig = 1. if top else -1.
        z = self.model(float(alpha)).radial(which, np.asarray(1. if top else 0.))[1]
        k = -sig*6.*MARK/radius**2
        # Coordinates are physical horizontal material lengths before L.
        return np.array([[0.,0.,z],[AFFINE[0],0.,0.],[0.,AFFINE[1],0.],
                         [0.,0.,k],[0.,0.,0.],[0.,0.,k]])

    def chart_breaks(self, chart, alpha):
        if chart in (0,4):
            rm=(.11 if chart==4 else .075)/A
            b=np.array([0.,rm,1.-WIDTH/A,1.])
            return (1.-b[::-1] if chart==4 else b).tolist()
        if chart%2==0: return [0.,.125,.25,.375,.5-ZETA,.5,.5+ZETA,.625,.75,.875,1.]
        l=np.asarray(self.model(float(alpha)).lcuts)/S
        return (l if chart%4==1 else 1.-l[::-1]).tolist()

    def seam_jet(self, chart, x, q, alpha):
        j = self.read(chart,x,q,alpha)
        h = self.model(float(alpha)).radial(chart,np.asarray(x,float))
        speed = np.hypot(h[...,2],h[...,3])
        rate = (h[...,2]*h[...,4]+h[...,3]*h[...,5])/speed
        # A common material coordinate, the unaltered meridian arclength.
        js = j.copy()
        js[...,1,:] = j[...,1,:]/speed[...,None]
        js[...,3,:] = (j[...,3,:]-js[...,1,:]*rate[...,None])/speed[...,None]**2
        js[...,4,:] = j[...,4,:]/speed[...,None]
        return js

    def joins(self, q, alpha):
        return {str(c):np.max(np.abs(self.seam_jet(c,1.,q,alpha)-
                                     self.seam_jet(c+1,0.,q,alpha)),
                              axis=tuple(range(np.asarray(q).ndim))+(-1,)).tolist()
                for c in range(4)}

    def grip_pair(self, alpha):
        return self.read(0, 1.035/A, np.array([0.,pi]), alpha)[...,0,:]

    def witness(self, alpha):
        return self.pole(4,alpha)[0]

    def identity(self):
        return {"family":"two thick travelling bends with vertical dwell", "input": "R1151",
                "phase_interval":[0.,HALF_PI],"charts":5, "order":self.order,
                "target":"actual Cartesian F at phase zero, fixed through all fits"}
