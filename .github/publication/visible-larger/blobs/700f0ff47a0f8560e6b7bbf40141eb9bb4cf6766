"""Fixed Cartesian torus and its genuinely three-component periodic shoulder fields."""
import math
import numpy as np
from scipy.interpolate import BPoly, BSpline
from numpy.polynomial.legendre import leggauss

R, RGRIP, LEVER, OUTRAD, ELLIPSE = 1.55, .91, 14.2, 4.30, .024
Z0, WIDTH, QUARTER, DISP = 3.10, 5.10, 1.64, .265
HALF = np.pi * R
A = 1 / R + 1 / RGRIP
ARC, SOFT, POS = .15, .032, .42
PLAT = (A * (ARC + SOFT / 2) - POS * SOFT) / POS
END = ARC + 2 * SOFT + PLAT
GQ, GW = leggauss(14)


class J:
    """Value, two partials and the three second partials of this same value."""
    __array_priority__ = 1000

    def __init__(self, v, x=0., y=0., xx=0., xy=0., yy=0.):
        self.d = tuple(np.asarray(a) for a in (v, x, y, xx, xy, yy))

    def __add__(self, o):
        o = lift(o)
        return J(*(a + b for a, b in zip(self.d, o.d)))
    __radd__ = __add__

    def __neg__(self):
        return J(*(-a for a in self.d))

    def __sub__(self, o):
        return self + -lift(o)

    def __rsub__(self, o):
        return lift(o) + -self

    def __mul__(self, o):
        a,b,c,d,e,f = self.d
        A0,B,C,D,E,F = lift(o).d
        return J(a*A0,b*A0+a*B,c*A0+a*C,d*A0+2*b*B+a*D,
                 e*A0+b*C+c*B+a*E,f*A0+2*c*C+a*F)
    __rmul__ = __mul__

    def __truediv__(self, o):
        return self * lift(o).pow(-1)

    def pow(self, exponent):
        if exponent == 0:
            return J(1.)
        if exponent == 1:
            return self
        v = self.d[0].astype(np.result_type(self.d[0].dtype, np.float64), copy=False)
        return self.compose(v**exponent, exponent*v**(exponent-1),
                            exponent*(exponent-1)*v**(exponent-2))

    def compose(self, g, g1, g2):
        _,b,c,d,e,f = self.d
        return J(g, g1*b, g1*c, g1*d+g2*b*b, g1*e+g2*b*c, g1*f+g2*c*c)


def lift(o):
    return o if isinstance(o, J) else J(o)


def cos(t):
    z = t.d[0]
    return t.compose(np.cos(z), -np.sin(z), -np.cos(z))


def sin(t):
    z = t.d[0]
    return t.compose(np.sin(z), np.cos(z), -np.sin(z))


def smooth(z):
    v = np.clip(z.d[0], 0., 1.)
    return z.compose(v**3*(10-15*v+6*v*v), 30*v*v*(1-v)**2,
                     60*v*(1-v)*(1-2*v))


def taper(s):
    x = np.abs(s)
    def ramp_integral(y):
        t = np.clip(y, 0, 1)
        return t**4*(2.5-3*t+t*t) + np.maximum(y-1, 0)
    def switch(y):
        t = np.clip(y, 0, 1)
        return t**3*(10-15*t+6*t*t)
    q1 = (x-ARC)/SOFT
    q2 = (x-ARC-SOFT-PLAT)/SOFT
    v = -A*x + SOFT*((A+POS)*ramp_integral(q1)-POS*ramp_integral(q2))
    k = -A + (A+POS)*switch(q1)-POS*switch(q2)
    return np.sign(s)*np.where(x>=END, 0, v), np.where(x>=END, 0, k)


def xy(z):
    return np.stack((z.real,z.imag),axis=-1)


def primitive(knots, val, der, const_rate=None):
    h = np.diff(knots)
    quadr = (knots[1:]+knots[:-1])[:,None]/2 + h[:,None]*GQ/2
    increments = h*np.sum(val(quadr)*GW,axis=1)/2
    if const_rate is not None:
        rate, flag = const_rate((knots[1:]+knots[:-1])/2)
        mid = (knots[1:]+knots[:-1])/2
        increments[flag] = (h*val(mid)*np.sinc(h*rate/(2*np.pi)))[flag]
    vals = np.r_[0j,np.cumsum(increments)]
    rows = np.stack((xy(vals),xy(val(knots)),xy(der(knots))),axis=1)
    return BPoly.from_derivatives(knots, rows), vals


