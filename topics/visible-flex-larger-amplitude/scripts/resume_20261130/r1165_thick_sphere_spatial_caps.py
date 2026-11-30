"""R1165 five-chart Cartesian position and its own five first/second derivatives.

The default amplitude follows R1165. The initial pre-bend and its metric are
independent of that amplitude. Channels take material arclength l, the turn v,
and caps their pre-affine r or ordinary pre-affine Cartesian coordinates.
The last two output axes are (P, Pu, Pv, Puu, Puv, Pvv) and (X,Y,Z).
"""
from functools import lru_cache

import numpy as np
from numpy.polynomial import Chebyshev
from numpy.polynomial.legendre import leggauss


A = 1.37
RF = 1.01
S = 2.85
ANGLE = 0.32
RADIUS = 1.05
TURN_RADIUS = 1.06
ETA = 1e-6
DELTA = 1e-7
OMEGA = ANGLE + DELTA
LX, LY = 1.003, 0.997
CENTERS = (0.045, 0.085)
HALF = 1e-5
MARK = (0.015, 0.019)
MU = 2e-5
CHARTS = ("lower_cap", "outgoing", "turn", "returning", "upper_cap")
JETS = ("position", "first_u", "first_v", "second_uu", "second_uv", "second_vv")


def smooth5(x):
    v = np.clip(x, 0., 1.)
    p = v ** 3 * (10. + v * (-15. + 6. * v))
    d = 30. * v ** 2 * (1. - v) ** 2
    dd = 60. * v * (1. - v) * (1. - 2. * v)
    return p, d, dd


def smooth7(x):
    v = np.clip(x, 0., 1.)
    p = v ** 4 * (35. + v * (-84. + v * (70. - 20. * v)))
    d = 140. * v ** 3 * (1. - v) ** 3
    dd = 420. * v ** 2 * (1. - v) ** 2 * (1. - 2. * v)
    return p, d, dd


def int5(x):
    v = np.clip(x, 0., 1.)
    return v ** 4 * (2.5 + v * (-3. + v)) + np.maximum(0., x - 1.)


def int7(x):
    v = np.clip(x, 0., 1.)
    return v ** 5 * (7. + v * (-14. + v * (10. - 2.5 * v))) + np.maximum(0., x - 1.)


def hinge(x):
    """Convolution of the positive part with the exact compact quintic CDF."""
    t = np.clip(x / ETA, -1., 1.)
    w = smooth5((t + 1.) * 0.5)[0]
    value = x * w + (5. * ETA / 32.) * (1. - t ** 2) ** 3
    return value, w


def arc_angle(l, phase):
    center = S - 0.34 - (S - 0.68) * (2. * phase / np.pi)
    x = l - center
    lo, plo = hinge(x + RADIUS * ANGLE)
    hi, phi = hinge(x - RADIUS * ANGLE)
    p, d, _ = smooth7(l / S)
    angle = -ANGLE + (lo - hi) / RADIUS + DELTA * (2. * p - 1.)
    derivative = (plo - phi) / RADIUS + (2. * DELTA / S) * d
    return angle, derivative


def cap_tangent(r):
    """Slope and its true derivative on the lower cap, excluding its mark."""
    u = np.clip((r - RF) / (A - RF), 0., 1.)
    start = 0.03
    raw = np.where(u < start, start * int5(u / start),
                   np.where(u > 1. - start,
                            0.97 - start * int5((1. - u) / start),
                            u - start / 2.))
    w = smooth5(u / start)[0] * smooth5((1. - u) / start)[0]
    p = np.sin(OMEGA) * raw / 0.97
    dp = np.sin(OMEGA) * w / ((A - RF) * 0.97)
    co = np.sqrt(1. - p * p)
    return -p / co, -dp / co ** 3


def turn_angle(v):
    p, d, dd = smooth5(v)
    change = np.pi - 2. * OMEGA
    a = OMEGA + change * p
    b = 0.002
    x = (v - 0.5) / b
    w = np.maximum(0., 1. - x * x)
    k = (35. / (32. * b)) * w ** 3
    dk = (-210. / (32. * b ** 2)) * x * w ** 2
    speed = 0.002 + 1.70 * k + TURN_RADIUS * change * d
    dspeed = 1.70 * dk + TURN_RADIUS * change * dd
    return a, change * d, speed, dspeed


