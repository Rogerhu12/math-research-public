"""R931 fixed geometry and its Cartesian closed comparison field.

The four modules integrate actual spherical parallel transport.  Quadrature and
ODE errors in this numerical reconstruction are separate from the exact formulas.
The shoulder interpolation has three unpaid metric entries.
"""
import argparse
import json
import math

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

EX = np.array([1., 0., 0.])
EY = np.array([0., 1., 0.])
EZ = np.array([0., 0., 1.])
R = np.array([-1., 1., -1.])
J = np.array([1., 1., -1.])
BETA, B, Z0, RE = 1.22, .03, 3.05, 1.14
A, DELTA, RC, PLATEAU, GAP = 1.48, .37, 1.04, 1.04, 4.8
TILT = math.tan(DELTA)
LENS = 2. ** -16


def smooth(v):
    v = np.clip(v, 0., 1.)
    return v ** 3 * (10. + v * (-15. + 6. * v))


def smooth_integral(v):
    return v ** 4 * (2.5 + v * (-3. + v))


class Turn:
    def __init__(self, start, end, radius, overhead):
        self.start, self.end = start, end
        self.rate = math.copysign(1. / radius, end - start)
        self.e = overhead
        self.length = abs(end - start) * radius + overhead
        self.knots = [0., overhead, self.length - overhead, self.length]

    def angle(self, s):
        s = float(np.clip(s, 0., self.length))
        if s < self.e:
            return self.start + self.rate * self.e * smooth_integral(s / self.e)
        if s <= self.length - self.e:
            return self.start + self.rate * (s - self.e / 2.)
        v = (self.length - s) / self.e
        return self.end - self.rate * self.e * smooth_integral(v)

    def speed(self, s):
        v = min(s, self.length - s) / self.e
        return self.rate * smooth(v)


class Primitive:
    """Numerically integrate on the true clock pieces, retaining dense output."""
    def __init__(self, knots, y0, rhs, tol):
        self.knots = np.unique(np.asarray(knots, float))
        self.sol = []
        y = np.asarray(y0, float)
        for a, b in zip(self.knots[:-1], self.knots[1:]):
            r = solve_ivp(rhs, (a, b), y, method="DOP853", dense_output=True,
                          rtol=tol, atol=tol/10, max_step=(b-a)/3.)
            if not r.success:
                raise ArithmeticError(r.message)
            self.sol.append(r.sol)
            y = r.y[:, -1]

    def __call__(self, x):
        x = float(np.clip(x, self.knots[0], self.knots[-1]))
        i = max(0, min(len(self.sol)-1, np.searchsorted(self.knots, x)-1))
        return self.sol[i](x)


def primitive(knots, speed, tol):
    return Primitive(knots, np.zeros_like(speed(0.)), lambda s, y: speed(s), tol)


