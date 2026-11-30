"""R1148 continuum position and its Cartesian two-jet on every chart.

wall(angle,z), upper_lip/lower_lip(angle,b), upper_face/lower_face(x,y),
and upper_polar/lower_polar(angle,radial_fraction) are material charts.
face coordinates must be inside the end contour given by the lip at b=.010.
The polar center uses the regular Cartesian face chart for differential tests.

evaluate(chart,a,u,t,terms=()) returns stacked arrays p, a, u, aa, au, uu.
Each optional correction is (component,kx,ky,kz,temporal_degree,mode,weight),
where mode is 'sin' or 'cos'. All terms act on the same original world point.
There is no prescribed corrected terminal rim, upper cap, or wall.
"""
import numpy as np

SIDE = 3.13
HALF = 3.06
LIP = 0.010
OFFSET = 0.24
PADDING = 0.026
WAVE_HEIGHT = 0.166
WAVE_LENGTH = 2.04


class Jet:
    """Value, two first derivatives and three true second derivatives."""
    __array_priority__ = 1000

    def __init__(self, v, a=0., u=0., aa=0., au=0., uu=0.):
        self.v, self.a, self.u = v, a, u
        self.aa, self.au, self.uu = aa, au, uu

    def parts(self):
        return self.v, self.a, self.u, self.aa, self.au, self.uu

    def __add__(self, other):
        return Jet(*(x+y for x, y in zip(self.parts(), as_jet(other).parts())))

    __radd__ = __add__

    def __neg__(self):
        return Jet(*(-x for x in self.parts()))

    def __sub__(self, other):
        return self + (-as_jet(other))

    def __rsub__(self, other):
        return as_jet(other) - self

    def __mul__(self, other):
        y = as_jet(other)
        return Jet(self.v*y.v, self.a*y.v+self.v*y.a,
                   self.u*y.v+self.v*y.u,
                   self.aa*y.v+2*self.a*y.a+self.v*y.aa,
                   self.au*y.v+self.a*y.u+self.u*y.a+self.v*y.au,
                   self.uu*y.v+2*self.u*y.u+self.v*y.uu)

    __rmul__ = __mul__

    def chain(self, value, first, second):
        return Jet(value, first*self.a, first*self.u,
                   first*self.aa+second*self.a*self.a,
                   first*self.au+second*self.a*self.u,
                   first*self.uu+second*self.u*self.u)

    def inv(self):
        a = 1./self.v
        return self.chain(a, -a*a, 2*a*a*a)

    def __truediv__(self, other):
        return self*as_jet(other).inv()

    def __rtruediv__(self, other):
        return as_jet(other)*self.inv()


def as_jet(x):
    return x if isinstance(x, Jet) else Jet(x)


def sine(x):
    return x.chain(np.sin(x.v), np.cos(x.v), -np.sin(x.v))


def cosine(x):
    return x.chain(np.cos(x.v), -np.sin(x.v), -np.cos(x.v))


def root(x):
    a = np.sqrt(x.v)
    return x.chain(a, .5/a, -.25/(a*a*a))


def select(cond, y, n):
    return Jet(*(np.where(cond, a, b) for a, b in
                 zip(as_jet(y).parts(), as_jet(n).parts())))


def clamp01(x):
    return select(x.v < 0., 0., select(x.v > 1., 1., x))


def step(x):
    return x*x*x*(10.+x*(-15.+6.*x))


def inside01(x):
    return step(clamp01(x))


def poly(x, coefficients):
    v = Jet(0.)
    for coefficient in reversed(coefficients):
        v = v*x + coefficient
    return v


# Integrals on [0,h] of P(h)=10h^3-15h^4+6h^5 and P(h)^2.
def int_step(h):
    return poly(h, [0., 0., 0., 0., 2.5, -3., 1.])


def int_step_sq(h):
    return poly(h, [0., 0., 0., 0., 0., 0., 0., 100/7, -300/8,
                    345/9, -180/10, 36/11])


def clock(z):
    rising = z.v <= 0.
    h = clamp01(select(rising, 1.+z/HALF, 1.-z/HALF))
    b = step(h)
    i1 = HALF*int_step(h)
    i2 = HALF*int_step_sq(h)
    return (b, select(rising, i1, HALF-i1),
            select(rising, i2, 2*HALF*(181/462)-i2))


def mounting(z, d):
    b, i1, i2 = clock(z)
    vy, vz = .57*d*b, 1.-.073*d*b-.18*d*d*b*b
    m = root(vy*vy+vz*vz)
    return .57*d*i1, z-.073*d*i1-.18*d*d*i2, vy/m, vz/m


