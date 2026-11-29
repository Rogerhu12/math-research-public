"""Exact interval operands for the original R858 shoulder's negative/positive transition.

Each call is new scientific work. Input is the verified, naturally completed R851
terminal literal. Its ten IEEE coefficients are lifted exactly into the common
continuous R858 target. No metric or spatial evaluation takes place at import.
"""
import hashlib
import json
import struct
from fractions import Fraction as F
from r871_enneper_interval_equations import DEN,I,val,union,exp_minus


REAL_NATIVE="07044fbe391ef381dd971cd07e9e00be3f2ccd2e06de89e35b5a41fa6cd804f2"
TEN="95ac895c2d04215f7817c233f7d8405ad0737b5f82bb980e02e229d9055e2622"


def original_ten(native_bytes):
    if hashlib.sha256(native_bytes).hexdigest()!=REAL_NATIVE:
        raise ValueError("original R851 natural terminal identity mismatch")
    state=json.loads(native_bytes)["current"]
    row=state["q"][-10:]
    if state["frozen"]["sha256"]!=TEN or hashlib.sha256(struct.pack("<10d",*row)).hexdigest()!=TEN:
        raise ValueError("original frozen ten coefficients mismatch")
    return [F.from_float(x) for x in row]


def exp_point(i):
    if i<=0:
        return exp_minus(-i)
    return 1/exp_minus(i)


def exp_i(x):
    return I(exp_point(x.lo).lo,exp_point(x.hi).hi)


class J:
    """Taylor coefficients in the original radial material variable through order four."""
    def __init__(self,c):
        self.c=tuple(c)
        if len(self.c)!=5:
            raise ValueError("five coefficients required")

    @classmethod
    def constant(cls,x):
        return cls([val(x)]+[val(0)]*4)

    @classmethod
    def var(cls,x):
        return cls([x,val(1),val(0),val(0),val(0)])

    def __add__(a,b):
        b=jet(b)
        return J([x+y for x,y in zip(a.c,b.c)])

    __radd__=__add__

    def __neg__(a):
        return J([-v for v in a.c])

    def __sub__(a,b):
        return a+(-jet(b))

    def __rsub__(a,b):
        return jet(b)-a

    def __mul__(a,b):
        b=jet(b)
        return J([sum(a.c[i]*b.c[n-i] for i in range(n+1)) for n in range(5)])

    __rmul__=__mul__

    def __truediv__(a,b):
        b=jet(b)
        out=[]
        for n in range(5):
            rest=sum(b.c[i]*out[n-i] for i in range(1,n+1))
            out.append((a.c[n]-rest)/b.c[0])
        return J(out)

    def __rtruediv__(a,b):
        return jet(b)/a

    def exp(a):
        out=[exp_i(a.c[0])]
        for n in range(1,5):
            out.append(sum(i*a.c[i]*out[n-i] for i in range(1,n+1))/n)
        return J(out)


def jet(x):
    return x if isinstance(x,J) else J.constant(x)


def bpoly(ctrl,z):
    a=[jet(c) for c in ctrl]
    while len(a)>1:
        a=[(1-z)*x+z*y for x,y in zip(a,a[1:])]
    return a[0]


def controls(V,p,q,U,s0,s1,L):
    return [V,V+L*p/5,V+2*L*p/5+L*L*q/20,U-2*L*s0/5+L*L*s1/20,U-L*s0/5,U]


def structural():
    t0,rb,old,rate0,length,alpha=[F.from_float(x) for x in (.82,1.02,.22,.60,1.52,.30)]
    r=F(3,4)
    cut=F(1,512)
    sim=rb/old
    rate=sim*cut/(1-t0)
    w,wp,wpp=cut**4/2,2*cut**3,6*cut**2
    m=val(1+w*w).sqrt()
    # Place I on the left in arithmetic with dyadic structural enclosures.
    d1=1/m
    d2=val(w*wp/sim)/m.sq().sq()
    mt=val(-rate**2*w*wp/sim)/m
    mtt=val(rate**3/sim**2)*(val(wp**2)/(m*m.sq())+val(w*wpp)/m)
    hs=controls(val(rate0*(1+r*r)),val(2*r*rate0**2),val(2*rate0**3),
                m*rate,mt,mtt,val(t0))
    ds=controls(val(r*(1+r*r)),val((1+3*r*r)/(1+r*r)),val(4*r/(1+r*r)**3),
                val(rb-sim*cut),d1,d2,val(length))
    anti=[val(0)]
    for h in hs:
        anti.append(anti[-1]+h*F(t0,6))
    return (t0,length,alpha,hs,ds,anti,140*(val(length/t0)-sum(hs)/6))


def metric(tlo,thi,ten,kernel):
    t0,length,alpha,hctrl,dctrl,anti,amp=kernel
    if not 0<=tlo<=thi<t0:
        raise ValueError("one-sided actual first analytic segment required")
    t=J.var(union(tlo,thi))
    z=t/t0
    bump=z*(1-z)
    h=bpoly(hctrl,z)+(bump*bump*bump)*amp
    prim=z*z*z*z*(F(1,4)+z*(F(-3,5)+z*(F(1,2)-z/7)))
    ell=bpoly(anti,z)+prim*t0*amp
    rad=bpoly(dctrl,ell/length)
    smooth=z*z*z*(10+z*(-15+6*z))
    sp=t*(1-t)
    window=64*alpha*sp*sp*sp*(1-smooth)
    w=2*t-1
    coeff=[jet(1),w]
    for _ in range(3):
        coeff.append(2*w*coeff[-1]-coeff[-2])
    a,b=[window*sum(z*c for c,z in zip(ten[i:i+5],coeff)) for i in (0,5)]
    m=h*a.exp()
    d=rad*b.exp()
    # Convert the actual four t derivatives to repeated arclength derivatives.
    # Padding unknown high jets with zero is safe because each differentiation
    # discards one more unusable coefficient; only order-zero outputs are read.
    physical=[d]
    for _ in range(4):
        v=physical[-1]
        physical.append(J([i*v.c[i] for i in range(1,5)]+[val(0)])/m)
    return [m.c[0]]+[v.c[0] for v in physical]


def read_range(tlo,thi,ten,kernel):
    vals=metric(tlo,thi,ten,kernel)
    m,D,U,A,B,C=vals
    out={"t":[str(tlo),str(thi)],"m_D_and_four_ell_derivatives":[x.pack() for x in vals],
         "curvature":(-A/D).pack(),"conformal_speed":(m/D).pack(),
         "A_t":(m*B).pack(),"negative_K":A.lo>0,"positive_K":A.hi<0}
    if A.lo>0:
        e=3*U/2-2+D*B/(2*A)
        out.update(r_logk_r=e.pack(),r_omega_r=(U-1).pack(),
                   ell_derivative_of_r_logk_r=(3*A/2+(U*B+D*C)/(2*A)-D*B.sq()/(2*A.sq())).pack())
    return out
