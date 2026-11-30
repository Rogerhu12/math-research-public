"""Directed normal-tube and diameter bounds for every member of the resonant waist bracket."""
from fractions import Fraction as Q
from math import isqrt,pi
from mpmath import iv
from mpmath.libmp import to_rational
import json
S=1<<48

def q(x):
    if isinstance(x,tuple):return x
    x=Q(x)*S
    return x.numerator//x.denominator,-((-x.numerator)//x.denominator)
def plus(a,b):a,b=q(a),q(b);return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return plus(q(a),neg(q(b)))
def mul(a,b):
    a,b=q(a),q(b);v=[p*r for p in a for r in b]
    return min(v)//S,-((-max(v))//S)
def sq(a):
    a=q(a);return ((0 if a[0]<=0<=a[1] else min(x*x for x in a))//S,-((-max(x*x for x in a))//S))
def inv(a):
    if a[0]<=0:raise ArithmeticError('Nonpositive interval denominator')
    return S*S//a[1],-((-S*S)//a[0])
def root(a):return isqrt(max(0,a[0])*S),isqrt(a[1]*S)+1
def ab(a):return max(abs(a[0]),abs(a[1]))
def trig(s):
    return q(Q(*to_rational(s._mpi_[0])))[0],q(Q(*to_rational(s._mpi_[1])))[1]
def prove(n=1024):
    iv.dps=40;rho=Q(9,25);a=Q(3,4);c=Q(5,4);K=Q(27,10)
    rows=[];dhi=0;dlo=0;kl=0;smax=0;rlo=10*S
    for j in range(n):
        phi=iv.pi*iv.mpf([2*j,2*j+2])/n
        y=trig(iv.cos(phi));zunit=trig(iv.sin(phi));y2=sq(y);y4=sq(y2);y5=mul(y4,y);y6=mul(y4,y2)
        # n divisible by 4; both polynomials have identical 0 through 5 derivatives at y=0.
        bo,bi=(Q(-375,1000),Q(-373,1000)),(Q(21,100),Q(234,1000))
        bb=bo if j<n//4 or j>=3*n//4 else bi;b=(q(bb[0])[0],q(bb[1])[1])
        r=plus(plus(1,mul(a,y)),mul(b,y6));z=mul(c,zunit)
        ry=plus(a,mul(mul(6,b),y5));ryy=mul(mul(30,b),y4)
        rp=neg(mul(zunit,ry));zp=mul(c,y);v=root(plus(sq(rp),sq(zp)))
        cross=mul(c,sub(ry,mul(mul(y,sq(zunit)),ryy)))
        k=mul(cross,inv(mul(sq(v),v)));kl=max(kl,ab(k))
        rad2=plus(sq(r),sq(z));dhi=max(dhi,rad2[1]);dlo=max(dlo,rad2[0]);rlo=min(rlo,r[0]);smax=max(smax,v[1])
        rows.append((r,z,zp,neg(rp),v))
    if not (Q(kl,S)<K and Q(rlo,S)>rho and 4*Q(dhi,S)<Q(18,5)**2):
        raise ArithmeticError(('whole local geometry',kl/S,rlo/S,2*(dhi/S)**.5))
    # The shorter angular route for a pair separated by at most m bins has arc length < pi/K.
    m=n//15
    if not 4*Q(smax,S)*(m+1)*K<n:raise ArithmeticError('short arc is too long')
    bad=[];far=0;direct=0
    for j,(r,z,nr,nz,v) in enumerate(rows):
        for delta in range(m+1,n-m):
            k=(j+delta)%n;rr,zz=rows[k][:2]
            x=sub(rr,r);y=sub(zz,z);d2=plus(sq(x),sq(y));far+=1
            if Q(d2[0],S)>=4*rho**2:continue
            normal=plus(mul(nr,x),mul(nz,y));direct+=1
            if 2*rho*Q(ab(normal),S)>Q(v[0]*d2[0],S*S):
                bad.append((j,k))
    if bad:raise ArithmeticError(('unresolved planar normal-ball cells',len(bad),bad[:10]))
    return dict(N=n,D_upper_display=2*(dhi/S)**.5,K_upper_display=kl/S,r_min_lower_display=rlo/S,
                speed_upper_display=smax/S,global_radius=str(rho),D_upper='18/5',far=far,
                counted_normal=direct,adjacent_radius_proved_from_Schur=str(1/K))

if __name__=='__main__':print(json.dumps(prove()))