class Primitive:
    """A genuine piecewise C2 position, integrated from a C1 polynomial speed.

    The endpoint speed and speed derivative are the two physical endpoint
    traces of the analytic integrand. Only the common position prefix is
    propagated. All three returned values belong to this same represented
    scalar at this precision.
    """
    def __init__(self, knots, data, order):
        self.knots = np.asarray(sorted(set(map(float, knots))))
        self.pieces = []
        prefix = 0.
        for left, right in zip(self.knots[:-1], self.knots[1:]):
            size = right - left
            edge, slope = data(np.array([left, right]))
            anchor = float(data(np.array([(left + right) * 0.5]))[0][0])
            fitted = Chebyshev.interpolate(
                lambda y: data(left + size * y)[0] - anchor,
                order, domain=[0., 1.])
            fitted = fitted + anchor
            u = Chebyshev([.5,.5], domain=[0.,1.])
            bubble = (u*(1.-u))**2
            # Modulo this degree-four bubble, the cubic remainder is exactly
            # the value/slope Hermite piece of the interpolant. Replace all
            # four traces by those of the original continuous integrand.
            interior, _ = divmod(fitted, bubble)
            e0, e1 = edge
            d0, d1 = size*slope
            hermite = ((1.-u)**2*((1.+2.*u)*e0+u*d0)
                       +u**2*((3.-2.*u)*e1+(u-1.)*d1))
            pos = (hermite + bubble*interior).integ()
            anchor = float(pos(0.))
            self.pieces.append((prefix,pos,anchor,interior,interior.deriv(),
                                e0,e1,d0,d1,size))
            prefix += size*(float(pos(1.))-anchor)
        self.end = prefix

    def __call__(self, points):
        q = np.asarray(points, dtype=float)
        if np.any(q < self.knots[0]) or np.any(q > self.knots[-1]):
            raise ValueError("Material coordinate is outside its chart")
        i = np.minimum(np.searchsorted(self.knots, q, side="right") - 1,
                       len(self.pieces) - 1)
        out = np.empty(q.shape + (3,))
        for index in np.unique(i):
            mask = i == index
            k, p, anchor, inner, din, e0, e1, d0, d1, span = self.pieces[int(index)]
            y = (q[mask] - self.knots[int(index)]) / span
            left = 1.-y
            mix = y*left
            h = left**2*((1.+2.*y)*e0+y*d0)+y**2*((3.-2.*y)*e1-left*d1)
            dh = 6.*mix*(e1-e0)+left*(1.-3.*y)*d0+y*(3.*y-2.)*d1
            residual = inner(y)
            v = h+mix**2*residual
            a = dh+2.*mix*(1.-2.*y)*residual+mix**2*din(y)
            out[mask] = np.stack((k+span*(p(y)-anchor),v,a/span),axis=-1)
        return out


def vector_integrand(angle, component):
    def pair(x):
        if angle is turn_angle:
            a, d, speed, ds = angle(x)
        else:
            a, d = angle(x)
            speed, ds = 1., 0.
        co, sn = np.cos(a), np.sin(a)
        if angle is turn_angle:
            co = np.where(x == 0.5, 0., co)
            sn = np.where(x == 0.5, 1., sn)
        if component == 0:
            return speed * co, ds * co - speed * sn * d
        return speed * sn, ds * sn + speed * co * d
    return pair


@lru_cache(maxsize=128)
def arcs(phase, order):
    center = S - 0.34 - (S - 0.68) * (2. * phase / np.pi)
    knots = [0., S]
    for sign in (-1., 1.):
        for end in (-1., 1.):
            knots.append(center + sign * RADIUS * ANGLE + end * ETA)
    def angle(x):
        return arc_angle(x, phase)
    return tuple(Primitive(knots, vector_integrand(angle, j), order) for j in range(2))


@lru_cache(maxsize=8)
def stationary(order):
    cap = Primitive([0., RF, RF + 0.03*(A-RF), A - 0.03*(A-RF), A],
                    cap_tangent, order)
    # Reflection implements the real geometric symmetry of the full turn.
    turn = tuple(Primitive([0., 0.498, 0.5], vector_integrand(turn_angle, j),
                           order) for j in range(2))
    return cap, turn


def bump(r, radius):
    v = np.maximum(0., 1. - (r / radius) ** 2)
    return 1e-9 * np.stack((v ** 3, -6. * r * v ** 2 / radius ** 2,
                            -6. * v ** 2 / radius ** 2
                            + 24. * r ** 2 * v / radius ** 4), axis=-1)


def bend_derivatives(y):
    """First and second derivatives of the original signed pre-bend g."""
    y = np.asarray(y, dtype=float)
    first = np.zeros_like(y)
    second = np.zeros_like(y)
    for center in CENTERS:
        x = (y - center) / HALF
        # Even bump: rising and falling transitions each have width 1/2.
        mass = 0.5 * int7(2.*(x+1.)) - 0.5 * int7(2.*(x-0.5))
        # Each primitive is linear above its support, so take the known
        # constant full tail to avoid cancellation at very large x.
        mass = np.where(x >= 1., 1.5, np.where(x <= -1., 0., mass))
        shape = np.where(np.abs(x) <= 0.5, 1., 1.-smooth7(2.*np.abs(x)-1.)[0])
        first -= 0.54 * HALF * mass
        second -= 0.54 * shape
    return first, second


