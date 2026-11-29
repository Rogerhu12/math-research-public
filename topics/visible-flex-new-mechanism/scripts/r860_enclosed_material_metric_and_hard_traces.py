"""Exact positive R860 metric on the whole material; outward evaluation and original row debits."""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from math import comb,isqrt
import numpy as np
from r860_all_angle_plane_meridians import T,RB
from r860_actual_cap_clocks_and_full_Cartesian_tensor import RATE,T0
from r860_whole_positive_outer_collar import SIM,CUT,pack_interval,unpack,pack
from r860_shared_exact_hard_seam import OUT,RIM

P=240;S=1<<P
def bound(lo,hi):
    if lo>hi:raise ValueError('reversed true material interval')
    a,b=lo*S,hi*S
    return Q(a.numerator//a.denominator,S),Q(-((-b.numerator)//b.denominator),S)
def I(q):
    if isinstance(q,tuple):return q
    q=Q(q);return q,q
def add(x,y):
    a,b=I(x);c,d=I(y);return bound(a+c,b+d)
def neg(x):
    a,b=I(x);return -b,-a
def sub(x,y):return add(x,neg(y))
def mul(x,y):
    a,b=I(x);c,d=I(y);v=(a*c,a*d,b*c,b*d);return bound(min(v),max(v))
def div(x,y):
    a,b=I(y)
    if a<=0<=b:raise ValueError('true material denominator includes zero')
    return mul(x,bound(1/b,1/a))
def pw(x,n):
    y=I(1)
    for _ in range(n):y=mul(y,x)
    return y
def sqrtI(x):
    a,b=I(x)
    if a<0:raise ValueError('negative material norm')
    low=isqrt((a.numerator*S*S)//a.denominator);high=isqrt((b.numerator*S*S)//b.denominator)
    return Q(low,S),Q(high+(Q(high*high,S*S)<b),S)
def exppoint(x):
    with localcontext() as c:
        c.prec=62
        e=(Decimal(x.numerator)/Decimal(x.denominator))
        return Q(e.next_minus().exp().next_minus()),Q(e.next_plus().exp().next_plus())
def qfloat(x):return Q.from_float(float(x))
def midpoint(z):
    a,b=z;v=float((a+b)/2);q=qfloat(v);err=max(abs(q-a),abs(q-b))
    return v,float(np.nextafter(float(err),np.inf))
def controls(v,d,dd,y,dy,ddy,h):
    return [I(v),add(v,mul(h/5,d)),add(add(v,mul(2*h/5,d)),mul(h*h/20,dd)),
            add(sub(y,mul(2*h/5,dy)),mul(h*h/20,ddy)),sub(y,mul(h/5,dy)),I(y)]
def bern(C,x):
    # Exact rational material abscissa or a hull of true length coordinates.
    x=I(x)
    if x[0]<0 or x[1]>1:
        if x[1]<0 or x[0]>1:raise ValueError('true parameter lies outside the model band')
        x=(max(Q(0),x[0]),min(Q(1),x[1]))
    y=sub(1,x)
    while len(C)>1:C=[add(mul(y,a),mul(x,b)) for a,b in zip(C,C[1:])]
    return C[0]
def differentiated(C,h):
    n=len(C)-1
    return [mul(Q(n)/h,sub(b,a)) for a,b in zip(C,C[1:])]
def cheb(i,x):
    a,b=Q(1),x
    for _ in range(i):a,b=b,2*x*b-a
    return a
def log_basis(t,i):
    t=qfloat(t);t0=qfloat(T0)
    if t>=t0:return Q(0)
    u=t/t0
    return qfloat(.3)*64*(t*(1-t))**3*(1-u**3*(10-15*u+6*u*u))*cheb(i,2*t-1)
def power_to_bern(C):
    n=len(C)-1
    return [sum(Q(comb(k,j),comb(n,j))*C[j] for j in range(k+1)) for k in range(n+1)]
def elevate(C):
    n=len(C)
    return [C[0]]+[add(mul(Q(k,n),C[k-1]),mul(1-Q(k,n),C[k])) for k in range(1,n)]+[C[-1]]

class Target:
    def __init__(self,collar):
        t=qfloat(T);self.t0=u=qfloat(T0);vel=qfloat(RATE);self.length=L=qfloat(1.52)
        v,w=collar.v,collar.v1
        h=sqrtI(1+v*v)
        dd=mul(2/(CUT-collar.d0)**2,collar.coeff)
        outer_m=(mul(OUT,h),div(-OUT**2*v*w/SIM,h),
                 mul(OUT**3/SIM**2,add(div(w*w,pw(h,3)),div(mul(v,dd),h))))
        inside_m=(vel*(1+t*t),2*t*vel**2,2*vel**3)
        self.cm=controls(*inside_m,*outer_m,u)
        a=I(0)
        for ci in self.cm:a=add(a,ci)
        self.amp=mul(140,sub(L/u,div(a,6)))
        if self.amp[0]<=0 or min(x[0] for x in self.cm)<=0:
            raise ValueError('true positive central metric controls not verified')
        bump=power_to_bern([0,0,0,1,-3,3,-1])
        self.cm=[add(x,mul(self.amp,w)) for x,w in zip(elevate(self.cm),bump,strict=True)]
        self.anti=[I(0)]
        for bi in self.cm:self.anti.append(add(self.anti[-1],mul(u/7,bi)))
        self.cD=controls(t*(1+t*t),(1+3*t*t)/(1+t*t),4*t/(1+t*t)**3,
                         RIM-SIM*CUT,div(1,h),div(v*w/SIM,pw(h,4)),L)
        if min(x[0] for x in self.cD)<=0:raise ValueError('positive exact radius controls not verified')
        self.hard_m=[list(map(I,inside_m)),list(map(I,outer_m))]
        self.hard_D_t=[[I(t*(1+t*t)),I(vel*(1+3*t*t)),I(6*t*vel**2)],
                       [I(RIM-SIM*CUT),I(OUT),I(0)]]
    def central(self,t):
        d=qfloat(t)/self.t0
        if d==0 or d==1:
            j=int(d);return self.hard_m[j],self.hard_D_t[j]
        m=bern(self.cm,d);md=bern(differentiated(self.cm,self.t0),d)
        mdd=bern(differentiated(differentiated(self.cm,self.t0),self.t0),d)
        ell=div(bern(self.anti,d),self.length)
        R=bern(self.cD,ell);Re=bern(differentiated(self.cD,self.length),ell)
        Ree=bern(differentiated(differentiated(self.cD,self.length),self.length),ell)
        return [m,md,mdd],[R,mul(Re,m),add(mul(Ree,pw(m,2)),mul(Re,md))]

def material_table(collar,t,observed):
    target=Target(collar);m=[];R=[];mr=[];Rr=[];hard=[]
    for x in t:
        if x<=T0:
            a,b=target.central(x)
            if x in (0.,T0):hard.append(dict(t_hex=float(x).hex(),m=[pack_interval(y) for y in a],
                                                         D=[pack_interval(y) for y in b]))
        else:
            d=(1-qfloat(x))*CUT/(1-qfloat(T0))
            w=unpack(observed[float(x).hex()]['source_enclosure']['z_R'])
            a=[mul(OUT,sqrtI(add(1,pw(w,2))))]
            b=[I(RIM-SIM*d)]
        m.append(midpoint(a[0])[0]);R.append(midpoint(b[0])[0])
        mr.append(pack_interval(a[0]));Rr.append(pack_interval(b[0]))
    return dict(m=np.asarray(m),D=np.asarray(R),bounds_m=mr,bounds_D=Rr,
                true_hard_target_traces=hard,exact_positive_length=pack(target.length),
                true_integral_enclosure=pack_interval(target.anti[-1]))

def exact_directions(t,degree):
    return np.array([[float(log_basis(x,i)) for i in range(degree+1)] for x in t])

def design_error(t,degree,parameters,material,finite_m,finite_D):
    parameters=np.asarray(parameters).reshape(2,degree+1)
    out=np.empty((2,len(t)))
    for j,(row,native,bounds) in enumerate(zip(parameters,(finite_m,finite_D),
              (material['bounds_m'],material['bounds_D']),strict=True)):
        for i,x in enumerate(t):
            exponent=sum(qfloat(a)*log_basis(x,k) for k,a in enumerate(row) if a!=0)
            F=I(1) if exponent==0 else exppoint(exponent)
            lo,hi=mul(F,unpack(bounds[i]));q=qfloat(native[i])
            if lo<=0:raise ValueError('unenclosed positive designed material')
            out[j,i]=float(np.nextafter(float(max(abs(q-lo),abs(q-hi))/lo),np.inf))
    return out