class Curves:
    def __init__(self):
        breaks = np.array([ARC,ARC+SOFT,ARC+SOFT+PLAT,END])
        self.grid = np.unique(np.r_[np.linspace(-HALF/2,HALF/2,513),0.,breaks,-breaks])
        def t0(s):
            return -1j*np.exp(1j*s/R)
        def basis(s,j):
            d,k = taper(s)
            return t0(s)*(1j*d)**j/math.factorial(j)
        def basisder(s,j):
            return 1j*basis(s,j)/R + 1j*taper(s)[1]*basis(s,j-1)
        self.terms = [primitive(self.grid,lambda s,j=j:basis(s,j),
                         lambda s,j=j:basisder(s,j)) for j in range(1,9)]
        def full(s):
            return t0(s)*np.exp(1j*taper(s)[0])
        def rate(s):
            v=np.abs(s)
            return 1/R+taper(s)[1], ((v<ARC)|((v>ARC+SOFT)&
                           (v<ARC+SOFT+PLAT))|(v>END))
        self.full, self.knots = primitive(self.grid,full,
                                      lambda s:1j*rate(s)[0]*full(s),rate)
        center = self.evaluate(J(0.),J(1.))
        self.CX = center[0].d[0].item()-RGRIP
        self.CY = center[1].d[0].item()

    def evaluate(self,s,b):
        val = s.d[0]
        seg = np.floor((val+HALF/2)/HALF).astype(int)
        w = val-seg*HALF
        sign = np.where(seg%2,-1.,1.)
        zero = [-R*cos(s/R),-R*sin(s/R)]
        def term(poly,vs,exact=False):
            data = np.array([poly(w,i) for i in range(3)])
            if exact:
                k = np.clip(np.searchsorted(self.grid,w,side='right')-1,
                            0,len(self.grid)-2)
                left = self.grid[k]
                mid = (left+self.grid[k+1])/2
                am = np.abs(mid)
                flag = ((am<ARC)|((am>ARC+SOFT)&(am<ARC+SOFT+PLAT))|(am>END))
                slope = 1/R+taper(mid)[1]
                h = w-left
                tan = -1j*np.exp(1j*(left/R+taper(left)[0]))
                ts = tan*np.exp(1j*h*slope)
                ev=vs[k]+tan*h*np.sinc(h*slope/(2*np.pi))*np.exp(.5j*h*slope)
                data = np.where(np.asarray(flag)[None,...,None],
                       np.array([xy(ev),xy(ts),xy(1j*slope*ts)]),data)
            data[0] -= xy(vs[-1])/2
            return [s.compose(*(sign*z for z in data[...,j])) for j in range(2)]
        exact = term(self.full,self.knots,True)
        if np.all(b.d[0]==1) and all(np.all(y==0) for y in b.d[1:]):
            return exact
        if np.all(b.d[0]==0) and all(np.all(y==0) for y in b.d[1:]):
            return zero
        remainder = [v-w0 for v,w0 in zip(exact,zero)]
        out=list(zero)
        for j,(poly,vs) in enumerate(self.terms,1):
            pieces = term(poly,vs)
            for a in range(2):
                out[a] = out[a]+b.pow(j)*pieces[a]
                remainder[a] = remainder[a]-pieces[a]
        return [g+b.pow(9)*h for g,h in zip(out,remainder)]


def turn(v):
    e=.05
    y=np.clip(v/e,0.,1.)
    w=np.clip((1-v)/e,0.,1.)
    def prim(x):
        return x**3*(1-.5*x)
    f = np.where(v<e,e*prim(y),np.where(v>1-e,1-e-e*prim(w),v-e/2))
    rate = np.where(v<e,y*y*(3-2*y),np.where(v>1-e,w*w*(3-2*w),1))
    return np.pi*f/(2*(1-e)),np.pi*rate/(2*(1-e))


QUADGRID=np.unique(np.r_[np.linspace(0,1,129),.05,.95])
def quarter_t(v):
    return QUARTER*np.exp(1j*turn(v)[0])
