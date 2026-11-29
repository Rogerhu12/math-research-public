"""Interval arithmetic for physical six-jets and ordered normal balls in a true chart."""
import math
from fractions import Fraction as Q

from r857_complete_finite_shoulder_position_bounds import R, rng, rational, root, square


def interval(a,b):
    return R(rational(a).lo,rational(b).hi)


def hull(values):
    return R(min(float(x.lo) for x in values),max(float(x.hi) for x in values))


def dot(v,w):
    return sum((a*b for a,b in zip(v,w,strict=True)),rng(0.))


def norm2(v):
    return sum((square(x) for x in v),rng(0.))


def cross(a,b):
    return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))


def constants(v):
    return (rng(v),)+(rng(0.),)*6


def scale(a,w):
    return tuple(v*w for v in a)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b,strict=True))


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b,strict=True))


def mul(a,b):
    x,r,s,rr,rs,ss,rrs=a
    y,d,e,dd,de,ee,dde=b
    return (x*y,r*y+x*d,s*y+x*e,rr*y+2*r*d+x*dd,
            rs*y+r*e+s*d+x*de,ss*y+2*s*e+x*ee,
            rrs*y+rr*e+2*rs*d+2*r*de+s*dd+x*dde)


def chain(a,f,fp,fpp,fppp):
    x,r,s,rr,rs,ss,rrs=a
    return (f,fp*r,fp*s,fp*rr+fpp*square(r),fp*rs+fpp*r*s,fp*ss+fpp*square(s),
            fp*rrs+fpp*(rr*s+2*r*rs)+fppp*square(r)*s)


def invroot(a):
    v=rng(1.)/root(a[0])
    return chain(a,v,-.5*v/a[0],.75*v/square(a[0]),-1.875*v/(square(a[0])*a[0]))


def power(a,n):
    p=constants(1.)
    for _ in range(n):
        p=mul(p,a)
    return p


def polynomial(a,coefficients):
    out=constants(0.)
    for c in reversed(coefficients):
        out=add(mul(out,a),constants(c))
    return out


def smooth(a):
    v=a[0]
    if v.hi<=0: return constants(0.)
    if v.lo>=1: return constants(1.)
    cut=R(max(0.,float(v.lo)),min(1.,float(v.hi)))
    clipped=(cut,*a[1:])
    inside=polynomial(clipped,(0,0,0,10,-15,6))
    if v.lo>=0 and v.hi<=1: return inside
    choices=[inside]
    if v.lo<=0:choices.append(constants(0.))
    if v.hi>=1:choices.append(constants(1.))
    return tuple(hull(row) for row in zip(*choices,strict=True))


def columns(world):
    if len(world)!=3 or any(len(j) not in (6,7) for j in world):
        raise ValueError('world must contain three ordered scalar six-jets')
    for jet in world:
        for x in jet:
            if not (math.isfinite(float(x.lo)) and math.isfinite(float(x.hi)) and x.lo<=x.hi):
                raise ValueError('invalid world jet interval')
    return tuple(zip(*(j[:6] for j in world),strict=True))


def bounds(x):
    return [float(x.lo),float(x.hi)]


def sylvester(a,b,c):
    det=a*c-square(b)
    return dict(passed=bool(a.lo>0 and c.lo>0 and det.lo>0),
                diagonal=[bounds(a),bounds(c)],off_diagonal=bounds(b),determinant=bounds(det))


def near(connector_world,tau):
    """All 0/1/2 jets must enclose the whole convex connector in one material chart."""
    x,j,k,h,l,m=columns(connector_world)
    area_vec=cross(j,k)
    area=root(norm2(area_vec))
    if area.lo<=0:
        return dict(passed=False,reason='immersion unresolved',area=bounds(area))
    base=(norm2(j),dot(j,k),norm2(k))
    singular=sylvester(*base)
    first=[rng(area.lo)*v for v in base]
    second=[dot(area_vec,z)*tau for z in (h,l,m)]
    by_sign={str(e):sylvester(*[a-e*b for a,b in zip(first,second,strict=True)]) for e in (-1,1)}
    return dict(passed=bool(singular['passed'] and all(d['passed'] for d in by_sign.values())),
                area=bounds(area),averaged_jacobian=singular,normal_ball=by_sign)


def far(first,second,tau):
    """Test four ordered signs and separate distinct parameter labels."""
    a,b=columns(first),columns(second)
    d=tuple(v-u for u,v in zip(a[0],b[0],strict=True))
    d2=norm2(d)
    if d2.lo>4*square(tau).hi:
        return dict(passed=True,method='all chords longer than twice radius',distance2=bounds(d2))
    rows=[]
    for v,sign in ((a,1),(b,-1)):
        c=cross(v[1],v[2]);m=root(norm2(c))
        if m.lo<=0:return dict(passed=False,reason='immersion unresolved',distance2=bounds(d2))
        proj=sign*dot(c,d)/m
        for e in (-1,1):
            gap=d2-2*e*tau*proj
            center=tuple(z-((sign*e)*tau)*n/m for z,n in zip(d,c,strict=True))
            sphere=norm2(center)-square(tau)
            if max(gap.lo,sphere.lo)>min(gap.hi,sphere.hi):
                raise ArithmeticError('independent chord enclosures are disjoint')
            rows.append([float(max(gap.lo,sphere.lo)),float(min(gap.hi,sphere.hi))])
    return dict(passed=bool(d2.lo>0 and min(x[0] for x in rows)>=0),
                violation=bool(any(x[1]<0 for x in rows)),distance2=bounds(d2),ordered_signs=rows)

