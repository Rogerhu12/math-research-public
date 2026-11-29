"""R915 fixed closed input, true mirror compression, and physical cap functions.
All finite chart derivatives use the same integral polynomials as the positions.
Run only under the public computation wrapper when used for scientific work.
"""

from functools import lru_cache
import numpy as np
from scipy.interpolate import BPoly, CubicSpline, PchipInterpolator
from math import comb

BETA, INNER, OUTER, GAMMA, PLATEAU = 1.22, .08, .16, 1.16, 4.5
GUARD, SOFTNESS, Z, B = .012, .001, 9.68, .025
RE, EE, RADIUS = 1.16, 1e-5, 1.
U, RHO, E, EPSILON = 8.24, 1.02, 1e-6, .008
ROLL = U + RHO*np.pi/2 + E
LIP = .006
TURN = RE*(BETA + np.pi/2) + EE
KAP = (1-np.cos(BETA)**2/np.cos(OUTER)**2)/np.sin(GAMMA)**2
WI = (np.sin(INNER)+GAMMA)/(1-SOFTNESS)
WO = (np.sin(BETA)-np.sin(OUTER)+GAMMA)/(1-SOFTNESS)
X0 = GUARD
X1 = X0 + WI
X2 = X1 + PLATEAU
X3 = X2 + WO
XE = X3 + GUARD
CUT = XE - .006
PER_BRANCH = (1, -1)


def step(v):
    q = np.clip(v, 0., 1.)
    return q**3*(10 + q*(-15 + 6*q))


def softclock(v):
    q = np.clip(v, 0., 1.)
    w = np.minimum(q, 1-q)
    z = np.clip(w/SOFTNESS, 0., 1.)
    prefix = np.where(w < SOFTNESS, SOFTNESS*z**4*(2.5-3*z+z*z),
                      w-SOFTNESS/2)/(1-SOFTNESS)
    return np.where(q < .5, prefix, 1-prefix)


def outer_angle(psi):
    return np.arccos(np.clip(np.cos(BETA)/np.sqrt(1-KAP*np.sin(psi)**2), -1., 1.))


def angles(x):
    x = np.minimum(np.abs(np.asarray(x, dtype=float)), XE)
    inner = (x >= X0) & (x <= X1)
    outer = (x >= X2) & (x <= X3)
    wi = (np.sin(INNER)+GAMMA)*softclock((x-X0)/WI)
    wo = (np.sin(BETA)-np.sin(OUTER)+GAMMA)*softclock((x-X2)/WO)
    lo = np.zeros_like(x)
    hi = np.full_like(x, GAMMA)
    for _ in range(47):
        a = (lo+hi)/2
        q = np.where(inner, a+np.sin(INNER*a/GAMMA),
                     np.sin(outer_angle(a))-np.sin(OUTER)+GAMMA-a)
        lift = np.where(inner, q < wi, q > wo)
        lo = np.where(lift, a, lo)
        hi = np.where(lift, hi, a)
    a = (lo+hi)/2
    psi = np.where(inner | outer, a, np.where((x > X1) & (x < X2), GAMMA, 0.))
    theta = np.where(inner, INNER*a/GAMMA, np.where(outer, outer_angle(a),
                     np.where(x < X0, 0., np.where(x > X3, BETA, INNER))))
    psi = np.where((x <= X0) | (x >= X3), 0., np.where((x >= X1) & (x <= X2), GAMMA, psi))
    theta = np.where(x <= X0, 0., np.where(x >= X3, BETA, np.where((x >= X1) & (x <= X2),
                     INNER+(OUTER-INNER)*step((x-X1)/PLATEAU), theta)))
    return theta, psi


def turn_angle(x, radius, softness, total):
    end = radius*total + softness
    y = np.clip(x, 0., end)
    m = np.minimum(y, end-y)/softness
    z = np.clip(m, 0., 1.)
    f = np.where(m < 1, z**4*(2.5-3*z+z*z), m-.5)*softness/radius
    return np.where(y < end/2, f, total-f)


