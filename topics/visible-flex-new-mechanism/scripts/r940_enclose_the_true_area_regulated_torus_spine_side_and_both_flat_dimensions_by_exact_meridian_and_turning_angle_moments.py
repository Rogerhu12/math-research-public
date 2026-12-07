"""Directed physical parameters on the true area and flat-cylinder fiber of the sheared torus."""
from fractions import Fraction
from functools import lru_cache
from math import comb,factorial
from flint import arb,ctx
ctx.prec=144
a=arb
PI=a.pi()
R=a(1003)/1000
RHO=a(1012)/1000
L=2*PI*a(3035)/1000
EPS=a(3)/100000
END=a(1)/10000
DIP=a(1)/10000
ELL=a(3)/100
UNIT=a(0,1)


def qarb(q):
    return a(q.numerator)/q.denominator


def interval(lo,hi):
    return (lo+hi)/2+UNIT*(hi-lo)/2


@lru_cache(None)
def mixed_cos(i,j):
    return Fraction(factorial(2*i)*factorial(2*j),4**(i+j)*factorial(i)*factorial(j)*factorial(i+j))


@lru_cache(None)
def meridian_moment(i,j):
    return 2*PI*((RHO-R)*qarb(mixed_cos(i,j))+a(2023)/1000*qarb(mixed_cos(384+i,j)/mixed_cos(384,0)))


def orientation_masses(beta,degree=10):
    q=beta.sin()
    if not abs(q)<a(49)/1000:raise ValueError('shear range')
    vals=[L,L,L]
    ck=Fraction(1)
    for k in range(1,degree+1):
        ck*=Fraction(3-2*k,2*k)
        for j in range(0,k+1,2):
            i=j//2;b=k-j
            coeff=qarb(ck)*comb(k,j)*2**j*(-1)**b*q**(j+2*b)*meridian_moment(i+b,i)
            if i==0:vals[0]+=coeff
            if b==0:vals[1]+=coeff
            vals[2]+=coeff*qarb(mixed_cos(i,b))
    z=abs(q)+q*q
    remainder=(L-2*PI*R)*z**(degree+1)/(1-z)
    return [v+UNIT*remainder for v in vals]


def side_arc(s):
    # First even term integrated exactly; the omitted term is nonpositive.
    pmax=4*PI*EPS
    p2=(6*PI*EPS)**2*qarb(mixed_cos(5,1))
    return s+p2/(2*s)+interval(-pmax**4/(8*s**3),a(0))


def area(beta,B,s,J=None):
    J0,J1,Jring=J if J is not None else orientation_masses(beta)
    slope=4*PI*EPS/s
    assert s>a(31)/100
    # Even J has dJ/d(n^2) in [0,.016] from its strictly convex norm integrand.
    D=a(16)/1000
    side=side_arc(s)*(J0+interval(a(0),D*slope**2))
    # Each straightened curvature transition contributes a positive excess
    # tangent-angle length measure over B*dphi; its mass on a half-turn is END or DIP.
    end=END*(J0+interval(a(0),D*(END/(2*B))**2))
    dip=DIP*(J1+interval(-D*(DIP/(2*B))**2,a(0)))
    if beta == 0:
        side=side_arc(s)*L;end=END*L;dip=DIP*L
    return 2*(side+B*PI*Jring+end+dip)


def values(B,beta):
    B=a(B);beta=a(beta)
    A0=(2*side_arc(a(36)/100)+2*((a(2148)/1000)*PI+END+DIP))*L
    J=orientation_masses(beta)
    P=J[1];scale=L/P;ell=ELL/scale;target=A0/scale**2
    lo=a(32)/100;hi=a(53)/100
    assert area(beta,B,lo,J)<target and area(beta,B,hi,J)>target
    for _ in range(45):
        mid=(lo+hi)/2
        f=area(beta,B,mid,J)-target
        if f>0:hi=mid
        elif f<0:lo=mid
        else:break
    mid=(lo+hi)/2
    r=abs(area(beta,B,mid,J)-target)/(a(379)/10)
    return dict(B=B,beta=beta,s=mid+UNIT*r.upper(),P=P,scale=scale,ell=ell,A0=A0,target=target)


def report():
    from pathlib import Path
    import json
    points=[]
    for shear_i in (0,8,16,24,32):
        beta=a(48)*shear_i/(32*1000)
        for b in (2106,2148,2151):
            box=values(a(b)/1000,beta)
            points.append({k:str(x) for k,x in box.items()})
    rows=[]
    for i in range(32):
        beta=interval(a(48)*i/(32*1000),a(48)*(i+1)/(32*1000))
        for j in range(12):
            B=interval((a(2106)+a(45)*j/12)/1000,(a(2106)+a(45)*(j+1)/12)/1000)
            box=values(B,beta)
            assert box['s']>a(34)/100 and box['s']<a(51)/100
            rows.append({k:str(x) for k,x in box.items()})
    Path('result').mkdir(exist_ok=True)
    Path('result/directed-area-regulated-physical-torus-parameters.json').write_text(json.dumps(dict(point_tests=points,whole_rectangle=rows),indent=2)+'\n')
    print('WHOLE_PARAMETER_BOXES',len(rows),rows[0],rows[-1],points[-1],flush=True)


if __name__=='__main__':report()
