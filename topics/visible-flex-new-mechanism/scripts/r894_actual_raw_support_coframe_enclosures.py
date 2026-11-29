"""Rational boxes for the physical coframe of the R891/R892/R894 raw support cap.

Only the top named circle carries nonzero trace for arbitrary rotations. Both
tangents are expressed in the same pointwise orthonormal basis. The raw angle
derivative is per radian. All intervals cover complete closed cells.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb

from r894_certified_mass_energy_on_registered_tangent_boxes import I,interval,hull,wave
import r892_wide_heat_acceleration_with_two_returned_moments as wide

ZERO=interval(0)
ONE=interval(1)
A=Q(36,100)
B=Q(34,100)
E=Q(6,1000)
SHIFT=Q(42,100)
R=Q(105,1000)
T=Q(44,100)
L=Q(1,1000)
O=Q(1,10000)
G=T*T-O*T+2*O**2/7
W=Q(1,2**19)
S7=(1,0,0,0,-35,84,-70,20)
QMEASURE='R891-real-support-R892-physical-heat-R894-two-moment-wide-v1'

def ratio(a,b):return interval(a)/b

def power(v,n):
    if n==0:return ONE
    if n<0:return ratio(1,power(v,-n))
    if n==1:return interval(v)
    w=power(v,n//2).sq()
    return w*v if n%2 else w

def intersect(v,a,b):
    lo,hi=max(v.lo,a),min(v.hi,b)
    return I(lo,hi) if lo<=hi else None

def joined(values):
    if not values:raise ValueError('no analytic piece on full box')
    return I(min(v.lo for v in values),max(v.hi for v in values))

def endpoints(f,v):return joined([f(v.lo),f(v.hi)])

def root3(x):
    if x.lo<0:raise ArithmeticError('negative physical clock cube')
    def lo(v):
        # v below 10^6 for all physical clock boxes in this application.
        n=0;b=1
        while Q(b**3,2**228)<=v:b*=2
        while b-n>1:
            m=(b+n)//2
            if Q(m**3,2**228)<=v:n=m
            else:b=m
        return Q(n,2**76)
    a,b=lo(x.lo),lo(x.hi)
    return I(a,b+Q(int(b**3<x.hi),2**76))

def bern(coeff,k,x):
    return bern_poly(tuple(coeff),k,x)

@lru_cache(maxsize=65536)
def bern_poly(coeff,k,x):
    """Restriction to the endpoints of an interval in [0,1] in Bernstein form."""
    p=[Q(c)*comb(j,k) for j,c in enumerate(coeff) if j>=k]
    if not p:return ZERO
    # First convert power coefficients to the usual derivative polynomial.
    f=1
    for j in range(2,k+1):f*=j
    n=len(p)-1
    # Substitute x=lo+(hi-lo)t before the Bernstein conversion.
    h=x.hi-x.lo
    t=[sum(p[j]*comb(j,i)*x.lo**(j-i) for j in range(i,n+1))*h**i for i in range(n+1)]
    b=[f*sum(t[j]*Q(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]
    return hull(min(b),max(b))

@lru_cache(maxsize=32768)
def clock(u):
    def value(v):return T*(1-(1-v)**3*(1+2*v+3*v*v))
    t=hull(value(u.lo),value(u.hi))
    z=1-u;QQ=1+2*u+3*u.sq();qp=2+6*u
    d=T*z.sq()*(1+2*u+15*u.sq())
    dd=T*(-2*z*(1+2*u+15*u.sq())+z.sq()*(2+30*u))
    h=root3(interval(T/L)*QQ)
    h1=h*qp/(3*QQ)
    h2=h*(ratio(2,QQ)-2*qp.sq()/(9*QQ.sq()))
    y=z*h;yp=-h+z*h1;ypp=-2*h1+z*h2
    return t,d,dd,y,yp,ypp

@lru_cache(maxsize=32768)
def growth(t):
    inner=intersect(t,Q(0),O);later=intersect(t,O,T);opts=[]
    if inner is not None:
        f=(0,0,0,0,0,1,-1,Q(2,7))
        opts.append(tuple(O**(2-i)*bern(f,i,inner/O)/G for i in range(3)))
    if later is not None:
        opts.append((endpoints(lambda z:interval((z*z-O*z+2*O**2/7)/G),later),(2*later-O)/G,interval(2/G)))
    return tuple(joined([x[j] for x in opts]) for j in range(3))

@lru_cache(maxsize=32768)
def curve(v):
    # v is the true terminal y in [0,1]. Parameterise both polynomials in y.
    def mul(p,q):
        s=[Q(0)]*(len(p)+len(q)-1)
        for j,a in enumerate(p):
            for i,b in enumerate(q):s[i+j]+=a*b
        return s
    r=(1,0,0,-1)
    powers=[[Q(1)]]
    for _ in range(11):powers.append(mul(powers[-1],r))
    trim=mul(powers[3],[1,-1])
    c=Q(1,3);cs=[]
    for i in range(1,9):
        cs.append(c);c*=Q(3*i-1,3*(i+1))
    P=[Q(0)]*len(powers[11]);m=sum(cs)
    for j,a in enumerate(cs,1):
        for i,b in enumerate(powers[j+3]):P[i]+=a*b/m
    return tuple(tuple(bern(poly,k,v) for k in range(3)) for poly in (trim,P))

@lru_cache(maxsize=32768)
def trims(y,yp,ypp):
    v=intersect(y,Q(0),Q(1))
    if v is None:return ((ZERO,ZERO,ZERO),)*2
    tris=[]
    for f,d,dd in curve(v):
        z=(f,d*yp,dd*yp.sq()+d*ypp)
        tris.append(tuple(joined([v0,ZERO]) for v0 in z) if y.hi>1 else z)
    return tuple(tris)

@lru_cache(maxsize=32768)
def hard(p0,p1):
    c,s=wave(p0,p1,1);k,q=wave(p0,p1,3);delta=A*A-B*B
    h2=B*B+delta*c.sq();h=h2.sqrt();du=-delta*s*c;dv=-delta*(c.sq()-s.sq())
    rad=ratio(A*A*B*B,h2*h);rh=rad-8*E*k;R0=rh+R
    rp=-3*rad*du/h2+24*E*q
    rpp=rad*(15*du.sq()/h2.sq()-3*dv/h2)+72*E*k
    Ac=Q(65,100)-h+(Q(21,100)-SHIFT)*c-E*(k-c)
    Ap=(SHIFT-Q(21,100))*s-du/h+E*(3*q-s)
    LA=Q(65,100)-rh
    return c,s,rh,Ac,Ap,LA,R0,rp,rpp

def root_location(t,rr):
    # s+r*vel/sqrt(1+vel^2)=t. Both t->s and R->-s are monotone here.
    def solve(y,radius):
        a,b=Q(0),y
        for _ in range(60):
            mid=(a+b)/2
            # All quantities at the midpoint are rational except the positive
            # root. Compare their squares without allowing sign ambiguity.
            x=mid/O
            p=O*x**4*(5-6*x+2*x*x)/G
            vel=p*radius/4
            dif=y-mid
            if R*R*vel*vel>dif*dif*(1+vel*vel):b=mid
            else:a=mid
        return a,b
    a,_=solve(t.lo,rr.hi);_,b=solve(t.hi,rr.lo)
    return hull(a,b)

def neck_piece(t,H):
    _,_,_,Ac,Ap,LA,rr,rp,rpp=H
    s=root_location(t,rr);f,fp,fpp=growth(t);tau,v,acc=[k/4 for k in growth(s)]
    vel,accel,vg=v*rr,acc*rr,v*rp;ll=(1+vel.sq()).sqrt();l3=power(ll,3)
    den=l3+R*accel;off=R*vel.sq()/(ll*(ll+1))
    h=tau*rr+off-f*Ac;h1=tau*rp-f*Ap
    rad=tau*(rr+rpp)+off-R*vg.sq()/den-f*LA
    ht=vel-fp*Ac;htp=vg*l3/den-fp*Ap;htt=accel*l3/den-fpp*Ac
    opts=[]
    if t.lo<=W/2:opts.append((ONE,ZERO,ZERO))
    z=intersect(t,W/2,W)
    if z is not None:opts.append(tuple(bern(S7,k,(z-W/2)/(W/2))/(W/2)**k for k in range(3)))
    cut,ct,ctt=[joined([a[i] for a in opts]) for i in range(3)]
    return cut*rad,cut*ht+ct*h,cut*htp+ct*h1,cut*htt+2*ct*ht+ctt*h

@lru_cache(maxsize=32768)
def widejet(t):
    arr=[]
    for i,(a,b) in enumerate(zip(wide.KNOTS,wide.KNOTS[1:])):
        piece=intersect(t,a,b)
        if piece is None:continue
        x=(piece-a)/(b-a)
        arr.append(tuple(bern(row,0,x) for row in wide.tables()[0][i]))
    if t.hi>=wide.STOP:arr.append((ZERO,ZERO,ZERO))
    return [joined([r[i] for r in arr]) for i in range(3)]

def plusrow(vals,factor,terms):
    return tuple(a+factor*b for a,b in zip(vals,terms,strict=True))

def compose(rad,height,htp,htt,tu,tuu):
    return rad,height*tu,htp*tu,htt*tu.sq()+height*tuu

@lru_cache(maxsize=512)
def control_poly(i):
    # x^4(1-x)^8 T_i(2x-1) times the original exact normalization.
    window=[Q(0)]*4+[Q((-1)**j*comb(8,j)*3**12,2**8) for j in range(9)]
    a=[1];b=[-1,2]
    for _ in range(1,i):
        c=[0]*(len(b)+1)
        for j,v in enumerate(b):c[j]-=2*v;c[j+1]+=4*v
        for j,v in enumerate(a):c[j]-=v
        a,b=b,c
    Tj=a if i==0 else b
    poly=[Q(0)]*(len(Tj)+len(window)-1)
    for j,v in enumerate(Tj):
        for k,p in enumerate(window):poly[k+j]+=v*p
    return tuple(poly)

def support_field(u,p0,p1,terms):
    t,a,ap,y,yp,ypp=clock(u);H=hard(p0,p1)
    c,s,rh,Ac,Ap,LA,rr,rp,rpp=H
    ft,d,e=growth(t);f1=d*a;f2=e*a.sq()+d*ap
    (tr,b,bb),(_,v,vv)=trims(y,yp,ypp)
    vals=(rh+ft*LA-Q(35,100)*tr, f1*Ac-Q(35,100)*b-Q(21,100)*v*c,
          f1*Ap+Q(21,100)*v*s, f2*Ac-Q(35,100)*bb-Q(21,100)*vv*c)
    C=rr/4-Ac;C1=rp/4-Ap;LC=(rr+rpp)/4-LA
    for label,qval in terms:
        if qval==0:continue
        fam,i,j,k=label
        if fam=='heat_neck':
            z=intersect(t,Q(0),W)
            if z is None:continue
            v=neck_piece(z,H)
            if t.hi>W:v=tuple(joined([x,ZERO]) for x in v)
            vals=plusrow(vals,qval,compose(*v,a,ap))
        elif fam=='heat_body':
            z=intersect(t,W,T)
            if z is None:continue
            w=T-W
            Cbody=(0,0,0,0,0,0,Q(1,10),Q(-4,10),Q(6,10),Q(-4,10),Q(1,10))
            f,p,h=[bern(Cbody,n,(z-W)/w)/w**n for n in range(3)]
            vs=compose(f*LC,p*C,p*C1,h*C,a,ap)
            if t.lo<W:vs=tuple(joined([x,ZERO]) for x in vs)
            vals=plusrow(vals,qval,vs)
        elif fam=='wide_heat_acceleration':
            f,p,h=widejet(t)
            vals=plusrow(vals,qval,compose(f*LC,p*C,p*C1,h*C,a,ap))
        elif fam in ('support','turn','rim'):
            start={'support':Q(0),'turn':Q(7,8),'rim':Q(31,32)}[fam]
            z=intersect(u,start,Q(1))
            if z is None:continue
            width=1-start;x=(z-start)/width;co,si=wave(p0,p1,j)
            v=si if k else co;dv=j*(co if k else -si)
            f,p,h=[bern(control_poly(i),n,x)/width**n for n in range(3)]
            vs=(f*(1-j*j)*v,p*v,p*dv,h*v)
            if u.lo<start:vs=tuple(joined([x,ZERO]) for x in vs)
            amp=joined((interval(qval/10),interval(Q.from_float(.1*float(qval)))))
            vals=plusrow(vals,amp,vs)
        else:raise ValueError(f'unknown actual spatial coefficient {label}')
    if vals[0].lo<=0:raise ArithmeticError('strictly positive section radius unresolved on full cell')
    return a,ap,vals

class TopRawCoframe:
    """Bind the complete spatial coefficient material; the input angle is in turns."""
    def __init__(self,identity,labels,q):
        if len(set(map(tuple,labels)))!=len(labels):raise ValueError('duplicate spatial label')
        self.identity=identity
        self.terms=tuple((tuple(k),Q.from_float(float(v))) for k,v in zip(labels,q,strict=True))

    def box(self,u0,u1,p0,p1):
        u0,u1,p0,p1=map(Q,(u0,u1,p0,p1))
        if not 0<=u0<u1<=1 or not 0<=p0<p1<=1:raise ValueError('raw box outside true cap')
        u=I(u0,u1);a,ap,(rr,w,wp,ww)=support_field(u,p0,p1,self.terms)
        l2=a.sq()+w.sq()
        if l2.lo<=0:raise ArithmeticError('physical speed unresolved on full cell')
        l=l2.sqrt()
        if l.lo<=0:raise ArithmeticError('outward lower speed rounded to zero')
        bu=(a*ww-w*ap)/l2;bt=a*wp/l2
        b1=l-R*bu;b2=-R*bt;c1=wp;c2=rr+R*a/l
        det=b1*c2-b2*c1
        if det.lo<=0:raise ArithmeticError('physical offset Jacobian unresolved on full cell')
        return dict(world_identity=self.identity,cell=(u0,u1,p0,p1),
                    coordinates='raw_support_u_and_normal_theta_radians',
                    interpretation=QMEASURE,physical_top_theta_equals_named_angle=True,
                    unit_frame='e1=sin(b)n+cos(b)ez,e2=(-sin(theta),cos(theta),0)',
                    Xu=(b1,c1,ZERO),Xtheta=(b2,c2,ZERO),density=det,certified=True)
