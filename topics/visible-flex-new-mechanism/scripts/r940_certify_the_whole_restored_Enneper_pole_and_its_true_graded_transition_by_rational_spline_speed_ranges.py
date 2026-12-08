"""Exact rational norm bounds for a full polar disk and its C2 transition, including the two world laws."""
from fractions import Fraction as Q
from bisect import bisect_right
from math import isqrt
import numpy as np

def q(x):
    return Q.from_float(float(x))

def sqrt_upper(x):
    scale=10**22
    return Q(isqrt(x.numerator*scale**2//x.denominator)+1,scale)

INVROOT=Q(1,2)*sqrt_upper(Q(2))
INVERR=Q(1,10**21)
def near(x):return float(x)

class Spline:
    def __init__(self,knots,columns,control,shift=0):
        self.t=list(map(q,knots))
        self.c=[sum(q(k)*q(v) for k,v in zip(row,control)) for row in columns]
        self.shift=Q(shift);self.prim=[Q(0)]
        for i,ci in enumerate(self.c):self.prim.append(self.prim[-1]+ci*(self.t[i+4]-self.t[i])/4)
        self.d=[3*(b-a)/(self.t[i+4]-self.t[i+1]) for i,(a,b) in enumerate(zip(self.c,self.c[1:]))]
    @staticmethod
    def value(t,c,d,x):
        j=min(len(c)-1,max(d,bisect_right(t,x)-1))
        a=[c[k] for k in range(j-d,j+1)]
        for k in range(1,d+1):
            for l in range(d,k-1,-1):
                i=j-d+l;r=(x-t[i])/(t[i+d-k+1]-t[i])
                a[l]=(1-r)*a[l-1]+r*a[l]
        return a[-1]
    def integral(self,x):
        if x<=self.t[0]:z=0
        elif x>=self.t[-1]:z=self.prim[-1]
        else:z=self.value([self.t[0]]+self.t+[self.t[-1]],self.prim,4,x)
        return x+self.shift+z
    def speed(self,x):
        if not self.t[0]<x<self.t[-1]:return Q(1)
        return 1+self.value(self.t,self.c,3,x)
    def maxacc(self,lo,hi):
        t=self.t[1:-1]
        return max([abs(c) for j,c in enumerate(self.d) if t[j+3]>=lo and t[j]<=hi]+[Q(0)])
    def maxspeed(self):
        return 1+max(map(abs,self.c))

def certify(L,pulse,vert,tilt,d,rin=Q(12,1000),rout=Q(46,1000)):
    # The two chosen mathematical curves use decimal defining constants. Float L is read as an exact dyadic.
    # Only the far positive end of the previous seven unchanged primitives is queried here.
    a=Q(12,100);C=a*a/3;H=q(L)+Q(1081,1000)+Q(30,1000)+Q(94,100)-Q(3,1000)
    rad,ang,pwidth=map(q,pulse)
    if H-a*rout*rout<=Q(302,100) or rad-pwidth<=rout+C*rout**3:raise ArithmeticError('earlier open-pole support is not excluded')
    center=vert.integral(H);w=center*INVROOT;we=(1+abs(center))*INVERR
    dr0=a*rout*rout;mg=vert.maxacc(H-dr0,H+dr0)
    ps=vert.speed(H);po=tilt.speed(w)
    dq=INVROOT*(abs(ps)*dr0+mg*dr0**2/2+rout+C*rout**3)+we
    mt=tilt.maxacc(w-dq,w+dq)
    perr=mt*we;poabs=abs(po)+perr
    yl=2*INVROOT*tilt.integral(w)
    ycErr=4*we*tilt.maxspeed()+(1+abs(tilt.integral(w)))*INVERR
    # A number frozen to the exact dyadic 'pe' defines the replacement material coordinates.
    pe=q(float(po));pdelta=abs(po-pe)+perr
    ycore=q(float(yl));yerr=abs(yl-ycore)+ycErr
    yscale=max(1,abs(pe));Aq=a*max(abs(1-po*ps),abs(po*ps-pe*pe))+a*abs(ps)*perr
    # Difference between the two complex cubics after their common central tangent is removed.
    Hq=C*(yscale**3+poabs+1)
    worst=[Q(0),Q(0),Q(0),Q(0)];min_support=None;max_diameter=Q(0);old_horizontal_max=Q(0)
    for j in range(512):
        r0=rout*j/512;r=rout*(j+1)/512
        Z=r+C*r**3;z1=1+3*C*r*r;z2=6*C*r
        D=a*r*r;d1=2*a*r;d2=2*a
        rg=mg*D**2/2;rg1=mg*D*d1;rg2=mg*(d1**2+D*d2)
        Y=abs(ps)*D+rg;yd=abs(ps)*d1+rg1;ydd=abs(ps)*d2+rg2
        t=INVROOT*(Y+Z);t1=INVROOT*(yd+z1);t2=INVROOT*(ydd+z2)
        rr=2*INVROOT*mt*t*t/2;rd=2*INVROOT*mt*t*t1
        rdd=2*INVROOT*mt*(t1*t1+t*t2)
        # Full vertical error from the Enneper core, after the common pole height and tangent.
        ey=yerr+Aq*r*r+poabs*rg+rr
        ey1=2*Aq*r+poabs*rg1+rd;ey2=2*Aq+poabs*rg2+rdd
        # Horizontal error from the same affine tangent for the interpolated chart.
        eh=pdelta*r+Hq*r**3+rr;eh1=pdelta+3*Hq*r*r+rd
        oh1=3*C*max(1,poabs)*r*r+rd+pdelta;oh2=6*C*max(1,poabs)*r+rdd
        ch1=3*C*yscale**3*r*r;ch2=6*C*yscale**3*r
        if r<=rin:
            cp=cpp=Q(0);hor1=ch1;hor2=ch2;gy=2*a*yscale**2*r;yy=2*a*yscale**2
        else:
            lo=max(0,(r0-rin)/(rout-rin));hi=min(1,(r-rin)/(rout-rin))
            cp=30*hi*hi*(1-lo)**2/(rout-rin)
            c2=60*hi*(1-lo)*max(abs(1-2*lo),abs(1-2*hi))/(rout-rin)**2
            cpp=max(c2,cp/max(rin,r0))
            hor1=max(oh1,ch1)+cp*eh
            hor2=max(oh2,ch2)+2*cp*eh1+cpp*eh
            gy=max(poabs*yd+rd,2*a*yscale**2*r)+cp*ey
            yy=max(poabs*ydd+rdd,2*a*yscale**2)+2*cp*ey1+cpp*ey
        sig=min(1,pe)-hor1
        if sig<=0:raise ArithmeticError('polar horizontal rank')
        slope=gy/sig
        curv=(yy+slope*hor2)/sig**2
        ymag=max(abs(ycore)+a*yscale**2*r*r,abs(yl)+ycErr+poabs*Y+rr)
        xy=max(yscale*r+C*yscale**3*r**3,max(1,poabs)*(r+C*r**3)+rr)
        old_horizontal_max=max(old_horizontal_max,max(1,poabs)*(r+C*r**3)+rr)
        max_diameter=max(max_diameter,2*sqrt_upper(xy**2+ymag**2))
        ylo=min(ycore-a*yscale**2*r*r,yl-ycErr-poabs*Y-rr)
        nmin=1/sqrt_upper(1+slope**2);R=q(d)/10
        sup=Q(116,1000)*nmin*ylo-4*slope*xy-R*(Q(116,1000)+4*slope**2)-Q(5,1000)
        min_support=sup if min_support is None else min(min_support,sup)
        for i,k in enumerate((curv,hor1,slope,hor2)):worst[i]=max(worst[i],k)
    if old_horizontal_max>=Q(5,100):raise ArithmeticError("previous full spectral flow may act on the transition")
    return dict(old_horizontal_support_radius_upper=near(old_horizontal_max),whole_patch_kappa_upper=near(worst[0]),horizontal_tangent_error_upper=near(worst[1]),
                world_graph_slope_upper=near(worst[2]),horizontal_hessian_upper=near(worst[3]),support_lower=near(min_support),
                twice_radius_upper=near(max_diameter),strict_pass=bool(worst[0]*q(d)<10 and min_support>0 and max_diameter<q(d)),
                exact_pole_height_float_as_dyadic=near(ycore),exact_vertical_chart_scale_float_as_dyadic=near(pe),
                previous_height_speed=near(ps),tilted_center_speed=near(po),local_old_accel=near(mg),local_tilt_accel=near(mt),
                polar_radius=[float(rin),float(rout)],radial_interval_count=512,
                whole_patch_rational_upper=[str(worst[0].numerator),str(worst[0].denominator)])