class LensPair:
    def __init__(self, tau, tol):
        self.tau = tau
        self.rise = Turn(0., A, RC/math.cos(DELTA), .001)
        self.b = self.rise.length
        self.m = 2*self.b + PLATEAU
        self.extent = 2*self.m + GAP/2
        self.up = Primitive([0., A], EX,
                            lambda r, T: self.transport(r, -1, T), tol)
        # On the return integrate positive travel distance q=A-r.
        self.down = Primitive([0., A], self.up(A),
                              lambda q, T: -self.transport(A-q, 1, T), tol)
        k = self.rise.knots
        knots = sorted(set(k + [self.m-x for x in k]))
        def shift_speed(s):
            diff = self.frame1(s)[0]-EX
            diff[0] = -np.dot(diff,diff)/2.
            return diff
        self.offset = primitive(knots, shift_speed, tol)
        self.gamma = lambda s: s*EX+self.offset(s)
        self.d1 = self.gamma(self.m)
        self.dp = self.d1 - R*self.d1
        self.shift = -4*self.offset(self.m)[0]*EX

    def sphere(self, r, side):
        v = r/A
        h = v*(1-v)
        b = DELTA + side*LENS*h**3
        br = side*LENS*3*h*h*(1-2*v)/A
        V = np.array([math.cos(b), 0., -math.sin(b)])
        Vb = np.array([-math.sin(b), 0., -math.cos(b)])
        a = self.tau*r
        n = -math.cos(a)*EY - math.sin(a)*V
        nr0 = math.sin(a)*EY - math.cos(a)*V - r*np.sinc(a/np.pi)*br*Vb
        return n, nr0

    def transport(self, r, side, T):
        n, nr0 = self.sphere(r, side)
        return -self.tau*np.dot(T, nr0)*n

    def frame1(self, s):
        if s <= self.b:
            r, rs, side = self.rise.angle(s), self.rise.speed(s), -1
            T = self.up(r)
        elif s < self.b + PLATEAU:
            r, rs, side = A, 0., -1
            T = self.up(A)
        else:
            q = self.m-s
            r, rs, side = self.rise.angle(q), -self.rise.speed(q), 1
            T = self.down(A-r)
        n, nr0 = self.sphere(r, side)
        D = np.cross(n, T)
        eta = -float(np.dot(D, nr0)/np.dot(T, nr0))
        return T, D, n, eta, -rs*self.tau*np.dot(T, nr0)

    def pair(self, s):
        if s <= self.m:
            return (self.gamma(s), *self.frame1(s))
        q = 2*self.m-s
        T, D, n, eta, k = self.frame1(q)
        # T2=-R T1(m-s). The signed k2 has the same sign as k1.
        return self.d1 - R*(self.d1-self.gamma(q)), -R*T, -R*D, R*n, eta, k

    def chart(self, s):
        a, m, w = self.extent, self.m, GAP
        origin = -a*EX+self.shift
        if s <= -a:
            return s*EX+self.shift, EX, EZ, -EY, TILT, 0.
        if s < -w/2:
            q, T, D, n, eta, k = self.pair(s+a)
            return origin+q, T, D, n, eta, k
        if s <= w/2:
            t = s+w/2
            e = .001*w
            slope = -2*TILT/(w-e)
            ramp = Turn(TILT, -TILT, -1/slope, e)
            return origin+self.dp+t*EX, EX, EZ, -EY, ramp.angle(t), 0.
        if s < a:
            q, T, D, n, eta, k = self.pair(s-w/2)
            return origin+self.dp+w*EX+J*q, J*T, -J*D, J*n, -eta, k
        return s*EX, EX, EZ, -EY, -TILT, 0.

    def surface(self, x, z):
        bound = abs(z)*.391+.00001
        s = brentq(lambda q: q+z*self.chart(q)[4]-x, x-bound, x+bound,
                   xtol=2e-13)
        p, T, D, n, eta, k = self.chart(s)
        return p+z*(D+eta*T), T, D, n, s, k


TAIL = Turn(.020001, BETA, 1.10, .001)
SE = 11.8+TAIL.length+.012
END = Turn(BETA, -np.pi/2, RE, 1e-5)
PULSE = Turn(0., 1.18, 1.05, .001)
PW = 2*PULSE.length+2.25
RADIAL = (Turn(.0001, .22, 1.04, .0001), Turn(.22, .045, 1.04, .0001),
          Turn(.045, np.pi/2, 1.04, .0001))
L = 4.65+sum(q.length for q in RADIAL)+.001


def theta0(s):
    if s <= .02:
        return 0.
    if s <= 1.:
        return .02*smooth((s-.02)/.98)
    if s <= 11.8:
        return .02+.000001*smooth((s-1.)/10.8)
    return TAIL.angle(s-11.8)


def pulse(s):
    if s <= 0. or s >= PW:
        return 0.
    return PULSE.angle(min(s, PW-s))


def radial_angle(u):
    if u <= 4.65:
        return .0001*smooth(u/4.65)
    q = u-4.65
    for turn in RADIAL:
        if q <= turn.length:
            return turn.angle(q)
        q -= turn.length
    return np.pi/2


def polar(a):
    return np.array([math.cos(a), math.sin(a)])