def radial_angle(u):
    return (EPSILON*step(u/ROLL)+(1-2*EPSILON/np.pi)
            *turn_angle(np.asarray(u)-U, RHO, E, np.pi/2))


class Integral:
    """Segment-local C2 velocity and its single integrated Cartesian position."""
    def __init__(self, cuts, function, rest, density=.011):
        self.cuts = np.unique(cuts)
        self.data = []
        anchor = None
        for left, right in zip(self.cuts, self.cuts[1:]):
            count = max(8, int(np.ceil((right-left)/density))+1)
            local = np.linspace(0., 1., count)
            x = left + (right-left)*local
            val = function(x)
            cubic = CubicSpline(local, val, axis=0)
            der = cubic(local, 1)/(right-left)
            sec = cubic(local, 2)/(right-left)**2
            self.data.append([x, val, der, sec])
        for i in range(len(self.data)-1):
            d0, d1 = self.data[i], self.data[i+1]
            # The smaller side resolves actual short transitions at a shared cut.
            src, idx = (d0, -1) if np.diff(d0[0])[0] < np.diff(d1[0])[0] else (d1, 0)
            for k in (2, 3):
                q = src[k][idx].copy()
                d0[k][-1] = q
                d1[k][0] = q
        self.parts = []
        for x, val, der, sec in self.data:
            for ix in (0, -1):
                if np.min(abs(np.asarray(rest)-x[ix])) < 2e-12:
                    der[ix] = 0.
                    sec[ix] = 0.
            span = x[-1]-x[0]
            coeff = [[v, a*span, b*span**2] for v,a,b in zip(val,der,sec)]
            poly = BPoly.from_derivatives((x-x[0])/span, coeff)
            primitive = poly.antiderivative()
            if anchor is None:
                anchor = np.zeros(val.shape[-1])
            self.parts.append((poly,primitive,anchor.copy(),span))
            anchor += span*(primitive(1.)-primitive(0.))
        self.total = anchor
        del self.data

    def get(self, x, order=0):
        q = np.clip(np.asarray(x,dtype=float), self.cuts[0], self.cuts[-1])
        flat = q.ravel()
        idx = np.clip(np.searchsorted(self.cuts, flat, side='right')-1,0,len(self.parts)-1)
        result = np.empty((len(flat),len(self.total)))
        for i in np.unique(idx):
            mask = idx==i
            poly, primitive, anchor, span = self.parts[i]
            w = (flat[mask]-self.cuts[i])/span
            if order == 0:
                result[mask] = anchor+span*(primitive(w)-primitive(0.))
            else:
                result[mask] = poly(w, nu=order-1)/span**(order-1)
        return result.reshape(q.shape+(len(self.total),))


def halfcuts():
    return np.unique([0.,X0,X0+WI*SOFTNESS,X1-WI*SOFTNESS,X1,X2,
                      X2+WO*SOFTNESS,X3-WO*SOFTNESS,X3,XE])


@lru_cache(maxsize=300)
def half(t):
    tau = step(t/.9)
    def velocity(x):
        theta, psi = angles(x)
        return np.stack((np.cos(tau*psi), np.sin(tau*psi),
                         np.hypot(np.tan(theta), np.sin(tau*psi)), 1/np.cos(theta)),axis=-1)
    return Integral(halfcuts(), velocity,[0.,X0,X1,X2,X3,XE])


def graph(x,t,order=0):
    """Three rows f, G, upper z, extended on the two cap end chambers."""
    x = np.asarray(x,dtype=float)
    sign = np.sign(x)
    a = np.abs(x)
    h = half(float(t))
    row = h.get(a, order)
    if order == 0:
        return np.stack((XE-h.total[0]+sign*(row[...,0]+np.maximum(0.,a-XE)),
                         h.total[1]-row[...,1], Z-h.total[2]+row[...,2]),axis=-1)
    rf = sign**(order-1)*row[...,0]
    rg = -sign**order*row[...,1]
    rz = sign**order*row[...,2]
    return np.stack((np.where(a>XE,float(order==1),rf),
                     np.where(a>XE,0.,rg),rz),axis=-1)


