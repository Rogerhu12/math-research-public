"""Exact interval enclosures for the original finite R383/R388 simple turning circle."""
from fractions import Fraction as F
from math import factorial, isqrt

scale = 10**13
H = F(3,10)
delta = F(22,1000)
def dn(x):
    y=x*scale
    return F(y.numerator//y.denominator,scale)
def up(x):
    return -dn(-x)
def sqrtlo(x):
    return F(isqrt((x*scale*scale).numerator//(x*scale*scale).denominator),scale)
def sqrthi(x):
    return sqrtlo(x)+F(1,scale)

def kernel(x,upper):
    if x==1: return F(0)
    t=x*x/(1-x*x)
    return up((1+t/64)**-64) if upper else dn(max(F(0),1-t/64)**64)
M=128
num=sum(kernel(F(i,M)**3,True) for i in range(M))
den=sum(kernel(F(i+1,M),False) for i in range(M))
weighted=up(F(3,2)*num/den)
# 2^(1/3)<1.2600; (2*.993*3*.022)^(-2/3)<3.9.
assert F(126,100)**3>2
assert F(39,10)**3*(2*F(993,1000)*3*delta)**2>1
J0=up(F(3,10)*F(1733,1000)/F(883,1000)*F(39,10)*F(126,100)*weighted)
assert J0 < F(6061,1000)
print("waist gradient",float(J0),flush=True)

co=[F(1)]
for k in range(16):
    co.append((-F(3,2)*co[k]+F(9,4)*(co[k-1] if k else 0))/((3*k+3)*(3*k+2)))
tail=F(4,factorial(16))
def poly(u0,u1,co):
    lo=hi=F(0)
    for c in reversed(co):
        lo=dn(lo*(u0 if lo>=0 else u1)+c)
        hi=up(hi*(u1 if hi>=0 else u0)+c)
    return lo,hi

# Cell strip. All terminal cells are intersected with x<=the exact root.
N=10000
dx=F(1,N)
xc=F(829,1000)
xm=F(42,100)
root_up=F(8736,10000)
assert (root_up-dx)**3<F(2,3)<root_up**3
L,Hh=F(7,10),F(23,20)
G=J0
for i in range(int(root_up*N)):
    x0,x1=i*dx,(i+1)*dx
    q0=F(2,3)-x0**3
    q1=max(F(0),F(2,3)-x1**3)
    zl,zh=poly(x0**3,x1**3,co)
    zl,zh=dn(zl-tail),up(zh+tail)
    vl,vh=poly(x0**3,x1**3,[(j+1)*co[j+1] for j in range(16)])
    vl,vh=max(F(0),dn(-2*x0**2*vh-tail)),up(-2*x1**2*vl+tail)
    Dl,Dh=H**2+vl**2,H**2+vh**2
    D0,D1=sqrtlo(Dl),sqrthi(Dh)
    b=up(F(3,2)*vh/ zl)
    bl=dn(F(3,2)*vl/zh)
    b2=up(F(3,2)*vh*x1*q0*zh/Dl)
    b2l=dn(F(3,2)*vl*x0*q1*zl/Dh)
    ss=up(F(3,2)*D1/(zl*zl))
    if x0<xc:
        # Testing rectangle with fixed safety margin on a cell. The actual
        # extrema can be clamped by 1 as in R388.
        ll=dn(L-25*dx)
        hh=up(Hh+25*dx)
        b1lo=dn(1/(4*x1)-3*x1*x1/(4*q1)-b2)
        low=max(F(0),-b1lo-b2l*ll*ll)*(hh-ll)+F(386,1000)*b2
        high=max(F(0),-b1lo-b2l)*(hh-ll)+b2*(hh**3-hh)
        assert max(low,high)<25 and ll>0
        L,Hh=dn(L-dx*low),up(Hh+dx*high)
        e0=up(sqrthi(x1*q0)*zh/D0)
        U=up(hh*e0)
        if x1==xc:
            w=dn(L*D0/(H*zh))
            raw=up(Hh*e0)
    else:
        # t<0 here, so the singular exchange is dissipative in E,-L.
        assert 1/(4*x0)<3*x0*x0/(4*q0)
        U=up(raw+5*dx)
        rate=b*U*(1+U*U)
        assert rate<5
        raw=up(raw+dx*rate)
    if x0<xm:
        tlo=dn(1/(4*x1)-3*x1*x1/(4*q1)-b2-b)
        rate=max(b*(2+4*U*U),2*b*U*U-2*tlo)
    else:
        tup=up(1/(4*x0)-3*x0*x0/(4*q0)-b2l-bl)
        rate=max(2*tup+b*(2+4*U*U),2*b*U*U)
    assert dx*rate < F(1,100)
    G=up(G/(1-dx*rate))
    if x1==xm:
        n=up(H*sqrthi(x1*q0)*zh*zh/Dl)
        G=up(G*n)
    if x0>=xc:
        loss=up(ss*zh*G/2)
        # -b*positive_part(U^2-1)*w is exp-integrated with the current
        # positive lower endpoint, then subtract the whole additive cost.
        w=dn(w*(1-dx*b*max(F(0),U*U-1))-dx*loss)
        assert w>0
assert w>F(53,1000) and G<23
print("old turning circle lower |v|",float(w),"gradient upper",float(G),flush=True)
