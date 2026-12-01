"""Directional fifth work of the complete thirteenth Cartesian homogeneous response."""
from fractions import Fraction as Q
from r935_cartesian_ambient_polar_stress_and_the_whole_sphere_fifth_work import ambient
from r935_graded_polar_fourier_series_for_the_lower_threefold_spatial_fields import (
    cartesian,add,cross,dot,mul,shrink,traced,
)


def response_field(plan,u,level):
    k=13
    g=plan.sp[level];r=plan.rs[level];R,_,_,T,_=plan.G(level);v=u.shrink(g)
    high=v.scale(Q(k-1,2*k));low=(r.S*v).scale(Q(k+1,2*k))
    h=-(R*plan.D(u,k+1,level)+(k*k-1)*T*v).scale(Q(1,k*k))
    return cartesian(r,k,high,low,h)


def derivative_work(plan,V,W,Uu,i,P):
    r=plan.rs[i+1];to=plan.rs[i+2];_,Ri,Rp,T,_=plan.G(i+1);ki=plan.Ki(i+1)
    x=r.term(0,1,0,1);y=r.term(0,1,1,1);z=r.radial(r.z)
    n=(x,y,z);m=(x,y,r.radial(-T));nc=shrink(n,to)
    def dual(v):
        a,b,c=v
        s=(a*Ri,b*Ri,c-(x*a+y*b)*(Rp*Ri))
        return add(s,mul(m,-dot(s,m)*ki))
    basis=[dual(tuple(r.radial(int(j==a)) for j in range(3))) for a in range(3)]
    deriv=lambda f:[tuple(ambient(c,r,a) for c in f) for a in range(3)]
    dv,dw,du=(deriv(o) for o in (V,W,Uu))
    angular=add(*(cross(l,mul(d,3)) for l,d in zip(basis,du)))
    angular=add(angular,mul(m,-dot(angular,m)*ki*Q(1,2)))
    cov=[dual([dot(traced(dv[a],P),dw[b])+dot(traced(dw[a],P),dv[b]) for b in range(3)]) for a in range(3)]
    curl=[]
    for j in range(3):
        v=[ambient(cov[(a+2)%3][j],to,(a+1)%3)-ambient(cov[(a+1)%3][j],to,(a+2)%3) for a in range(3)]
        curl.append(dot(nc,v))
    l,h=dot(shrink(angular,to),curl).angle_mean().absmean()
    return Q(9,4)*l,Q(9,4)*h