class RadialWord:
    """Stable complementary turn and positive Bernstein velocities.

    Both radial displacements are integrals of these same finite velocities.
    The longitudinal slant velocity is their exact polynomial product p' (u/L)^3.
    """
    def __init__(self):
        cuts=[0.,U,U+E,ROLL-E,ROLL]
        x=np.unique(np.concatenate([np.linspace(a,b,max(10,1+int(np.ceil((b-a)/.008))))
                                    for a,b in zip(cuts,cuts[1:])]))
        theta=radial_angle(x)
        complement=EPSILON*step((ROLL-x)/ROLL)+(1-2*EPSILON/np.pi)*turn_angle(
            ROLL-x,RHO,E,np.pi/2)
        v=np.column_stack((np.where(theta<np.pi/4,np.sin(theta),np.cos(complement)),
                           np.where(theta<np.pi/4,np.cos(theta),np.sin(complement))))
        v[0]=[0.,1.];v[-1]=[1.,0.]
        slope=PchipInterpolator(x,v,axis=0)(x,1)
        slope[[0,-1]]=0.
        dx=np.diff(x)[:,None]
        coeff=np.stack((v[:-1],v[:-1]+dx*slope[:-1]/3,
                        v[1:]-dx*slope[1:]/3,v[1:]),axis=0)
        coeff=np.maximum(coeff,0.)
        self.vel=BPoly(coeff,x)
        self.pos=self.vel.antiderivative()
        lo=x[:-1]/ROLL;hi=x[1:]/ROLL
        power=np.stack((lo**3,lo**2*hi,lo*hi**2,hi**3),axis=0)
        h=np.zeros((7,len(lo)))
        for i in range(4):
            for j in range(4):
                h[i+j]+=comb(3,i)*comb(3,j)/comb(6,i+j)*coeff[i,:,1]*power[j]
        self.svel=BPoly(h,x)
        self.spos=self.svel.antiderivative()
        self.total=np.r_[self.pos(ROLL)-self.pos(0.),self.spos(ROLL)-self.spos(0.)]
    def get(self,u,order=0):
        u=np.clip(np.asarray(u,dtype=float),0.,ROLL)
        if order==0:
            v=self.pos(u)-self.pos(0.);h=self.spos(u)-self.spos(0.)
        else:
            v=self.vel(u,nu=order-1);h=self.svel(u,nu=order-1)
        return np.concatenate((v,h[...,None]),axis=-1)


@lru_cache(maxsize=1)
def radial():
    return RadialWord()


def radial_jet(u,order=0):
    q=radial().get(u,order)
    q[...,2] *= .001/radial().total[2]
    return q


@lru_cache(maxsize=1)
def endarc():
    def vel(w):
        a=BETA-turn_angle(w,RE,EE,BETA+np.pi/2)
        return np.stack((np.where(w >= TURN, 0., np.cos(a)),np.sin(a)),axis=-1)
    return Integral([0.,EE,TURN-EE,TURN],vel,[0.,TURN])


def sizes():
    sh = half(0.).total[3]
    side = 2*TURN+2*(Z+endarc().total[1])
    return sh, side, 4*sh+2*side


def inverse_x(arclength):
    goal = np.asarray(arclength)
    x = np.minimum(XE, np.abs(goal))
    H = half(0.)
    for _ in range(12):
        dx=(H.get(x)[...,3]-np.abs(goal))/H.get(x,1)[...,3]
        x=np.clip(x-dx,0.,XE)
    return np.copysign(x,goal)


