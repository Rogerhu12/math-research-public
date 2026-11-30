"""Physical R1190 level and the whole closed area equation.

phase in [0,1], blend in [0,1]. Centered height is Z. All calculations use
the actual finite cap-coordinate primitives and their position derivatives.
The quadrature in area() covers both pole disks and the complete periodic
wall. Refinement changes only integration resolution, never the target shape
parameters. No precomputed scientific output is imported.
"""
from functools import lru_cache
from math import pi
import numpy as np
from numpy.polynomial import polynomial as poly
from scipy.optimize import brentq

import r1176_finite_three_lobe_waist as waist

base = waist.base
WIDTH = .65
EASE = .08
MASS = .61


def constants(phase):
    if not 0. <= phase <= 1.:
        raise ValueError('phase outside [0,1]')
    tau = phase**2
    lam = 1. + .01*tau
    k = 1. - .96*tau/2.8
    rho = 1. - .02*tau
    c = 2.90 - .96*tau
    return tau, lam, k, rho, c, c + .505*(1.-rho)


def height(z, phase, blend):
    tau, _, k, rho, c, center = constants(phase)
    z = np.asarray(z, dtype=float)
    az = np.abs(z)
    sign = np.sign(z)
    m, mp, mpp, _ = base.vertical(np.maximum((az-center)/rho, 0.))
    p, pp, ppp = waist.waist(z/k)
    damp = 1.-.60*tau
    narrow = rho*m+damp*p
    n1 = sign*mp+damp*pp/k
    n2 = mpp/rho+damp*ppp/k**2
    # S(u)=u+integral_0^(w-u) (w-u-v) Q(v/ease) dv / mass.
    # Reuse the original primitive normalized from .01 to EASE.
    v, dp, dd, _ = base.primitive((WIDTH-az)*base.E/EASE)
    wide = az+(EASE/base.E)**2*v/MASS-c-.505
    w1 = sign*(1.-(EASE/base.E)*dp/MASS)
    w2 = dd/MASS
    return tuple((1.-blend)*a+blend*b for a,b in
                 ((narrow,wide),(n1,w1),(n2,w2)))


@lru_cache(maxsize=12)
def binomial_data(terms):
    if not 2 <= terms <= 48:
        raise ValueError('primitive terms must be in [2,48]')
    b = 1.
    records = []
    for j in range(1,terms+1):
        b *= (1.5-j)/j
        # (t^4(2.5 - 3t + t^2))^(2j), integrated on the easing cell.
        power = poly.polypow([2.5,-3.,1.],2*j)
        primitive = power/(np.arange(power.size)+8*j+1)
        records.append((b,primitive))
    return records


def horizontal_primitive(v, edge, coefficient, terms):
    """Value, first and second derivatives of the same finite polynomial.

    sqrt(1+coefficient*P'^2) is integrated by its finite binomial expansion.
    All arguments of the series are below .19 on the physical surface. The
    soft interval and the following exact quadratic-potential interval are
    integrated separately rather than differentiating a tabulated normal.
    """
    v = np.asarray(v,dtype=float)
    d = np.maximum(np.abs(v)-edge,0.)
    t = np.minimum(d/base.E,1.)
    slope, curvature = base.primitive(d)[1:3]
    signed = np.sign(v)
    value = v.copy()
    speed = np.ones_like(v)
    accel = np.zeros_like(v)
    cp = 1.
    for j,(b,primitive) in enumerate(binomial_data(terms),1):
        cp *= coefficient
        weight = b*cp
        soft = base.E**(2*j+1) * t**(8*j+1) * poly.polyval(t,primitive)
        u = np.maximum(d-base.E/2.,base.E/2.)
        rest = (u**(2*j+1)-(base.E/2.)**(2*j+1))/(2*j+1)
        value += signed*weight*(soft+rest)
        speed += weight*slope**(2*j)
        accel += signed*weight*(2*j)*slope**(2*j-1)*curvature
    return value,speed,accel


def speed_only(p, coefficient, terms):
    w = coefficient*p*p
    total = np.ones_like(w)
    power = np.ones_like(w)
    for b,_ in binomial_data(terms):
        power = power*w
        total += b*power
    return total


def ray(s, level, lam):
    """Positive material-coordinate polar root of lam G + J/lam = level."""
    cs,sn,level = np.broadcast_arrays(np.cos(s),np.sin(s),np.asarray(level))
    if np.any(level <= 0.):
        raise ValueError('ray needs a positive horizontal level')
    lo, hi = np.zeros_like(level),np.full_like(level,6.)
    for _ in range(52):
        mid = (lo+hi)*.5
        val = (lam*base.horizontal(mid*cs,base.A)[0]
               +base.horizontal(mid*sn,base.B)[0]/lam)
        lo,hi = np.where(val<level,mid,lo),np.where(val<level,hi,mid)
    return (lo+hi)*.5


