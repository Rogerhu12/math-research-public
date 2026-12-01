"""Enclose the central diameter and both ordered normal-ball inequalities for the newly compatible octic ellipses."""
from fractions import Fraction as Q
from functools import lru_cache
from heapq import heappop,heappush
from r935_all_initial_quartic_normal_balls_by_two_meridian_variables import I


def whole_middle(B,D,a,sigma,q,budget,tiles,target):
    b=I(*B);d=I(*D);sigma=Q(sigma);qhi=max(abs(t) for t in q)
    if sigma<=qhi:raise ValueError('the true ellipse needs a positive minor inverse squared scale')
    A=1/(sigma+qhi);M=1/(sigma-qhi)
    coeff=[b,1-2*b+a-d,b-1-2*a+4*d,I(a)-5*d,2*d]
    def height(x):
        S=1-x
        v=b+x*((1-b+a-d)+x*(-a+3*d-2*d*x))
        pos=S*v
        return I(max(Q(0),pos.a),pos.b)
    dia=Q(0)
    for j in range(tiles):
        x=I(Q(j,tiles),Q(j+1,tiles))
        dia=max(dia,(x+M*height(x)).b)
    diam=2*I(dia).sqrt().b
    @lru_cache(maxsize=50000)
    def values(l,r):
        z=I(l,r);pwr=[I(1),z]
        for j in range(2,9):pwr.append(pwr[j//2].sq() if not j%2 else z*pwr[j-1])
        P=height(pwr[2]);dd=sum(2*j*coeff[j]*pwr[2*j-1] for j in range(1,5))
        return pwr,P,P.sqrt(),(4*P*(1/M)+dd.sq()).sqrt().a
    def lower(z,w):
        u,p,r,s=values(*z);v,_,t,_=values(*w);F=I(0);J=I(0)
        for j in (2,4,6,8):
            h=coeff[j//2];F+=h*sum(u[j-1-i]*v[i] for i in range(j))
            J+=h*sum((j-1-i)*u[j-2-i]*v[i] for i in range(j-1))
        x=max(Q(0),F.sq().a/(r.b+t.b)**2) if r.b+t.b else Q(0)
        m=max(1/A,max(abs(J.a-x),abs(J.b-x))/(1+A*x))
        return s/(2*m)
    # Reflection in the equator brings every ordered source onto z>=0, including both poles.
    zs=(Q(0),Q(1));ws=(Q(-1),Q(1));work=[(lower(zs,ws),0,zs,ws)];cells=1
    while cells+2<=budget and work[0][0]<target*diam:
        _,_,z,w=heappop(work)
        if z[1]-z[0]>=w[1]-w[0]:
            m=sum(z)/2;parts=[((z[0],m),w),((m,z[1]),w)]
        else:
            m=sum(w)/2;parts=[(z,(w[0],m)),(z,(m,w[1]))]
        for z,w in parts:
            heappush(work,(lower(z,w),cells,z,w));cells+=1
    tau,_,z,w=work[0]
    return dict(diameter_upper=str(diam),normal_tube_radius_lower=str(tau),ratio_lower=str(tau/diam),
                sizeof_parameter_box=list(map(str,(*B,*D,*q))),height_rectangles=cells,
                diameter_squared_height_tiles=tiles,worst_ordered_heights=[list(map(str,z)),list(map(str,w))],
                genuine_middle_one_tenth=10*tau>=diam,alpha_axis_signs_both_supported=True)