def section(s,t):
    """Position, tangent and inward unit normal on the one cyclic section."""
    s=np.asarray(s,dtype=float)
    sh,side,period=sizes()
    v=s%period
    upper=v<=2*sh
    right=(v>2*sh)&(v<=2*sh+side)
    lower=(v>2*sh+side)&(v<=4*sh+side)
    pos=np.where(upper,v-sh,3*sh+side-v)
    x=inverse_x(np.clip(pos,-sh,sh))
    g=graph(x,t)
    dg=graph(x,t,1)
    mirror=np.where(upper,1.,-1.)
    core=np.stack((g[...,0],mirror*g[...,2]),axis=-1)
    V=np.stack((dg[...,0],mirror*dg[...,2]),axis=-1)
    V*=np.where(upper,1.,-1.)[...,None]
    V/=np.linalg.norm(V,axis=-1)[...,None]
    w=np.clip(np.where(right,v-2*sh,v-4*sh-side),0.,side)
    mid=2*(Z+endarc().total[1])
    first=w<=TURN
    last=w>=TURN+mid
    q=np.where(first,w,np.where(last,side-w,TURN))
    arc=endarc().get(q)
    av=endarc().get(q,1)
    ex=XE+arc[...,0]
    ez=np.where(first,Z+arc[...,1],
                np.where(last,-Z-arc[...,1],Z+endarc().total[1]-(w-TURN)))
    ev=np.stack((np.where(first,av[...,0],np.where(last,-av[...,0],0.)),
                 np.where(first|last,av[...,1],-1.)),axis=-1)
    ev/=np.linalg.norm(ev,axis=-1)[...,None]
    ext=np.stack((np.where(right,ex,2*(XE-half(float(t)).total[0])-ex),
                  np.where(right,ez,-ez)),axis=-1)
    ev*=np.where(right,1.,-1.)[...,None]
    arm=upper|lower
    p=np.where(arm[...,None],core,ext)
    tangent=np.where(arm[...,None],V,ev)
    normal=tangent[...,[1,0]]*np.array([1.,-1.])
    return p,tangent,normal


def original_height(x,u):
    """z, z_X, z_d, z_XX, z_Xd, z_dd of the real upper inner parallel."""
    x,u=np.broadcast_arrays(x,u)
    d=radial_jet(u)[...,0]
    q=np.clip(x,-XE,XE)
    for _ in range(10):
        slope=graph(q,0.,1)[...,2]
        second=graph(q,0.,2)[...,2]
        speed=np.hypot(1.,slope);a=slope/speed
        den=1+d*second/speed**3
        q=np.clip(q-(q+d*a-x)/den,-XE,XE)
    orig=graph(q,0.)
    slope=graph(q,0.,1)[...,2]; second=graph(q,0.,2)[...,2]
    speed=np.hypot(1.,slope);a=slope/speed
    qxx=second/(1+d*second/speed**3)
    return np.stack((orig[...,2]-d/speed,slope,-speed,qxx,-a*qxx,a*a*qxx),axis=-1)


def slice_data(label,u,arm,sg):
    u=np.asarray(u,dtype=float)
    a=radial_jet(u);v=radial_jet(u,1);w=radial_jet(u,2)
    x=label+a[...,2]
    z,zx,zd,zxx,zxd,zdd=np.moveaxis(original_height(x,u),-1,0)
    pt=np.stack((x,sg*(B+a[...,1]),arm*z),axis=-1)
    ou=np.stack((v[...,2],sg*v[...,1],arm*(zx*v[...,2]+zd*v[...,0])),axis=-1)
    o2=np.stack((w[...,2],sg*w[...,1],arm*(zx*w[...,2]+zd*w[...,0]+
                zxx*v[...,2]**2+2*zxd*v[...,2]*v[...,0]+zdd*v[...,0]**2)),axis=-1)
    return pt,ou,o2


def cap(x,z,sg,t):
    x,z=np.broadcast_arrays(x,z)
    q=graph(x,t)
    return np.stack((q[...,0],sg*(B+radial().total[1]-q[...,1]),z),axis=-1)


def endpoints(label,arm,sg,t):
    p=graph(label,t)
    bottom=np.array([p[0],sg*B,arm*p[2]])
    original=slice_data(label,np.array([ROLL]),arm,sg)[0][0]
    return bottom,cap(original[0],original[2],sg,t)


def complete_reference(s,u,sg,t=0.):
    p,_,j=section(s,t)
    dp=radial_jet(u)
    q=p+dp[...,:1]*j
    return np.stack((q[...,0],sg*(B+dp[...,1]),q[...,1]),axis=-1)
