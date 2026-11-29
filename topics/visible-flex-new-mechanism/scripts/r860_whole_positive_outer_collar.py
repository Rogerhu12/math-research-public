"""Positive R860 collar on the whole real mother interval, with the actual paid R855 cut.

All decisions about thin dyadic segments use rational positions. Every reported real
bound uses rational interval endpoints, including directed logarithms for point jets.
An enclosure of the primitive retains the full unintegrated tail and the common
normalizing constant. No binary spline at a collapsed pair of radial knots is used.
"""
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt

CUT = Q(1, 512)
OLD_R = Q.from_float(.22)
RB = Q.from_float(1.05)
SIM = RB / OLD_R
ZTOP = Q.from_float(-.45)
ZERO = Q(0)
ONE = Q(1)


def frac(value):
    if isinstance(value, (tuple, list)):
        return Q(int(value[0],16), int(value[1],16))
    return Q(value)


def pack(x):
    return [hex(x.numerator), hex(x.denominator)]


def pack_interval(v):
    return [pack(v[0]), pack(v[1])]


def unpack(v):
    return frac(v[0]), frac(v[1])


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def prod(x, y):
    terms = [a*b for a in x for b in y]
    return min(terms), max(terms)


def scalar(a, x):
    return prod((a,a),x)


def step(x):
    x = min(ONE,max(ZERO,x))
    return x**3*(10-15*x+6*x*x)


def dstep(x):
    return 30*x*x*(1-x)**2 if 0 < x < 1 else ZERO


def leaf_index(d):
    if not 0 < d <= CUT:
        raise ValueError("positive mother radius required")
    y = CUT/d
    n = y.numerator.bit_length()-y.denominator.bit_length()
    return n if 2**n <= y else n-1


def shoulders(L):
    u = L/OLD_R
    return ((Q(1,2)+u/2,u/2,-Q(1,2)),(Q(3,4)-u,2*u,ONE),(1-u,u/2,-Q(1,2)))


def phase(d,L):
    H,Hd = Q(1,2),ZERO
    for start,width,factor in shoulders(L):
        x=(d/L-start)/width
        H+=factor*step(x)
        Hd+=factor*dstep(x)/(L*width)
    return H,Hd