QUADPOL,QUADVAL=primitive(QUADGRID,quarter_t,
                          lambda v:1j*turn(v)[1]*quarter_t(v))
# First component is rise. Second is outward travel.
RISE, RUN = QUADVAL[-1].real, QUADVAL[-1].imag


def rounded(v):
    q=[QUADPOL(v.d[0],j) for j in range(3)]
    return [v.compose(*(z[...,k] for z in q)) for k in range(2)]


def rot(x,y,a,center=0.):
    c=np.cos(a)
    k=np.sin(a)
    return center+c*(x-center)-k*y,k*(x-center)+c*y


# Charts use one angular label. Transverse traversal climbs the inner wall,
# crosses the upper face, descends outside and returns across the lower face.
CHARTS = ('central','upper-transition','upper-bow','upper-inner-round',
          'upper-flat','upper-outer-round','outer-upper','outer-middle',
          'outer-lower','lower-outer-round','lower-flat','lower-inner-round',
          'lower-bow','lower-transition')
SPLIT=1.47/WIDTH
BOW=.455


class Body:
    def __init__(self):
        self.curves=Curves()

    def field(self,chart,theta,frac,phase):
        theta,frac=np.broadcast_arrays(np.asarray(theta),np.asarray(frac))
        u,v=J(theta,1.),J(frac,0.,1.)
        d=DISP*phase
        inner=chart in (0,1,2,12,13)
        if inner:
            if chart==0:
                z=Z0*(2*v-1)
                b=J(1.)
                f=J(0.)
            else:
                upper=chart in (1,2)
                raw=v if upper else 1-v
                transition=chart in (1,13)
                w=SPLIT*raw if transition else SPLIT+(1-SPLIT)*raw
                z=(1 if upper else -1)*(Z0+WIDTH*w)
                b=1-smooth(raw) if transition else J(0.)
                f=J(0.) if transition else 64*BOW*raw.pow(3)*(1-raw).pow(3)
            x,y=self.curves.evaluate(R*u-d,b)
            x,y=rot(x,y,d/R)
            x=x-f*cos(u)
            y=y-f*sin(u)
        else:
            n=(-cos(u),-sin(u))
            a=LEVER/2
            den=(n[0]*n[0]+ELLIPSE**2*n[1]*n[1]).pow(.5)
            po=(a+OUTRAD*n[0]+a*n[0]/den,
                         OUTRAD*n[1]+a*ELLIPSE**2*n[1]/den)
            zbase=Z0+WIDTH
            if chart in (3,11):
                upper=chart==3
                rise,run=rounded(v if upper else 1-v)
                x,y=((R+run)*n[i] for i in range(2))
                z=(1 if upper else -1)*(zbase+rise)
            elif chart in (4,10):
                upper=chart==4
                q=v if upper else 1-v
                x,y=((1-q)*(R+RUN)*n[i]+q*(po[i]-RUN*n[i]) for i in range(2))
                z=J((1 if upper else -1)*(zbase+RISE))
            elif chart in (5,9):
                upper=chart==5
                rise,run=rounded(1-v if upper else v)
                x,y=(po[i]-run*n[i] for i in range(2))
                z=(1 if upper else -1)*(zbase+rise)
            else:
                x,y=po
                z=zbase*(1-2*((chart-6)+v)/3)
        x,y=rot(x,y,-d/R)
        x,y=rot(x,y-self.curves.CY,-d/RGRIP,self.curves.CX)
        y=y+self.curves.CY
        shape=theta.shape
        return np.stack([np.stack([np.broadcast_to(lift(c).d[k],shape)
                   for c in (x,y,z)],axis=-1) for k in range(6)],axis=-2)

    @staticmethod
    def side_at(chart,frac):
        if chart in (1,2):
            return 1, (SPLIT*frac if chart==1 else SPLIT+(1-SPLIT)*frac), (SPLIT if chart==1 else 1-SPLIT)
        if chart in (13,12):
            return -1,(SPLIT*(1-frac) if chart==13 else SPLIT+(1-SPLIT)*(1-frac)),(-SPLIT if chart==13 else SPLIT-1)
        return 0,frac,0.
