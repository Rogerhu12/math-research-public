"""Directed-dyadic enclosure of the first isolated fourth-order 52 pairing.

The sharp annulus has inner radius exp(-L), outer radius one and L=pi/(2
sqrt(52^2-1)). Its only incoming positive angular mode is 13, normalized by
unit value at the inner circle. Compute the forced modes 26 and 39 with
no exterior growing homogeneous term, then the actual 52 matching defect.
No empirical input, floating-point eigensolver or quadrature is used.
"""
import argparse
import hashlib
import json
from dataclasses import dataclass
from fractions import Fraction
from math import factorial, isqrt
from pathlib import Path
from time import monotonic_ns


@dataclass(frozen=True)
class I:
    lo:int
    hi:int

    @classmethod
    def rational(cls,x):
        if isinstance(x,I):
            return x
        q=Fraction(x)
        n=q.numerator*S
        d=q.denominator
        return cls(n//d,-((-n)//d))

    def __add__(self,v):
        b=I.rational(v)
        return I(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__

    def __neg__(self):
        return I(-self.hi,-self.lo)

    def __sub__(self,v):
        return self+(-I.rational(v))

    def __rsub__(self,v):
        return I.rational(v)-self

    def __mul__(self,v):
        b=I.rational(v)
        vals=[u*w for u in (self.lo,self.hi) for w in (b.lo,b.hi)]
        return I(min(vals)//S,-((-max(vals))//S))
    __rmul__=__mul__

    def square(self):
        if self.lo<=0<=self.hi:
            return I(0,-((-max(self.lo*self.lo,self.hi*self.hi))//S))
        return self*self

    def inv(self):
        if self.lo<=0<=self.hi:
            raise ArithmeticError("interval division crosses zero")
        return I(S*S//self.hi,-((-S*S)//self.lo))

    def sqrt(self):
        if self.lo<0:
            raise ArithmeticError("negative interval square root")
        a,b=isqrt(self.lo*S),isqrt(self.hi*S)
        return I(a,b+(b*b<self.hi*S))

    def absup(self):
        return max(abs(self.lo),abs(self.hi))

    def record(self):
        return dict(dyadic_numerators=[str(self.lo),str(self.hi)],
                    approximate=[float(Fraction(self.lo,S)),float(Fraction(self.hi,S))],
                    sign=1 if self.lo>0 else (-1 if self.hi<0 else 0))


@dataclass(frozen=True)
class C:
    re:I
    im:I

    def __init__(self,re=0,im=0):
        object.__setattr__(self,"re",I.rational(re))
        object.__setattr__(self,"im",I.rational(im))

    @staticmethod
    def get(v):
        return v if isinstance(v,C) else C(v)

    def __add__(self,v):
        b=C.get(v)
        return C(self.re+b.re,self.im+b.im)
    __radd__=__add__

    def __neg__(self):
        return C(-self.re,-self.im)

    def __sub__(self,v):
        return self+(-C.get(v))

    def __rsub__(self,v):
        return C.get(v)-self

    def __mul__(self,v):
        b=C.get(v)
        return C(self.re*b.re-self.im*b.im,self.re*b.im+self.im*b.re)
    __rmul__=__mul__

    def __truediv__(self,v):
        b=C.get(v)
        den=(b.re.square()+b.im.square()).inv()
        return self*C(b.re*den,-b.im*den)

    def exp(self):
        if self.re.absup()+self.im.absup()>3*S:
            raise ArithmeticError("exponential tail radius exceeded")
        n=100
        total=term=C(1)
        for k in range(1,n+1):
            term=term*self*C(Fraction(1,k))
            total+=term
        # exp(3)<21. The absolute Taylor tail bounds each Cartesian part.
        err=I.rational(Fraction(21*3**(n+1),factorial(n+1))).hi
        return C(total.re+I(-err,err),total.im+I(-err,err))

    def real_record(self):
        if not self.im.lo<=0<=self.im.hi:
            raise ArithmeticError("the complex conjugate sum did not contain a real value")
        return self.re.record()


def atan_inverse(q):
    total=Fraction(0)
    for j in range(112):
        total+=Fraction((-1)**j,(2*j+1)*q**(2*j+1))
    # Positive next term after 112 terms of an alternating decreasing series.
    next_term=Fraction(1,225*q**225)
    return I(I.rational(total).lo,I.rational(total+next_term).hi)


def evaluate_ring(terms,pos):
    f=df=C()
    for power,coefficient in terms:
        e=C(1) if pos is None else (power*C(pos)).exp()
        f+=coefficient*e
        df+=power*coefficient*e
    return f,df


def evaluate_outer(terms):
    return sum(terms.values(),C()),sum((k*c for k,c in terms.items()),C())


def homogeneous(m,y,dy):
    v=I.rational(m*m-1).sqrt()
    a,b=C(1,v),C(1,-v)
    ca=(dy-b*y)/(a-b)
    return [(a,ca),(b,y-ca)]


def twice_mixed(p,a,q,b):
    # Twice the polarized Hessian determinant of two complex angular waves,
    # after removing exp((p+q)t+i(a+b)theta)/r^4.
    return ((p*p-p)*(q-b*b)+(p-a*a)*(q*q-q)
            +2*a*b*(p-1)*(q-1))


def source_ring(lower,n):
    src=[]
    for i in range(1,n//2+1):
        j=n-i
        fraction=Fraction(1,2) if i==j else Fraction(1)
        for p,c in lower[i]:
            for q,d in lower[j]:
                v=twice_mixed(p,13*i,q,13*j)
                src.append((p+q,c*d*v*C(fraction)))
    return src


def source_outer(lower,n):
    src={}
    for i in range(1,n//2+1):
        j=n-i
        fraction=Fraction(1,2) if i==j else Fraction(1)
        for p,c in lower[i].items():
            for q,d in lower[j].items():
                # All exterior powers are exact integers. Identically
                # holomorphic or antiholomorphic brackets vanish exactly.
                v=twice_mixed(p,13*i,q,13*j)
                if not v:
                    continue
                k=p+q-2
                src[k]=src.get(k,C())+c*d*C(v*fraction)
    return src


def certificate(bits):
    global S
    S=1<<bits
    pi=16*atan_inverse(5)-4*atan_inverse(239)
    nu=I.rational(52*52-1).sqrt()
    L=pi*I.rational(Fraction(1,2))*nu.inv()
    ring={1:homogeneous(13,C(1),C(13))}
    v,d=evaluate_ring(ring[1],L)
    outer={1:{13:(v+d/13)/2,-13:(v-d/13)/2}}
    rec=dict(precision_bits=bits,interval_unit="2^(-precision_bits)",
             width=L.record(),incident_growing=outer[1][13].real_record(),orders=[])
    for n in (2,3,4):
        m=13*n
        # gamma=r^(-2) on the ring, hence r^(-2)/gamma=1. The ring
        # operator has characteristic polynomial p^2-2p+m^2.
        pr=[(p,c/(p*p-2*p+m*m)) for p,c in source_ring(ring,n)]
        v,d=evaluate_ring(pr,None)
        forced=pr+homogeneous(m,-v,-d)
        f,df=evaluate_ring(forced,L)
        # Exterior gamma=1. A mode r^k has Euler divisor k^2-m^2.
        sout=source_outer(outer,n)
        pout={}
        for k,c in sout.items():
            if k*k==m*m:
                raise ArithmeticError("unhandled forced exterior Frobenius resonance")
            pout[k]=c/C(k*k-m*m)
        o,do=evaluate_outer(pout)
        mismatch=df+m*f-do-m*o
        gm=homogeneous(m,C(1),C(m))
        g,dg=evaluate_ring(gm,L)
        den=dg+m*g
        row=dict(order=n,frequency=m,ring_particular_terms=len(pr),exterior_powers=sorted(pout),
                 regular_matching_denominator=den.real_record(),
                 forced_outgoing_mismatch=mismatch.real_record())
        if n<4:
            # The inner regular coefficient cancels the growing exterior
            # mode; no incoming homogeneous n-th order wave is present.
            h=-mismatch/den
            ring[n]=forced+[(p,h*c) for p,c in gm]
            B=f+h*g-o
            outer[n]=dict(pout)
            outer[n][-m]=outer[n].get(-m,C())+B
            row.update(inner_regular=h.real_record(),exterior_decreasing=B.real_record())
        else:
            # The homogeneous denominator is identically 2*m*exp(L)*
            # cos(sqrt(m^2-1)*L), exactly zero by the definition of L.
            if den.re.lo>0 or den.re.hi<0:
                raise ArithmeticError("sharp 52 identity missing in the enclosure")
            row["coefficient_growing_on_outer_paraboloid"]=(mismatch/(2*m)).real_record()
        rec["orders"].append(row)
    rec["isolated_pairing_nonzero"]=bool(rec["orders"][-1]["forced_outgoing_mismatch"]["sign"])
    return rec


def run(out,precisions):
    start=monotonic_ns()
    readings=[certificate(p) for p in precisions]
    elapsed=monotonic_ns()-start
    doc=dict(identity="R935 isolated positive-angular 13-26-39-52 fourth-order transfer",
        exclusive_science_ns=elapsed,readings=readings,
        all_requested_precisions_exclude_zero=all(r["isolated_pairing_nonzero"] for r in readings))
    raw=(json.dumps(doc,separators=(",",":"),allow_nan=False)+"\n").encode()
    out.mkdir(parents=True,exist_ok=True)
    (out/"summary.json").write_bytes(raw)
    for r in readings:
        print("R935_52_TRANSFER",r["precision_bits"],json.dumps(r["orders"][-1],separators=(",",":")))
    print("R935_52_RECEIPT",elapsed,len(raw),hashlib.sha256(raw).hexdigest(),
          doc["all_requested_precisions_exclude_zero"],flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--bits",nargs="+",type=int,default=[144,220])
    a=p.parse_args()
    run(a.out,a.bits)