def sqrt_bounds(q,p):
    if q < 0:
        raise ValueError("negative rational square root")
    scale = 1 << p
    n = isqrt((q.numerator << (2*p)) // q.denominator)
    lo = Q(n,scale)
    return lo,lo if lo*lo == q else Q(n+1,scale)


@lru_cache(maxsize=50000)
def unit_powers(q,bits):
    out = [(q,q)]
    for _ in range(bits):
        p = out[-1]
        out.append((sqrt_bounds(p[0],96)[0],sqrt_bounds(p[1],96)[1]))
    return tuple(out)


def power_grid(q,k,bits):
    if k == 1 << bits:
        return q,q
    if not 0 <= k < 1 << bits:
        raise ValueError("nonunit height exponent")
    row = unit_powers(q,bits)
    lo,hi = ONE,ONE
    for i in range(1,bits+1):
        if k & (1 << (bits-i)):
            lo*=row[i][0]
            hi*=row[i][1]
    return lo,hi


def raw(d,H,bits):
    if d == 0:
        return ZERO,ZERO
    k=H*(1 << bits)
    q=256/d**2
    lo=power_grid(q,k.numerator//k.denominator,bits)[0]
    hi=power_grid(q,-((-k.numerator)//k.denominator),bits)[1]
    return scalar(d**5/32,(lo,hi))


def log_interval(q):
    if q <= 0:
        raise ValueError("positive logarithm input required")
    with localcontext() as c:
        c.prec=55
        c.Emax=999999999
        c.Emin=-999999999
        n,d=Decimal(q.numerator), Decimal(q.denominator)
        c.rounding=ROUND_FLOOR
        lo=(n/d).ln().next_minus()
        c.rounding=ROUND_CEILING
        hi=(n/d).ln().next_plus()
        return Q(lo),Q(hi)


def raw_jet(d,bits):
    if d == 0:
        return (ZERO,ZERO),(ZERO,ZERO)
    L=CUT/(1 << leaf_index(d))
    H,Hp=phase(d,L)
    W=raw(d,H,bits)
    scale0=(5-2*H)/d
    derivative=add((scale0,scale0),scalar(Hp,log_interval(256/d**2)))
    return W,prod(W,derivative)


class PositiveCollar:
    def __init__(self,book,mother,source_identity,*,subdivisions=8,depth=14,bits=12):
        if not (type(subdivisions) is int and 1 <= subdivisions <= 128 and
                type(depth) is int and 1 <= depth <= 120 and type(bits) is int and 3 <= bits <= 24):
            raise ValueError("invalid directed cap mesh")
        if len(mother) != 9:
            raise ValueError("nine original paid radial scalars required")
        self.book=book
        self.v,self.v1,self.M=(Q.from_float(float(x)) for x in mother[-3:])
        if not (0<self.v<Q(1,10**10) and 0<self.M and SIM*self.M<Q(21,10**9) and abs(self.v1/SIM)<Q(1,10**8)):
            raise ValueError("original cut does not satisfy the positive physical interface")
        self.d0=CUT/16
        while 2*(2*self.d0)**4>=self.M/4:
            self.d0/=2
        self.h=CUT/8
        while self.h*abs(self.v1)>=self.v/2 or self.h*(self.v+self.h*abs(self.v1))>=self.M/4:
            self.h/=2
        self.right=self.h*(self.v/2-self.h*self.v1/7)
        self.sub,self.depth,self.bits=subdivisions,depth,bits
        self.first=leaf_index(2*self.d0)
        self.key=[source_identity,[float(x).hex() for x in mother],subdivisions,depth,bits]
        upper=2*self.d0
        ci=self.integral_raw(upper)
        self.deep=ci[0],min(ci[1],2*upper**4)
        mass=60/(CUT-self.d0)
        self.coeff=scalar(mass,(self.M-self.right-self.deep[1],self.M-self.right-self.deep[0]))
        if self.coeff[0]<=0:
            raise ArithmeticError("positive residual mass lost by the directed enclosure")

    def chi(self,d):
        return 1-step((d-self.d0)/self.d0)

    def cell(self,n,upper):
        L=CUT/(1 << n)
        cuts={L/2,upper}
        for a,w,_ in shoulders(L):
            for d in (L*a,L*(a+w)):
                if L/2 < d < upper:
                    cuts.add(d)
        def make():
            lo=hi=ZERO
            ordered=sorted(cuts)
            for aa,bb in zip(ordered,ordered[1:]):
                h=(bb-aa)/self.sub
                for j in range(self.sub):
                    a,b=aa+j*h,aa+(j+1)*h
                    hz=(phase(a,L)[0],phase(b,L)[0])
                    lo+=h*self.chi(b)*raw(a,min(hz),self.bits)[0]
                    hi+=h*self.chi(a)*raw(b,max(hz),self.bits)[1]
            return pack_interval((lo,hi))
        return unpack(self.book.unit('r860_complete_true_positive_mother_cell_mass',
                          self.key+[n,pack(upper),pack(self.d0)],make))

    def integral_raw(self,d):
        if not 0 <= d <= 2*self.d0:
            raise ValueError("outside true original support")
        until=CUT/(1 << (self.first+self.depth))
        rem=min(d,until)
        box=(ZERO,2*rem**4)
        for n in range(self.first,self.first+self.depth):
            L=CUT/(1 << n)
            if d>L/2:
                box=add(box,self.cell(n,min(d,L)))
        return box

    def field(self,d):
        d=frac(d)
        if not 0<=d<=CUT:
            raise ValueError("outside closed positive collar")
        # Exact common traces use the same, defined-by-its-mass normalization.
        if d==0:
            return self.result((ZERO,ZERO),(ZERO,ZERO),(ZERO,ZERO))
        if d==CUT:
            return self.result((self.M,self.M),(self.v,self.v),(self.v1,self.v1))
        until=CUT/(1 << (self.first+self.depth))
        if d<=until:
            # No minimum positive floating-point radius. In the unresolved real
            # tail use algebraic proofs, including the complete remainder mass.
            ratio=256/d**2
            binary_upper=ratio.numerator.bit_length()-ratio.denominator.bit_length()+1
            wlim=8*d**3
            dlim=40*d*d+15*OLD_R*d*binary_upper
            return self.result((ZERO,2*d**4),(ZERO,wlim),(-dlim,dlim))
        I=self.integral_raw(min(d,2*self.d0))
        W,dW=(ZERO,ZERO),(ZERO,ZERO)
        if d<2*self.d0:
            a,da=raw_jet(d,self.bits)
            W=scalar(self.chi(d),a)
            der=-dstep((d-self.d0)/self.d0)/self.d0
            dW=add(scalar(self.chi(d),da),scalar(der,a))
        gap=CUT-self.d0
        u=max(ZERO,(d-self.d0)/gap)
        w=u**3*(1-u)**2
        du=(3*u*u*(1-u)**2-2*u**3*(1-u))/gap
        p=gap*(u**4/4-2*u**5/5+u**6/6)
        W=add(W,scalar(w,self.coeff))
        dW=add(dW,scalar(du,self.coeff))
        I=add(I,scalar(p,self.coeff))
        if d>CUT-self.h:
            s=(d-CUT+self.h)/self.h
            e=self.v+self.v1*(d-CUT)
            val,dval=step(s)*e,dstep(s)*e/self.h+step(s)*self.v1
            A=s**4*(Q(5,2)-3*s+s*s)
            B=s**5*(2-Q(5,2)*s+Q(6,7)*s*s)
            int_e=self.h*((self.v-self.h*self.v1)*A+self.h*self.v1*B)
            W=add(W,(val,val));dW=add(dW,(dval,dval));I=add(I,(int_e,int_e))
        return self.result(I,W,dW)

    def result(self,I,W,dW):
        z=add((ZTOP,ZTOP),scalar(-SIM,I))
        return dict(z=pack_interval(z),z_R=pack_interval(W),z_RR=pack_interval(scalar(-1/SIM,dW)))

    def all_depth(self):
        L=2*self.d0
        # Wraw<=8d^3 and the three quintic ramps are disjoint in each cell.
        q=log_interval(256/L**2)[1]
        raw_w=8*L**3
        raw_dw=40*L**2+15*OLD_R*L*q
        C=self.coeff[1]
        bound_w=raw_w+C+self.v+self.h*abs(self.v1)
        bound_dw=(raw_dw+Q(15,8)*raw_w/self.d0+5*C/(CUT-self.d0)
                  +Q(15,8)*(self.v+self.h*abs(self.v1))/self.h+abs(self.v1))
        rmin=RB-SIM*CUT
        return dict(original_raw_deep_cut=pack(self.d0),outer_physical_radius=pack(RB),
                    physical_z_interval=pack_interval((ZTOP-SIM*self.M,ZTOP)),
                    positive_slope_on_open_collar=True,hard_mass=pack(self.M),
                    mass_normalization_interval=pack_interval(self.coeff),
                    physical_slope_upper=pack(bound_w),radial_second_absolute_upper=pack(bound_dw/SIM),
                    surface_of_revolution_principal_abs_upper=pack(max(bound_w/rmin,bound_dw/SIM)),
                    literal_binary_shifted_spline_used=False)
