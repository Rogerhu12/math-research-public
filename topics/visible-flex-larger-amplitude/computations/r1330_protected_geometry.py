"""Exact origin radius and curvature bounds on the R1330 protected waist and true caps."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys

from c9e73f4a_mobile_embedding import inputs


def add(a,b):
    n=max(len(a),len(b))
    return [a[i] if i>=len(b) else b[i] if i>=len(a) else a[i]+b[i] for i in range(n)]


def scale(a,c):
    return [c*x for x in a]


def mul(a,b):
    p=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            p[i+j]+=x*y
    return p


def deriv(a):
    return [i*x for i,x in enumerate(a) if i] or [Q(0)]


def val(a,x):
    u=Q(0)
    for c in reversed(a):
        u=u*x+c
    return u


def cos_chain(coeff,b0,b1):
    ans=scale(b0,coeff[0])
    for x in coeff[1:]:
        ans=add(ans,scale(b1,x))
        b0,b1=b1,add([Q(0)]+scale(b1,2),scale(b0,-1))
    return ans


def positive(a):
    # Convert the polynomial in w to Bernstein controls on -1<=w<=1.
    while len(a)>1 and a[-1]==0:
        a=a[:-1]
    n=len(a)-1
    power=[2**j*sum(a[i]*comb(i,j)*(-1)**(i-j) for i in range(j,n+1)) for j in range(n+1)]
    b=[sum(power[j]*Q(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]
    def visit(x,depth):
        if min(x)>0:return 1
        if max(x)<=0 or depth==24:raise ArithmeticError("unproved polynomial sign")
        y=x;left=[y[0]];right=[y[-1]]
        while len(y)>1:
            y=[(a+b)/2 for a,b in zip(y,y[1:])]
            left.append(y[0]);right.append(y[-1])
        return visit(left,depth+1)+visit(right[::-1],depth+1)
    return visit(b,0)


def main(folder):
    s,raw,amp,*_=inputs(folder/"step3.json",folder/"shape4.json")
    data=raw.val(Q(0),0)
    if any(data[0]) or any(data[j,2*k] for j in (1,2) for k in range((data.shape[1]+1)//2)):
        raise ValueError("unexpected archived waist symmetries")
    one=[Q(1)];w=[Q(0),Q(1)];plus=[Q(1),Q(1)];minus=[Q(1),Q(-1)]
    f=cos_chain(amp.val(Q(0),0),one,w)
    # y=sin(u)P(cos(2u)), z=cos(u)Q(cos(2u)).
    y=mul(f,cos_chain(data[1,1::2],one,[Q(1),Q(2)]))
    z=mul(f,cos_chain(data[2,1::2],one,[Q(-1),Q(2)]))
    def form(a,b):
        return scale(add(mul(plus,mul(a,a)),mul(minus,mul(b,b))),Q(1,2))
    r2=form(z,y)
    nr=positive(deriv(r2));rmax=abs(val(z,1))
    if val(r2,1)!=rmax*rmax:raise ValueError("waist endpoint identity")
    # y'=cos(u)A, z'=-sin(u)B, y''=-sin(u)C, z''=-cos(u)D.
    A=add(y,scale(mul(minus,deriv(y)),-2));B=add(z,scale(mul(plus,deriv(z)),2))
    C=add(A,scale(mul(plus,deriv(A)),2));D=add(B,scale(mul(minus,deriv(B)),-2))
    speed=form(A,B)
    area=scale(add(mul(plus,mul(A,D)),mul(minus,mul(B,C))),Q(1,2))
    den=mul(speed,mul(speed,speed));num=mul(area,area)
    lo=Q("3.88724");hi=Q("3.88726")
    ns=positive(speed);nk=positive(add(scale(den,hi*hi),scale(num,-1)))
    point=Q("0.97003")
    if val(num,point)<=lo*lo*val(den,point):raise ValueError("curvature lower witness")
    p=Q(s["pole_x"]);rho=Q(s["flat_radius"])
    if not(Q("1.0504836235118")**2<p*p+rho*rho<Q("1.0504836235119")**2):raise ValueError("true-cap radius")
    if not Q("1.112609126645310")<rmax<Q("1.112609126645311"):raise ValueError("waist radius")
    print("waist radius exact",rmax,"waist curvature in",lo,hi)
    print("cap radius squared exact",p*p+rho*rho,"radius upper 1.0504836235119")
    print("waist radial derivative, speed and curvature Bernstein leaves",nr,ns,nk)


if __name__=="__main__":
    main(Path(sys.argv[1]))
