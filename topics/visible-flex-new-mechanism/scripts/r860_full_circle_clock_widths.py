"""Directed full-circle widths for the actual R860 radial and angular material clocks."""
from fractions import Fraction as Q
import numpy as np
from r857_complete_finite_shoulder_position_bounds import R,rng,rational,root,square,trigonometric,up,down
from r860_all_angle_plane_meridians import T,RE,SIM,CUT

T0=.82
RATE=.60
OUT=SIM*CUT/(1-T0)
N=3


def normbound(x):
    return float(np.maximum(-x.lo,x.hi))


class I:
    """Taylor coefficients in the true raw angle, with outward real intervals."""
    def __init__(self,coeff):
        self.c=[rng(v) for v in coeff]+[R(0.)]*(N+1-len(coeff))
    def __add__(self,b):
        b=series(b);return I([x+y for x,y in zip(self.c,b.c)])
    __radd__=__add__
    def __neg__(self):return I([-v for v in self.c])
    def __sub__(self,b):return self+(-series(b))
    def __rsub__(self,b):return series(b)-self
    def __mul__(self,b):
        b=series(b);return I([sum((self.c[k]*b.c[n-k] for k in range(n+1)),R(0.)) for n in range(N+1)])
    __rmul__=__mul__
    def __truediv__(self,b):
        b=series(b);a=[]
        for n in range(N+1):
            a.append((self.c[n]-sum((b.c[k]*a[n-k] for k in range(1,n+1)),R(0.)))/b.c[0])
        return I(a)
    def __rtruediv__(self,b):return series(b)/self
    def sqrt(self):
        f=[root(self.c[0])]
        for n in range(1,N+1):
            f.append((self.c[n]-sum((f[k]*f[n-k] for k in range(1,n)),R(0.)))/(2*f[0]))
        return I(f)
    def der(self):return I([(n+1)*self.c[n+1] for n in range(N)])


def series(v):
    return v if isinstance(v,I) else I([v])


def mode(k,c,s):
    co,si=c[abs(k)],s[abs(k)] if k>=0 else -s[abs(k)]
    x=[];y=[];factor=R(1.)
    for j in range(4):
        x.append(co*factor);y.append(si*factor)
        co,si=-si,co
        factor=factor*rational(Q(k,j+1))
    return I(x),I(y)


def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(s,a):return tuple(x*s for x in a)
def deriv(a):return tuple(x.der() for x in a)
def dot(a,b):return sum((x*y for x,y in zip(a,b)),I([0.]))
def cross(a,b):return a[0]*b[1]-a[1]*b[0]


def piece(quad,i,total):
    C,S=trigonometric(3,quad,i,total)
    e=mode(1,C,S);f=mode(-3,C,S)
    u=plus(scale(T,e),scale(-T**3/3,f))
    ur=plus(e,scale(-T*T,f))
    xi=scale(1/dot(ur,ur).sqrt(),ur)
    Rlit=rational(Q.from_float(RE));Ti=rational(Q.from_float(T0))
    origin_rate=rational(Q.from_float(RATE));end_rate=rational(Q.from_float(OUT))
    a=dot(u,xi);diff=series(square(Rlit))-dot(u,u)
    D=diff/((a*a+diff).sqrt()+a)
    B=scale(D,xi);out=plus(u,B)
    # For a point on the actual outer circle, d arg(out)/dv is this ratio.
    g=cross(out,deriv(out))/dot(out,out)
    if g.c[0].lo<=0:raise ValueError('outer circle derivative unresolved')
    ans=[]
    for j in (0,1):
        y=out if j else u;ys=deriv(y)
        h1=scale(Ti*end_rate/Rlit,out) if j else scale(Ti*origin_rate,ur)
        h2=scale(0.,e) if j else scale(-2*T*square(Ti*origin_rate),f)
        J=cross(B,ys)
        if J.c[0].lo<=0:raise ValueError('unresolved planar end Jacobian')
        b=cross(h1,ys)/J;dv=cross(B,h1)/J
        if b.c[0].lo<=0:raise ValueError('unresolved true radial endpoint speed')
        rhs=plus(h2,plus(scale(-2*b*dv,deriv(B)),scale(-dv*dv,deriv(ys))))
        d=cross(rhs,ys)/J;ddv=cross(B,rhs)/J
        A=dv/b;A2=(ddv-A*d)/(b*b)
        dphi=g if j else series(1.)
        aj=A.der()/dphi;cj=A2.der()/dphi
        ans.append([float(b.c[0].lo),float(b.c[0].hi),normbound(d.c[0]),
                    normbound(aj.c[0]),normbound(cj.c[0])])
    return dict(endpoints=ans,outer_angle_derivative_upper=float(g.c[0].hi))


def certified_widths(book,source_identity,*,maximum=4096):
    if type(maximum)is not int or maximum<64 or maximum>16384:
        raise ValueError('bad angular enclosure refinement')
    def compute():
        rows=[];todo=[(q,i,32) for q in range(4) for i in range(32)]
        while todo:
            q,i,n=todo.pop()
            try:r=piece(q,i,n)
            except (ValueError,ArithmeticError,FloatingPointError):
                if n>=maximum:raise
                todo.extend(((q,2*i,n*2),(q,2*i+1,n*2)))
                continue
            rows.append([q,i,n,r])
        x=np.asarray([r['endpoints'] for *_,r in rows])
        low=np.min(x[:,:,0],axis=0);top=np.max(x[:,:,1],axis=0)
        acc=np.max(x[:,:,2],axis=0);ang1=np.max(x[:,:,3],axis=0);ang2=np.max(x[:,:,4],axis=0)
        m=float(down(1/max(1.,max(r['outer_angle_derivative_upper'] for *_,r in rows))))
        h=2.**-10
        while True:
            H=R(h)
            e=min(float((R(l)-H*c).lo) for l,c in zip(low,acc))
            mid=R(1.)-H*(R(top[0])+top[1])/R(2.)-square(H)*(R(acc[0])+acc[1])/R(7.)
            if e>0 and mid.lo>0:break
            h/=2
            if h==0:raise ArithmeticError('could not certify a radial window')
        k=2.**-9
        while True:
            K=R(k)
            loss=K*(R(ang1[0])+ang1[1])+square(K)*(R(ang2[0])+ang2[1])/R(2.)
            if loss.hi<m/2:break
            k/=2
            if k==0:raise ArithmeticError('could not certify an angular window')
        return dict(clock=h,angle=k,raw_circle_cells=rows,endpoint_speed_lower=low,second_abs=acc,
                    endpoint_angular_acceleration_derivative_abs=ang2,
                    endpoint_angular_velocity_derivative_abs=ang1,
                    clock_speed_lower=min(e,float(mid.lo)),fixed_x_material_angle_derivative_lower=float((R(m)-loss).lo))
    return book.unit('r860_directed_full_circle_material_clock_jacobian_and_two_widths',
                     [source_identity,maximum,'r860-two-coordinate-chart-enclosure-v1'],compute)