class Geometry:
    def __init__(self, t, tol=2e-11):
        if not 0 <= t <= .9:
            raise ValueError("t must lie in [0,.9]")
        self.lens = LensPair(float(smooth(t/.9)), tol)
        self.delta = float(self.lens.shift[0])
        self.original = primitive([0., .02, 1., 11.8, SE]+
                                  [11.8+x for x in TAIL.knots],
                                  lambda s: polar(theta0(s)), tol)
        self.edge = self.original(SE)+[0., Z0]
        self.endarc = primitive(END.knots, lambda s: polar(END.angle(s)), tol)
        k = [0., 4.65, L]
        start = 4.65
        for turn in RADIAL:
            k += [start+x for x in turn.knots]
            start += turn.length
        self.rad = primitive(k, lambda u: polar(radial_angle(u))[::-1], tol)
        self.dL, self.pL = self.rad(L)
        self.arms, self.mu = {}, {}
        for arm in (1, -1):
            stretch = 1.02 if arm == 1 else .98
            knots = list(self.original.knots)
            for a, h in ((1.05, stretch), (6.20, 1.)):
                knots += [a+h*x for x in PULSE.knots]
                knots += [a+h*(PW-x) for x in PULSE.knots]
            def field(m):
                return primitive(knots, lambda s: polar(self.angle(s, arm, m)), tol)
            if self.delta == 0.:
                mu = 0.
            else:
                def difference(m):
                    def integrand(s):
                        original = arm*theta0(s)
                        h = m*(pulse((s-1.05)/stretch)-pulse(s-6.20))
                        return np.array([4*math.sin(original+h/2)*math.sin(h/2)])
                    return primitive(knots, integrand, tol)(SE)[0]-self.delta
                mu = brentq(difference, 0., 1., xtol=5e-324, rtol=2e-14)
            self.mu[arm] = mu
            self.arms[arm] = field(mu)

    def angle(self, s, arm, m):
        stretch = 1.02 if arm == 1 else .98
        return arm*theta0(s)+m*(pulse((s-1.05)/stretch)-pulse(s-6.20))

    def mark(self, s, arm, tfield=True):
        a = abs(s)
        if tfield:
            P = self.arms[arm]
            e = self.edge*np.array([1., arm])
            q = e-P(SE)+P(a)
            if s < 0:
                q[0] = 2*(e[0]-P(SE)[0])-q[0]
            return q
        q = self.original(a)+[0., Z0]
        return q*np.array([1. if s >= 0 else -1., arm])

    def radial_original(self, s, u, arm):
        d, p = self.rad(u)
        a = math.copysign(theta0(abs(s)), s)
        x, z = self.mark(s, arm, False)
        return np.array([x+d*math.sin(a), p+B, z-arm*d*math.cos(a)])

    def extract(self, x, u, arm):
        s = brentq(lambda s: self.radial_original(s, u, arm)[0]-x, -SE, SE)
        return s, self.radial_original(s, u, arm)[2]

    def cap(self, x, z, sign):
        p = self.lens.surface(x, z)[0].copy()
        p[1] = sign*(B+self.pL+p[1])
        return p

    def shoulder(self, s, u, arm, sign):
        p = self.radial_original(s, u, arm)
        p[1] *= sign
        x, z = p[0], p[2]
        pose = p + (self.delta*EX if x < 0 else 0.)
        if abs(x) >= 12.76:
            return pose
        s0, z0 = self.extract(x, 0., arm)
        xm, zm = self.mark(s0, arm)
        m = np.array([xm, p[1], zm-z0+z])
        c = self.cap(x, z, sign)+sign*(self.rad(u)[1]-self.pL)*EY
        a = smooth(u/L)
        w = smooth((12.76-abs(x))/.16)
        return w*((1-a)*m+a*c)+(1-w)*pose

    def chamber(self, right, upper, k, u, sign):
        """Original true convex return, k in [0,END.length] then vertical half."""
        d, p = self.rad(u)
        q = self.edge+self.endarc(min(k, END.length))
        a = END.angle(k)
        if k > END.length:
            q[1] -= k-END.length
        q += d*np.array([math.sin(a), -math.cos(a)])
        return np.array([right*q[0]+(self.delta if right < 0 else 0.),
                         sign*(B+p), upper*q[1]])

    def middle(self, s, arm, axial):
        x, z = self.mark(s, arm)
        return np.array([x, axial, z])

    def disk_half_height(self, x):
        """The full original disk consists of |z| <= this height."""
        w = abs(x)
        edge = self.radial_original(SE, L, 1)
        if w <= edge[0]:
            return self.extract(w, L, 1)[1]
        def corner(k):
            a = END.angle(k)
            return self.edge+self.endarc(k)+self.dL*np.array([math.sin(a),-math.cos(a)])
        limit = corner(END.length)[0]
        if w > limit+1e-12:
            raise ValueError("x lies outside original cap disk")
        if w >= limit:
            return corner(END.length)[1]
        k = brentq(lambda s: corner(s)[0]-w, 0., END.length)
        return corner(k)[1]

    def record(self, x, z):
        if abs(z) > self.disk_half_height(x)+1e-12:
            raise ValueError("mark lies outside original cap disk")
        p, T, D, n, foot, k = self.lens.surface(x, z)
        return {"shortening": self.delta, "full_end_translation": self.lens.shift.tolist(),
                "central_amplitudes": self.mu, "dL": self.dL, "pL": self.pL,
                "phase_cap_mark": [x,z], "cap_positive": self.cap(x,z,1).tolist(),
                "cap_developed_columns": [T.tolist(),D.tolist()],
                "normal": n.tolist(), "material_ruling_foot": foot,
                "foot_normal_curvature": float(k)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--time", type=float, default=.9)
    parser.add_argument("--x", type=float, default=0.)
    parser.add_argument("--z", type=float, default=0.)
    parser.add_argument("--ode-tol", type=float, default=2e-11)
    args = parser.parse_args()
    print(json.dumps(Geometry(args.time,args.ode_tol).record(args.x,args.z),
                     ensure_ascii=False, sort_keys=True))
