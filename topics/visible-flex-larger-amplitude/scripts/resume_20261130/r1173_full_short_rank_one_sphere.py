"""Whole R1173 scalar contraction of the original R1165 spatial sphere.

Each head keeps its real marked Cartesian chart. In both changing charts
height is the ORIGINAL spatial ordinate, including the pre-bend. Calling
chart or cap_xy returns position, two first and three second derivatives
from a single field. The phase interval is [0,1], with displacement t**2.

The smooth cutoff choices use the clamped septic (C3) and its positive
density, a finite-smooth variant of the optional smooth bumps in R1173.
The deep auxiliary derivative on [.065,.075] uses the explicitly specified
16th-order polynomial below. These are actual frozen position primitives.
No sampled diagnostic constitutes a continuous tube certificate.
"""
import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import brentq

import r1165_thick_sphere_spatial_caps as base


ONE = Polynomial([1.])
X = Polynomial([0., 1.])
SEPTIC = 35*X**4 - 84*X**5 + 70*X**6 - 20*X**7
DENSITY = SEPTIC.deriv()
WEIGHTED_CDFS = tuple((DENSITY * X**k).integ() for k in range(3))
SHALLOW_START = .007
SHALLOW_END = .267
SHALLOW_RAMP = .004
DEEP_START, DEEP_FLAT, DEEP_FALL, DEEP_END = .065, .075, .195, .205


class IntegratedDensity:
    """A single local-polynomial density, its first and second primitive."""
    def __init__(self, intervals):
        self.pieces = []
        self.edges = [intervals[0][0]]
        total = double = 0.
        for left, right, density in intervals:
            width = right-left
            first = density.integ()
            second = first.integ()
            self.pieces.append((left, width, density, first, second, total, double))
            double += width*total + width**2*second(1.)
            total += width*first(1.)
            self.edges.append(right)
        self.total = float(total)
        self.double = float(double)
        self.edges = np.asarray(self.edges)

    def values(self, points):
        q = np.asarray(points, dtype=float)
        keys = np.searchsorted(self.edges[1:-1], q, side="right")
        out = np.empty(q.shape+(3,))
        for key in np.unique(keys):
            mask = keys == key
            left, width, density, first, second, total, double = self.pieces[int(key)]
            u = (q[mask]-left)/width
            out[...,0][mask] = density(u)
            out[...,1][mask] = total + width*first(u)
            out[...,2][mask] = double + width*u*total + width**2*second(u)
        return out


def deep_raw(x):
    """Return m, m' and integral from zero of m with h = p**2."""
    x = np.asarray(x, dtype=float)
    p0, p1 = np.sqrt(.008), np.sqrt(.010)
    p = np.sqrt(np.maximum(x, .008))
    q = np.clip((p-p0)/(p1-p0), 0., 1.)
    W, W1, W2 = (poly(q) for poly in WEIGHTED_CDFS)
    delta = p1-p0
    E1 = p0*W + delta*W1
    E2 = p0**2*W + 2*p0*delta*W1 + delta**2*W2
    m = 1.-1.82*(W-E1/p)
    mx = -.91*E1/p**3
    primitive = x-1.82*(x*W-2*p*E1+E2)
    return m, mx, primitive


def smooth_tails():
    a, b, c, d = DEEP_START, DEEP_FLAT, DEEP_FALL, DEEP_END
    # The true raw derivative is proportional to x**(-3/2). This polynomial
    # agrees to order 16 at a and is multiplied by a cutoff flat through
    # order three at b. Its terms form a decreasing alternating series here.
    coeffs = [1.]
    for n in range(1,17):
        coeffs.append(-coeffs[-1]*(n+.5)/n*((b-a)/a))
    raw = Polynomial(coeffs)*float(-deep_raw(a)[1])
    fixed = raw*(ONE-SEPTIC)
    rest = [(a,b,SEPTIC), (b,c,ONE), (c,d,ONE-SEPTIC)]
    weight = IntegratedDensity(rest)
    k = (1.+float(deep_raw(a)[0])-(b-a)*fixed.integ()(1.))/weight.total
    return IntegratedDensity([(a,b,fixed+k*SEPTIC), (b,c,k*ONE),
                              (c,d,k*(ONE-SEPTIC))])


