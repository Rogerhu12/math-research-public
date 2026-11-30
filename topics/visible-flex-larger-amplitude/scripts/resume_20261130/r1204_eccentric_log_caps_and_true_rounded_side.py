"""R1204. Arbitrary-exponent affine material jets of the closed eccentric shell.

All quantities are recomputed from the fixed initial geometry. Use mpmath.
Each returned pair is (world origin, [offset,F_1,F_2,F_11,F_12,F_22]).
Only add origin + offset when the caller's precision can resolve both.
eccentric_jet uses (azimuth, log(radius/.30)) even at log radius -100000000.
Its inner disk Cartesian companion avoids the polar singularity at the center.
"""
from functools import lru_cache

from mpmath import mp


def number(x):
    return mp.mpf(str(x))


def q(x):
    if x <= 0: return mp.mpf(0)
    if x >= 1: return mp.mpf(1)
    return x**3 * (10 + x * (-15 + 6*x))


def q1(x):
    return 30*x**2*(1-x)**2 if 0 < x < 1 else mp.mpf(0)


def q2(x):
    return 60*x*(1-x)*(1-2*x) if 0 < x < 1 else mp.mpf(0)


def qint(x):
    if x <= 0: return mp.mpf(0)
    if x >= 1: return x-mp.mpf(".5")
    return x**4*(mp.mpf("2.5")+x*(-3+x))


def turn(s):
    radius, ease = mp.mpf("1.10"), mp.mpf(".003")
    d = radius*mp.pi/2 + ease
    def angle(u):
        if u <= ease: return ease*qint(u/ease)/radius
        if u >= d-ease: return mp.pi/2-ease*qint((d-u)/ease)/radius
        return (u-ease/2)/radius
    bounds = [0] + [v for v in (ease, d-ease) if 0 < v < s] + [s]
    dr = mp.quad(lambda u: mp.sin(angle(u)), bounds) if s else mp.mpf(0)
    dz = mp.quad(lambda u: mp.cos(angle(u)), bounds) if s else mp.mpf(0)
    return dr, dz, angle(s), q(s/ease)*q((d-s)/ease)/radius


@lru_cache(maxsize=12)
def endpoints(precision):
    with mp.workprec(precision):
        d = mp.mpf("1.10")*mp.pi/2 + mp.mpf(".003")
        dr, dz, _, _ = turn(d)
        return d, mp.mpf("3.20")-dr, mp.mpf(".60")+dz


def state(t):
    t = number(t)
    if not 0 <= t <= 1:
        raise ValueError("phase outside [0,1]")
    return mp.pi*t*t


def vec(x=0, y=0, z=0):
    return mp.matrix([x,y,z])


def normal_bump(r):
    scale, width = mp.mpf("1e-6"), mp.mpf(".05")
    u = (r-mp.mpf(".15"))/width
    if abs(u) >= 1:
        return (mp.mpf(0),)*3
    b = 1-u*u
    return (scale*b**4, -8*scale*u*b**3/width,
            scale*(48*u*u*b*b-8*b**3)/width**2)


def extra_length(r):
    lo, mid, hi = [mp.mpf(v) for v in (".10",".15",".20")]
    if r <= lo: return mp.mpf(0)
    end = min(r,hi)
    def integrand(v):
        dy = normal_bump(v)[1]
        return dy*dy/((mp.sqrt(1+dy*dy)+1)*v)
    return mp.quad(integrand,[lo]+([mid] if mid<end else [])+[end])


@lru_cache(maxsize=12)
def conformal_width(precision):
    with mp.workprec(precision):
        return 100000000+extra_length(mp.mpf(".30"))