def horizontal(angle, padding):
    nx, ny = cosine(angle), sine(angle)
    h, hp = as_jet(padding), Jet(0.)
    for ax, ay in [(1., .001), (.0005, .020)]:
        axis_x, axis_y = ax*nx, ay*ny
        e = root(axis_x*axis_x+axis_y*axis_y)
        h = h+e
        hp = hp+((ay*ay-ax*ax)*nx*ny)/e
    return h*nx-hp*ny, h*ny+hp*nx, nx, ny


def section(angle, padding=PADDING+OFFSET):
    """Horizontal boundary point, parametrized by its actual outward angle."""
    x, y, _, _ = horizontal(as_jet(np.asarray(angle, dtype=float)), padding)
    return np.stack(np.broadcast_arrays(x.v, y.v), axis=-1)


def wave(z):
    trig = sine((np.pi/WAVE_LENGTH)*(z+HALF))
    f = WAVE_HEIGHT*trig*trig*trig*trig
    return select(np.abs(z.v) < HALF, f, 0.)


def cap_translation(sign, d):
    if sign < 0:
        return 0., 0.
    return .57*d*HALF, -.073*d*HALF-.18*d*d*(2*HALF*181/462)


def raw(chart, a, u, d):
    if chart == 'wall':
        yr, zr, uy, uz = mounting(u, d)
        x, y, _, _ = horizontal(a, PADDING+OFFSET+wave(u))
        return [x, yr+y*uz, zr-y*uy]
    if chart.startswith('upper_'):
        sign = 1
    elif chart.startswith('lower_'):
        sign = -1
    else:
        raise ValueError('unknown material chart')
    ty, tz = cap_translation(sign, d)
    name = chart.split('_', 1)[1]
    if name == 'lip':
        h = u/LIP
        b = step(h)
        inward = LIP*int_step(h)
        outward_height = u-inward
        c, s = 1.-b, b
        speed = root(c*c+s*s)
        padding = PADDING-inward+OFFSET*c/speed
        x, y, _, _ = horizontal(a, padding)
        return [x, y+ty, sign*(SIDE+outward_height+OFFSET*s/speed)+tz]
    z = sign*(SIDE+LIP/2+OFFSET)+tz
    if name == 'face':
        return [a, u+ty, as_jet(z)]
    if name == 'polar':
        x, y, _, _ = horizontal(a, PADDING-LIP/2)
        return [u*x, u*y+ty, as_jet(z)]
    raise ValueError('unknown material chart')


def band(x, left, right, transition):
    return (inside01((x-left+transition)/transition) *
            inside01((right+transition-x)/transition))


def grip_mask(original):
    x, y, z = original
    z_low = -(SIDE+LIP/2+OFFSET)
    return 1.-(band(x, -.98, .56, .025)*band(y, -.012, .012, .004)*
               band(z, z_low-.002, z_low+.002, .010))


def evaluate(chart, a, u, t, terms=()):
    """One material position and its own two-jet for the supplied coefficients."""
    if not 0. <= t <= 1.:
        raise ValueError('phase t must belong to [0,1]')
    av, uv = np.broadcast_arrays(np.asarray(a, dtype=float),
                                 np.asarray(u, dtype=float))
    aa, uu = Jet(av, a=1.), Jet(uv, u=1.)
    d = t*t
    xyz = raw(chart, aa, uu, d)
    if len(terms):
        reference = raw(chart, aa, uu, 0.)
        mask = grip_mask(reference)
        for component, kx, ky, kz, degree, mode, weight in terms:
            if component not in (0, 1, 2) or degree < 0 or int(degree) != degree:
                raise ValueError('invalid correction component or temporal degree')
            if mode not in ('cos', 'sin'):
                raise ValueError('mode must be cos or sin')
            phase = np.pi*(kx*reference[0]/2.+ky*reference[1]+kz*reference[2]/4.)
            factor = np.polynomial.chebyshev.chebval(
                2.*t-1., [0.]*int(degree)+[1.])
            spatial = cosine(phase) if mode == 'cos' else sine(phase)
            xyz[component] = xyz[component]+(weight*d*factor)*mask*spatial
    out = {}
    for i, name in enumerate(('p','a','u','aa','au','uu')):
        out[name] = np.stack([np.broadcast_to(item.parts()[i], av.shape)
                              for item in xyz], axis=-1)
    return out


def target(chart, a, u):
    """The fixed zero-phase position and pullback, including the real curved lips."""
    jet = evaluate(chart, a, u, 0.)
    a1, u1 = jet['a'], jet['u']
    return jet, np.stack([(a1*a1).sum(axis=-1), (a1*u1).sum(axis=-1),
                          (u1*u1).sum(axis=-1)], axis=-1)