class DepthClock:
    def __init__(self, minimum):
        self.minimum = float(minimum)
        a, b, e = SHALLOW_START, SHALLOW_END, SHALLOW_RAMP
        rate = 2./(b-a-e)
        self.shallow = IntegratedDensity([(a,a+e,rate*SEPTIC),
            (a+e,b-e,rate*ONE),(b-e,b,rate*(ONE-SEPTIC))])
        self.deep = smooth_tails()
        self.ma, _, self.ia = map(float, deep_raw(DEEP_START))
        dx = DEEP_END-DEEP_START
        deep_integral = self.ia+dx*self.ma-self.deep.double
        shallow_loss = 2.*b-self.shallow.double
        self.capacity = -2.*minimum-shallow_loss-(DEEP_END+deep_integral)

    def correction(self, z):
        """Return h, dh/dz, d2h/dz2 for f(z)=z+t**2*h(z)/capacity."""
        z = np.asarray(z, dtype=float)
        depth, x = -z, z-self.minimum
        h = np.zeros_like(z)
        h1 = np.zeros_like(z)
        h2 = np.zeros_like(z)
        entering = (depth > SHALLOW_START) & (depth < SHALLOW_END)
        if np.any(entering):
            density, first, second = np.moveaxis(self.shallow.values(depth[entering]),-1,0)
            h[entering], h1[entering], h2[entering] = second, -first, density
        mid = (depth >= SHALLOW_END) & (x >= DEEP_END)
        h[mid] = self.shallow.double+2.*(depth[mid]-SHALLOW_END)
        h1[mid] = -2.
        last = (x < DEEP_END) & (x > DEEP_START)
        if np.any(last):
            density, first, second = np.moveaxis(self.deep.values(x[last]),-1,0)
            im = self.ia + (x[last]-DEEP_START)*self.ma-second
            h[last] = self.capacity-x[last]+im
            h1[last], h2[last] = self.ma-first-1., -density
        raw = (x >= .008) & (x <= DEEP_START)
        if np.any(raw):
            m, mx, im = deep_raw(x[raw])
            h[raw], h1[raw], h2[raw] = self.capacity-x[raw]+im,m-1.,mx
        core = x < .008
        h[core] = self.capacity
        return h, h1, h2


class World:
    def __init__(self, *, order=22, terms=8):
        self.initial = base.World(order=order, terms=terms)
        _, az = base.arcs(0., order)
        self.l_min = brentq(lambda l: float(az(l)[1]), 2.45, 2.58)
        self.clock = DepthClock(float(az(self.l_min)[0]))
        _, turn = base.stationary(order)
        self.initial_height = 2.*turn[1].end + 2.*az.end

    @staticmethod
    def phase_value(phase):
        t = float(phase)
        if not 0. <= t <= 1.:
            raise ValueError("The R1173 physical phase is in [0,1]")
        return t*t

    def chart(self, chart, u, phi, phase):
        scale = self.phase_value(phase)
        source = self.initial.chart(chart,u,phi,0.)
        if scale == 0. or chart == "lower_cap":
            return source
        result = source.copy()
        if chart in ("turn","upper_cap"):
            result[...,0,2] += scale if chart == "turn" else 2.*scale
            return result
        if chart not in ("outgoing","returning"):
            raise ValueError("Unknown R1173 chart")
        u, _ = np.broadcast_arrays(np.asarray(u,float),np.asarray(phi,float))
        lower = chart == "outgoing"
        sign = 1. if lower else -1.
        z = source[...,0,2] if lower else self.initial_height-source[...,0,2]
        h, h1, h2 = self.clock.correction(z)
        central = u >= self.l_min
        h = np.where(central, self.clock.capacity, h)
        h1 = np.where(central, 0., h1)
        h2 = np.where(central, 0., h2)
        tau = scale/self.clock.capacity
        result[...,0,2] += sign*tau*h + (0. if lower else 2.*scale)
        for j in (1,2,3,4,5):
            result[...,j,2] += tau*h1*source[...,j,2]
        for j,i,k in ((3,1,1),(4,1,2),(5,2,2)):
            result[...,j,2] += sign*tau*h2*source[...,i,2]*source[...,k,2]
        return result

    def cap_xy(self, chart, x, y, phase):
        scale = self.phase_value(phase)
        result = self.initial.cap_xy(chart,x,y,0.)
        if chart == "upper_cap":
            result[...,0,2] += 2.*scale
        return result

    def parameters(self):
        facts = self.initial.parameters()
        facts.update(phase_interval=(0.,1.),phase_clock="t_squared",
            physical_depth_minimum=self.clock.minimum,
            represented_height_capacity=self.clock.capacity,
            meridian_at_minimum=self.l_min,initial_height=self.initial_height,
            initial_R1165_phase=0.,deep_x_breaks=(.008,.010,.065,.075,.195,.205),
            shallow_depth_breaks=(.007,.011,.263,.267),
            theoretical_R1173_tube=1.,theoretical_initial_diameter_upper=9.90,
            formal_xyz_spectral_deficit="(1-m_t**2)*|grad_g0 z|**2",
            analytic_vs_stored="C3 beta smoothing and a finite polynomial deep transition; geometric bounds must be checked on the actual represented derivatives")
        return facts
