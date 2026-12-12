"""Directed rational checks for an anisotropically parametrized common Hu bending disk."""
from fractions import Fraction as F
from math import factorial,isqrt

A=F(79,100); B=F(41,40); K=F(21,10); LAM=F(3,2); MU=F(1,4)
Z0=F(63,200); Z1=F(9,10); RE=F(53,50); R=F(270259,1000000)
D=F(270259,100000); HARD=D/2

def decimal_bounds(x,n=12):
    scale=10**n
    low=x.numerator*scale//x.denominator;high=-((-x.numerator*scale)//x.denominator)
    return str(low)+'/'+str(scale),str(high)+'/'+str(scale)


def signed_trig(x,parity,last):
    terms=[(-1)**j*x**(2*j+parity)/factorial(2*j+parity) for j in range(last+2)]
    # Terms decrease from the first omitted term for our x < 2.49.
    a=sum(terms[:-1]);b=sum(terms);return min(a,b),max(a,b)


def sqrt_down(x,D=10**12):return F(isqrt((x.numerator*D**2)//x.denominator),D)


def sqrt_up(x,D=10**12):
    a=sqrt_down(x,D)
    return a if a*a==x else a+F(1,D)


def proof():
    arg=K*LAM*A;snlo,snhi=signed_trig(arg,1,10);lower=snlo/K;upper=snhi/K
    direct=LAM*A-upper
    end=sqrt_down((LAM*A)**2+Z1**2)
    hull=sqrt_up(Z0**2+(MU*B)**2+4*(1+Z0*K)/K**2)
    hrad=sqrt_up(1/K**2+(MU*A)**2)
    assert arg<F(3) and K*R<1 and lower>R and hull<F(134,100)
    assert RE-hrad>2*R and Z1-Z0>2*R and 2*Z0>2*R
    assert direct>F(3,10)*D and end>HARD
    return dict(initial_diameter_upper=str(D),initial_supplemental_radius_upper=str(hull),
        lifting_hard_chord_lower=str(RE-hrad),unrolling_hard_chord_lower=str(Z1-Z0),
        opposite_chord_lower=str(2*Z0),core_local_ratio=str(K*R),
        initial_half_chord=[str(lower),str(upper)],both_sign_material_lower=str(direct),
        unmarked_diameter_half_difference=str(end-HARD),true_straight_end_half_chord=str(LAM*A))


if __name__=='__main__':
    for key,value in proof().items():print(key,value)