def eccentric_jet(theta, log_ratio, sign, t):
    """All points with 0 < radius <= .30, in both eccentric cap charts."""
    theta, ell = map(number,(theta,log_ratio))
    if ell > 0 or sign not in (-1,1):
        raise ValueError("invalid eccentric chart")
    tau = state(t)
    r = mp.mpf(".30")*mp.exp(ell)
    g, gr, grr = normal_bump(r)
    slope = mp.sqrt(1+gr*gr)
    width = conformal_width(mp.prec)
    zeta = (ell+100000000+extra_length(r))/width
    phi = tau*q(zeta)
    p = tau*q1(zeta)*slope/width
    pp = tau*(q2(zeta)*slope*slope/width**2 + q1(zeta)*r*gr*grr/(slope*width))
    e = vec(mp.cos(theta+phi),mp.sin(theta+phi))
    v = vec(-e[1],e[0])
    ez = vec(z=sign)
    ztop = endpoints(mp.prec)[2]
    return vec(mp.mpf("1.60"),0,sign*ztop), [
        r*e+g*ez, r*v, r*(e+p*v)+r*gr*ez, -r*e, r*(v-p*e),
        r*((1-p*p)*e+(2*p+pp)*v)+(r*gr+r*r*grr)*ez]


def inner_disk_jet(local_x,local_y,sign,t):
    """Use local Cartesian displacements from the true eccentric pole."""
    state(t)
    x,y = map(number,(local_x,local_y))
    if sign not in (-1,1) or mp.hypot(x,y)>mp.mpf(".30")*mp.exp(-100000000):
        raise ValueError("outside the fixed open-grip disk")
    return vec(mp.mpf("1.60"),0,sign*endpoints(mp.prec)[2]), [
        vec(x,y),vec(1),vec(y=1),vec(),vec(),vec()]


def rotated_frame(tau):
    e=vec(mp.cos(tau),mp.sin(tau))
    v=vec(-e[1],e[0])
    a=mp.mpf("1.60")
    return vec(a-a*e[0],-a*e[1]),e,v


def side_jet(theta,s,t):
    """Material order (azimuth, signed meridian arclength from side center)."""
    theta,s=map(number,(theta,s))
    tau=state(t)
    rad,half=mp.mpf("3.20"),mp.mpf(".60")
    d,_,_=endpoints(mp.prec)
    if abs(s)>half+d:
        raise ValueError("outside side and end rounds")
    if abs(s)<=half:
        r,z,ang,speed=rad,s,mp.mpf(0),mp.mpf(0)
    else:
        sign=1 if s>0 else -1
        dr,dz,psi,k=turn(abs(s)-half)
        r,z,ang,speed=rad-dr,sign*(half+dz),-sign*psi,-k
    er=vec(mp.cos(theta+tau),mp.sin(theta+tau))
    et=vec(-er[1],er[0])
    ez=vec(z=1)
    origin,_,_=rotated_frame(tau)
    return origin,[r*er+z*ez,r*et,mp.sin(ang)*er+mp.cos(ang)*ez,
                   -r*er,mp.sin(ang)*et,speed*(mp.cos(ang)*er-mp.sin(ang)*ez)]


def marker(x,y,alpha):
    w=mp.mpf(".40")
    vx=(x+mp.mpf(".90"))/w
    vy=y/w
    b=1-vx*vx-vy*vy
    if b<=0:
        return mp.mpf(0)
    return mp.mpf("5e-6")*b**4*(1+(vx*mp.cos(alpha)+vy*mp.sin(alpha))/2)


def outer_face_jet(x,y,sign,t):
    """Original horizontal Cartesian face chart outside the .30 eccentric patch."""
    x,y=map(number,(x,y))
    tau=state(t)
    _,b,Z=endpoints(mp.prec)
    if sign not in (-1,1) or mp.hypot(x,y)>b or mp.hypot(x-mp.mpf("1.60"),y)<mp.mpf(".30"):
        raise ValueError("outside this cap chart")
    origin,e,v=rotated_frame(tau)
    ez=vec(z=1)
    if sign==1:
        fun=lambda a,b: marker(a,b,tau/2)
        f=fun(x,y)
        fx,fy,fxx,fxy,fyy=[mp.diff(fun,(x,y),n) for n in ((1,0),(0,1),(2,0),(1,1),(0,2))]
    else:
        f=fx=fy=fxx=fxy=fyy=mp.mpf(0)
    return origin,[x*e+y*v+(sign*Z+f)*ez,e+fx*ez,v+fy*ez,fxx*ez,fxy*ez,fyy*ez]


def original_gram(jet):
    """Apply separately to a zero-phase jet to freeze the reference chart."""
    _,v=jet
    return mp.matrix([[mp.fdot(v[i],v[j]) for j in (1,2)] for i in (1,2)])
