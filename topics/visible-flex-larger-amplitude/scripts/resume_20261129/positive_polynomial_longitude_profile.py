"""R895 fixed rational positive packet. Both angular derivatives belong to the same joined scalar."""
from fractions import Fraction as F
from math import comb, factorial
from functools import lru_cache

import numpy as np
from scipy.interpolate import BPoly

A=F(1,4)
# The evaluator's physical break is a dyadic constant; all exact coefficient
# calculations below use this very break, including its small rounding.
WB=F.from_float(1.45945531)
AMP=F(9,10)
CHI=F(315,256)/A
COS=[F((-1)**(j//2),factorial(j)) if j%2==0 else F(0) for j in range(23)]


def add(u,v):
    return [(u[i] if i<len(u) else 0)+(v[i] if i<len(v) else 0) for i in range(max(len(u),len(v)))]


def product(u,v):
    out=[F(0)]*(len(u)+len(v)-1)
    for i,a in enumerate(u):
        for j,b in enumerate(v):
            out[i+j]+=a*b
    return out


def compose(u,a,b):
    return [b**j*sum(c*comb(i,j)*a**(i-j) for i,c in enumerate(u) if i>=j) for j in range(len(u))]


def derivative(u):
    return [i*c for i,c in enumerate(u) if i]


def total(u,t):
    return sum(c*t**i for i,c in enumerate(u))


def bernstein(u):
    n=len(u)-1
    return [sum(u[k]*F(comb(j,k),comb(n,k)) for k in range(j+1)) for j in range(n+1)]


def basis():
    return ([1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,F(1,2),F(-3,2),F(3,2),F(-1,2)])


def true_coefficients():
    k=[CHI*F(comb(4,j),A**(2*j))*(-1)**j if i%2==0 else F(0)
       for i in range(9) for j in [i//2]]
    def moment(m):
        return sum(c*2*A**(m+i+1)/(m+i+1) for i,c in enumerate(k) if (m+i)%2==0)
    central=[AMP*sum(c*comb(i,j)*(-1)**(i-j)*moment(i-j)
                    for i,c in enumerate(COS) if i>=j) for j in range(len(COS))]
    central[0]-=AMP*total(COS,WB)
    wing=[F(0)]*32
    at=compose(COS,WB,-1)
    for p in range(4,9):
        ap=CHI*comb(4,p-4)*2**(8-p)*(-1)**(p-4)/A**p
        for j in range(1,len(at)):
            wing[p+j+1]+=ap*AMP*at[j]*F(factorial(p)*factorial(j),factorial(p+j+1))
    return central,wing


def jet(src,x):
    d=derivative(src)
    return [total(src,x),total(d,x),total(derivative(d),x)]


class Segment:
    def __init__(self,poly,lo,hi,left,right):
        self.lo=float(lo);self.span=float(hi-lo)
        self.left=np.array(list(map(float,left)));self.right=np.array(list(map(float,right)))
        width=hi-lo;rem=poly[:]
        for j,base in enumerate(basis()):
            a=[v*left[j]*width**j for v in base]
            b=[v*right[j]*(-width)**j for v in compose(base,F(1),F(-1))]
            rem=add(rem,[-v for v in add(a,b)])
        if any(rem[:3]):raise ArithmeticError("inconsistent rational left physical trace")
        rem=rem[3:]
        for _ in range(3):
            a=[];running=F(0)
            for v in rem:
                running+=v;a.append(running)
            if a[-1]:raise ArithmeticError("inconsistent rational right physical trace")
            rem=a[:-1]
        exact=bernstein(rem);controls=np.array(list(map(float,exact)))
        self.residual=BPoly(controls[:,None],[0.,1.],extrapolate=False)
        self.error=max(abs(F.from_float(v)-e) for v,e in zip(controls,exact))
        self.edge_error=max(abs(F.from_float(float(v))-v) for v in [*left,*right])
        self.degree=len(controls)-1
        # Shared endpoint data and the factor z^3(1-z)^3 define the actual
        # position even after rounding the free residual controls.
    def view(self,x):
        z=np.clip((x-self.lo)/self.span,0.,1.);h=self.span
        def one(z,a,scale):
            # h_j are the three physical endpoint Hermite functions
            # (1-z)^3 [1+3z+6z², z+3z², z²/2].
            u=1-z
            p=a[0]*(1+3*z+6*z*z)+a[1]*scale*(z+3*z*z)+a[2]*scale**2*.5*z*z
            d=a[0]*(3+12*z)+a[1]*scale*(1+6*z)+a[2]*scale**2*z
            e=12*a[0]+6*a[1]*scale+a[2]*scale**2
            return u**3*p,u**3*d-3*u*u*p,u**3*e-6*u*u*d+6*u*p
        a=one(z,self.left,h);b=one(1-z,self.right,-h)
        v=z*(1-z);vp=1-2*z
        envelope=v**3;first=3*v*v*vp;second=6*v*vp*vp-6*v*v
        r=self.residual(z);rp=self.residual(z,nu=1);rpp=self.residual(z,nu=2)
        return (a[0]+b[0]+envelope*r,
                (a[1]-b[1]+first*r+envelope*rp)/h,
                (a[2]+b[2]+second*r+2*first*rp+envelope*rpp)/h**2)


@lru_cache(maxsize=1)
def segments():
    center,wing=true_coefficients()
    a=WB-A;b=WB+A
    first=jet(center,0);shared=jet(center,a);last=[F(0)]*3
    return (Segment(compose(center,0,a),0,a,first,shared),
            Segment(compose(wing,2*A,-2*A),a,b,shared,last))


def broad(x):
    x=np.asarray(x);z=abs(x);a=float(WB-A);b=float(WB+A)
    ret=np.zeros(x.shape+(3,))
    for segment,mask in zip(segments(),(z<=a,(z>a)&(z<b))):
        if np.any(mask):ret[mask]=np.stack(segment.view(z[mask]),axis=-1)
    ret[...,1]*=np.sign(x)
    return ret[...,0],ret[...,1],ret[...,2]


def coefficient_rounding_bounds():
    # Errors for the represented twice-differentiated polynomial, before
    # transient floating evaluation. Exact dyadic Bernstein differences
    # bound residual-control roundoff in normalized local coordinates.
    out=[F(0)]*3
    for s in segments():
        h=F.from_float(s.span);n=s.degree
        # Hermite basis power coefficient absolute sums and their first two
        # derivatives are bounded by 500, including both reflected ends.
        scale=1000*(1+h+h*h)*s.edge_error
        res=s.error
        # Bounds for the product z^3(1-z)^3 R, using |e|<=1,|e'|<=3,|e''|<=12.
        vals=[scale+res,(scale+(3+2*n)*res)/h,
              (scale+(12+12*n+4*n*(n-1))*res)/(h*h)]
        out=[max(a,b) for a,b in zip(out,vals)]
    return out