@lru_cache(maxsize=16)
def quadrature(order):
    if not 3 <= order <= 64:
        raise ValueError('quadrature order must be between 3 and 64')
    x,w = np.polynomial.legendre.leggauss(order)
    return (x+1.)/2.,w/2.


def panel_rule(edges,order):
    nodes,weights = quadrature(order)
    edges = np.unique(np.asarray(edges,dtype=float))
    widths = np.diff(edges)
    return ((edges[:-1,None]+widths[:,None]*nodes).ravel(),
            (widths[:,None]*weights).ravel())


def height_breaks(phase):
    _,_,k,rho,_,c = constants(phase)
    last = c+1.01*rho
    fixed = [0.,WIDTH-EASE,WIDTH,c,c+.01*rho,c+rho,last,2.8*k]
    left=-2.80
    for h in (.25,.90,.25):
        for i in range(4):
            start=left+i*h
            fixed.extend(k*abs(w) for w in (start,start+.01,start+h-.01,start+h))
        left += 4.*h
    return sorted(set(x for x in fixed if 0. <= x <= last))


def area(phase, blend, *, resolution=1, order=8, terms=12):
    """Whole physical area, split at all vertical profile breakpoints.

    Every integration node represents a quadrature evaluation only. The
    resulting root is a numerical quadrature root; convergence is checked by
    repeating the same input at increased resolutions. Fourfold horizontal,
    twofold vertical reflection is exact for this area.
    """
    if not isinstance(resolution,int) or resolution<1:
        raise ValueError('resolution must be a positive integer')
    _,lam,_,rho,_,_ = constants(phase)
    ca,cb = 1.-lam**2,1.-lam**-2
    angular,wa = panel_rule(np.linspace(0.,pi/2.,12*resolution+1),order)
    cs,sn = np.cos(angular),np.sin(angular)
    raw = height_breaks(phase)
    edges = np.concatenate([np.linspace(a,b,resolution+1) for a,b in zip(raw,raw[1:])])
    zz,wz = panel_rule(edges,order)
    hh,hp,_ = height(zz,phase,blend)
    wall = 0.
    for start in range(0,len(zz),24):
        sl=slice(start,start+24)
        rr=ray(angular[None,:],.98-hh[sl,None],lam)
        px=lam*base.horizontal(rr*cs,base.A)[1]
        py=base.horizontal(rr*sn,base.B)[1]/lam
        denom=px*cs+py*sn
        ra=rr*(px*sn-py*cs)/denom
        rz=-hp[sl,None]/denom
        xx=ra*cs-rr*sn
        yy=ra*sn+rr*cs
        aa=speed_only(px/lam,ca,terms)
        bb=speed_only(py*lam,cb,terms)
        density=np.sqrt((aa*xx)**2+(bb*yy)**2+(aa*bb*rr*rz)**2)
        wall += np.dot(wz[sl],density@wa)
    # The entire graph tail from c'+1.01*rho to the polar rectangle,
    # including the flat polar rectangle and all four softened sectors.
    rim=ray(angular,.98-.505*rho,lam)
    radial,wr=panel_rule(np.linspace(0.,1.,12*resolution+1),order)
    r=radial[:,None]*rim
    gx=base.horizontal(r*cs,base.A)[1]
    jy=base.horizontal(r*sn,base.B)[1]
    aa=speed_only(gx,ca,terms)
    bb=speed_only(jy,cb,terms)
    graph=np.sqrt((aa*bb)**2+(bb*lam*gx)**2+(aa*jy/lam)**2)
    cap = wr @ ((r*rim*graph)@wa)
    return float(8.*(wall+cap))


@lru_cache(maxsize=32)
def initial_area(resolution,order,terms):
    return area(0.,0.,resolution=resolution,order=order,terms=terms)


@lru_cache(maxsize=256)
def area_root(phase,resolution=1,order=8,terms=12):
    kwargs=dict(resolution=resolution,order=order,terms=terms)
    initial=initial_area(resolution,order,terms)
    if phase==0.:
        return 0.,initial,initial,initial
    narrow=area(phase,0.,**kwargs)
    wide=area(phase,1.,**kwargs)
    if not narrow < initial < wide:
        raise ArithmeticError(f'finite area integral fails to bracket: {narrow},{initial},{wide}')
    def residual(blend):
        return area(phase,blend,**kwargs)-initial
    v=brentq(residual,0.,1.,xtol=4.e-15,rtol=1.e-14)
    return float(v),initial,narrow,wide