@lru_cache(maxsize=16)
def gauss(n):
    return leggauss(n)


def moments(y, terms):
    """Integrate exact polynomials on their actual scalar material panels.

    Both I=int f**k and J=int f**k g' are polynomials on every panel. Gauss
    order covers their full degree 7k+8, including at a variable upper end.
    """
    y = np.asarray(y, dtype=float)
    end = y.ravel()
    out = np.zeros((2, terms + 1, end.size))
    out[0, 0] = np.minimum(end, 0.)
    knots = {0., .025, .125}
    for center in CENTERS:
        knots.update(center + v*HALF for v in (-1., -.5, .5, 1.))
    far = max(float(np.max(end)) if end.size else 0., .125)
    knots.add(far)
    knots = sorted(knots)
    gx, gw = gauss((7 * terms + 10) // 2 + 1)
    for left, right in zip(knots[:-1], knots[1:]):
        if right <= left:
            continue
        span = np.maximum(0., np.minimum(end, right) - left)
        ii = np.flatnonzero(span > 0.)
        for start in range(0, ii.size, 4096):
            ix = ii[start:start+4096]
            half = 0.5 * span[ix, None]
            x = left + half * (1. + gx)
            weights = half * gw
            f = smooth7((x-.025)/.1)[0]
            gp = bend_derivatives(x)[0]
            power = np.ones_like(x)
            for k in range(terms + 1):
                out[0, k, ix] += np.sum(weights * power, axis=1)
                out[1, k, ix] += np.sum(weights * power * gp, axis=1)
                power *= f
    return out.reshape((2, terms+1) + y.shape)


def deformation_derivatives(y, z, phase, mu, terms):
    """Complex YZ position increment C and its five derivatives in Y,Z."""
    s, sz, szz = smooth7((z-.13)/1.92)
    s = -1. + 2.*s
    sz = 2.*sz/1.92
    szz = 2.*szz/1.92**2
    f, fy, _ = smooth7((y-.025)/.1)
    fy = fy/.1
    gp, gpp = bend_derivatives(y)
    if phase == 0. or mu == 0.:
        terms = 0
    integ, bend = moments(y, terms)
    val = np.zeros_like(s, dtype=complex)
    cy, cyy, cs, cys, css = (val.copy() for _ in range(5))
    coeff = 1.+0j
    ia = 1j*mu*(2.*phase/np.pi)
    for k in range(terms+1):
        sk = s**k
        ds = k*s**(k-1) if k else 0.
        dds = k*(k-1)*s**(k-2) if k > 1 else 0.
        fk = f**k
        df = k*f**(k-1)*fy if k else 0.
        value = integ[k]+1j*s*bend[k]
        cyval = fk*(1.+1j*s*gp)
        val += coeff*sk*value
        cs += coeff*(ds*value+1j*sk*bend[k])
        css += coeff*(dds*value+2j*ds*bend[k])
        cy += coeff*sk*cyval
        cys += coeff*(ds*cyval+1j*sk*fk*gp)
        cyy += coeff*sk*(df*(1.+1j*s*gp)+1j*s*fk*gpp)
        coeff *= ia/(k+1)
    return val, cy, cs*sz, cyy, cys*sz, css*sz**2+cs*szz


def deform(jet, phase, mu, terms):
    """Apply DG and D2G to all real chart jets at the same material point."""
    y = jet[..., :, 1]
    z = jet[..., :, 2]
    val, cy, cz, cyy, cyz, czz = deformation_derivatives(
        y[..., 0], z[..., 0], phase, mu, terms)
    complex_jet = cy[..., None]*y + cz[..., None]*z
    complex_jet[..., 0] = val
    for target, left, right in ((3,1,1),(4,1,2),(5,2,2)):
        complex_jet[..., target] += (cyy*y[..., left]*y[..., right]
            + cyz*(y[..., left]*z[..., right]+z[..., left]*y[..., right])
            + czz*z[..., left]*z[..., right])
    result = jet.copy()
    result[..., :, 1] = complex_jet.real
    result[..., :, 2] = z + complex_jet.imag
    return result


class World:
    def __init__(self, *, order=22, terms=8, amplitude=MU):
        if order < 6 or terms < 3 or not 0. <= amplitude <= MU:
            raise ValueError("Invalid evaluation precision or spatial amplitude")
        self.order = int(order)
        self.terms = int(terms)
        self.amplitude = float(amplitude)

    def _profile(self, chart, u, phase):
        cap, turn = stationary(self.order)
        ar, az = arcs(phase, self.order)
        J = 2.*turn[1].end
        height = J + 2.*az.end
        if chart in ("lower_cap", "upper_cap"):
            top = chart == "upper_cap"
            z = cap(u)
            z[..., 0] -= cap.end
            z -= bump(u, MARK[int(top)])
            if top:
                z = -z
                z[..., 0] += height
            return np.stack((u, np.ones_like(u), np.zeros_like(u)), axis=-1), z
        if chart in ("outgoing", "returning"):
            r = ar(u)
            r[..., 0] += A
            z = az(u)
            if chart == "returning":
                z = -z
                z[..., 0] += height
            return r, z
        if chart != "turn":
            raise ValueError("Unknown five-chart material address")
        if np.any((u < 0.) | (u > 1.)):
            raise ValueError("Turn coordinate is outside [0,1]")
        second = u > .5
        v = np.where(second, 1.-u, u)
        r, z = turn[0](v), turn[1](v)
        r[..., 0] += A+ar.end
        r[..., 1] *= np.where(second, -1., 1.)
        z[..., 0] = np.where(second, J-z[..., 0], z[..., 0])+az.end
        z[..., 2] *= np.where(second, -1., 1.)
        return r, z

    def chart(self, chart, u, phi, phase):
        phase = float(phase)
        if not 0. <= phase <= np.pi/2:
            raise ValueError("Phase must lie in its fixed physical interval")
        u, phi = np.broadcast_arrays(np.asarray(u, float), np.asarray(phi, float))
        r, z = self._profile(chart, u, phase)
        R, Ru, Ruu = np.moveaxis(r, -1, 0)
        Z, Zu, Zuu = np.moveaxis(z, -1, 0)
        cs, sn = np.cos(phi), np.sin(phi)
        j = np.zeros(u.shape+(6,3))
        j[..., :, 0] = LX*np.stack((R*cs,Ru*cs,-R*sn,Ruu*cs,-Ru*sn,-R*cs),-1)
        j[..., :, 1] = LY*np.stack((R*sn,Ru*sn,R*cs,Ruu*sn,Ru*cs,-R*sn),-1)
        j[..., 0, 2], j[..., 1, 2], j[..., 3, 2] = Z, Zu, Zuu
        return deform(j, phase, self.amplitude, self.terms)

    def cap_xy(self, chart, x, y, phase):
        """Regular pole and nonpole jets in BEFORE-affine cap coordinates."""
        if chart not in ("lower_cap", "upper_cap"):
            raise ValueError("Cartesian disk coordinates require a polar cap")
        phase = float(phase)
        if not 0. <= phase <= np.pi/2:
            raise ValueError("Phase must lie in its fixed physical interval")
        x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float))
        rad = np.hypot(x,y)
        _, z = self._profile(chart,rad,phase)
        Z, d, dd = np.moveaxis(z,-1,0)
        ex = np.divide(x,rad,out=np.zeros_like(x),where=rad>0.)
        ey = np.divide(y,rad,out=np.zeros_like(y),where=rad>0.)
        a = np.divide(d,rad,out=np.array(dd,copy=True),where=rad>0.)
        j = np.zeros(x.shape+(6,3))
        j[...,0,0],j[...,1,0] = LX*x,LX
        j[...,0,1],j[...,2,1] = LY*y,LY
        j[..., :, 2] = np.stack((Z,d*ex,d*ey,a+(dd-a)*ex**2,
                                 (dd-a)*ex*ey,a+(dd-a)*ey**2),-1)
        return deform(j, phase, self.amplitude, self.terms)

    def parameters(self):
        """Exact addresses needed to sample material transitions and witnesses."""
        return dict(charts=CHARTS, jet_order=JETS, phase_interval=(0., np.pi/2),
                    cap_radii=(0.,*MARK,RF,RF+.03*(A-RF),A-.03*(A-RF),A),
                    turn_breaks=(0.,.498,.5,.502,1.),
                    channel_interval=(0.,S), midpoint=S/2,
                    bend_centers=CENTERS,bend_halfwidth=HALF,
                    bend_Y_breaks=tuple(c+HALF*v for c in CENTERS
                                        for v in (-1.,-.5,.5,1.)),
                    cap_horizontal_grip=(-1.,1.,-.130,-.120),
                    angular_deformation_Y=(.025,.125),ambient_height=(.13,2.05),
                    precision=(self.order,self.terms),amplitude=self.amplitude)
