"""Exact Bernstein enclosures of the six-moment radial integration remainder."""
from fractions import Fraction as F
from math import comb

from r633_positive_kernel_radial_moments import add, integral, mul, scale


def primitive(p):
    return [F(0)]+[x/(j+1) for j,x in enumerate(p)]


def bernstein_bound(p, parts):
    degree=len(p)-1
    upper=F(0)
    for strip in range(parts):
        left=F(strip,parts)
        coeff=[sum(p[k]*comb(k,j)*left**(k-j) for k in range(j,degree+1))/parts**j for j in range(degree+1)]
        upper=max(upper,max(sum(coeff[j]*F(comb(k,j),comb(degree,j)) for j in range(k+1)) for k in range(degree+1)))
    return upper


def verify():
    one=[F(1)];t=[F(0),F(1)];x=[F(-1),F(2)];L=[one,x]
    for j in range(1,5):
        L.append(scale(add(scale(mul(x,L[-1]),2*j+1),scale(L[-2],-j)),F(1,j+1)))
    I=list(map(primitive,L))
    # m(t,s) = min(s,t)-sum_j (2j+1) I_j(s) I_j(t).
    diag=t
    f=add(mul(t,t),scale(mul(mul(t,t),t),F(-2,3)))
    for j,p in enumerate(I):
        c=2*j+1
        diag=add(diag,scale(mul(p,p),-c))
        # Integral of min(s,t) I_j(s) ds up to and beyond s=t.
        cross=add(primitive(mul(t,p)),mul(t,add([integral(p)],scale(primitive(p),-1))))
        f=add(f,scale(mul(p,cross),-2*c))
        for k,r in enumerate(I):
            f=add(f,scale(mul(p,r),c*(2*k+1)*integral(mul(p,r))))
    md=bernstein_bound(diag,256);area2=bernstein_bound(f,256)
    if not md<F(".028") or not area2<F(".00766")**2:
        raise ArithmeticError((md,area2))
    print("EXACT_PROJECTED_PRIMITIVE",float(md),float(area2),flush=True)
    return F(".028"),F(".00766")


if __name__=="__main__":
    verify()
