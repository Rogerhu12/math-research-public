"""R1005 physical arclength primitives with shared analytic knot velocities and accelerations."""
from functools import lru_cache
import math
import numpy as np

import r945_signed_return_and_moving_island_geometry as src


def step_jet(x):
    if x<=0. or x>=1.:
        return (0.,0.,0.) if x<=0. else (1.,0.,0.)
    return (x**3*(10.-15.*x+6.*x*x),30.*x*x*(1.-x)**2,60.*x*(1.-x)*(1.-2.*x))


def turn_jet(turn,x):
    bound=turn.length
    if x<=0.:return turn.start,0.,0.
    if x>=bound:return turn.end,0.,0.
    if x<turn.e or x>bound-turn.e:
        first=x<turn.e
        v=(x if first else bound-x)/turn.e
        k,kp,_=step_jet(v)
        return turn.angle(x),turn.rate*k,(1. if first else -1.)*turn.rate*kp/turn.e
    return turn.angle(x),turn.rate,0.


def transition(x,a,b,lo,hi):
    y,y1,y2=step_jet((x-a)/(b-a))
    return np.array([lo+(hi-lo)*y,(hi-lo)*y1/(b-a),(hi-lo)*y2/(b-a)**2])


def original_angle(s,arm):
    if s<=.02:return np.zeros(3)
    for a,b,c,d in ((.02,.068,0.,.02),(.068,src.A0,.02,.020001),(src.B0,11.8,.020001,.020002)):
        if a<=s<=b:return transition(s,a,b,c,d)
    if src.A0<=s<src.B0:
        i=min(2,np.searchsorted(src.SCUT[1:],s,side="right"))
        v=np.array(turn_jet(src.SCURVES[i],s-src.SCUT[i]))*arm
        v[0]+=.020001
        return v
    return np.array(turn_jet(src.TAIL,s-11.8))


def radial_angle(u):
    if u<=src.U1:return np.array(turn_jet(src.RADIAL[0],u))
    if u<=src.U2:return np.array(turn_jet(src.RADIAL[1],u-src.U1))
    if u<=src.LONG:return transition(u,src.U2,src.LONG,.0001,.0002)
    return np.array(turn_jet(src.RADIAL[2],u-src.LONG))


def pulse(x,width):
    length=src.PULSE.length
    if x<=0. or x>=2*length+width:return np.zeros(3)
    if x<=length:return np.array(turn_jet(src.PULSE,x))
    if x<=length+width:return np.array([src.W,0.,0.])
    a,b,c=turn_jet(src.PULSE,2*length+width-x)
    return np.array([a,-b,c])


def bump(x,interval):
    a,b=interval
    if not a<x<b:return np.zeros(3)
    v=1. if x<=(a+b)/2 else -1.
    z,p,q=step_jet(2*min(x-a,b-x)/(b-a))
    return np.array([z,2*v*p/(b-a),4*q/(b-a)**2])


def moving_angle(g,arm,s):
    h=g.h[arm]
    return (arm*original_angle(s,arm)+g.mu[arm]*(pulse(s-src.FIRST-h,src.P0-h)-pulse(s-src.B0,src.P0+h))
            +g.act[arm][0]*bump(s,src.I1)+g.act[arm][1]*bump(s,src.I2))


def physical_knots(raw,end):
    # Source formulas contain every actual junction. Coalesce coincident boundaries
    # from different descriptions without dropping the final physical endpoint.
    ordered=np.unique(np.clip(np.r_[0.,raw,end],0.,end))
    knots=[0.]
    for x in ordered[1:-1]:
        if x-knots[-1]>1e-12 and end-x>1e-12:knots.append(float(x))
    knots.append(float(end))
    grid=[0.]
    for a,b in zip(knots,knots[1:]):
        n=max(48,int(math.ceil((b-a)/.045)))
        grid.extend(np.linspace(a,b,n+1)[1:])
    return np.array(grid)


class IntegratedDirection:
    """Position is the integral of one piecewise quintic velocity, evaluated locally.

    Angular controls are fixed at a given physical phase. All levels use the same
    normalized subcells and the same definition. Velocity and both of its endpoint
    derivatives are shared. The integral, its speed and its acceleration use the
    same coefficients. An optional endpoint correction uses a C2 clamped clock.
    """
    def __init__(self,angles,breaks,end):
        self.angle=angles;self.grid=physical_knots(breaks,end);self.end=end
        theta,rate,acc=np.array([angles(float(v)) for v in self.grid]).T
        T=np.exp(1j*theta);T1=1j*rate*T;T2=(1j*acc-rate*rate)*T
        h=np.diff(self.grid);a=T[:-1];b=h*T1[:-1];c=.5*h*h*T2[:-1]
        # Local changes avoid subtracting large world positions on 1e-5 clocks.
        dp=a*np.expm1(1j*np.diff(theta))-b-c
        dv=h*T1[1:]-b-2*c
        da=h*h*T2[1:]-2*c
        self.c=np.stack((a,b,c,10*dp-4*dv+da/2,-15*dp+7*dv-da,6*dp-3*dv+da/2),axis=-1)
        self.h=h
        increment=h*np.sum(self.c/np.arange(1,7),axis=1)
        self.base=np.r_[0j,np.cumsum(increment)]
        self.adjust=0j;self.window=(0.,end)
    def close(self,value,window):
        self.adjust=complex(value)-self.base[-1]
        self.window=window
        return self
    def __call__(self,points):
        x=np.asarray(points);i=np.clip(np.searchsorted(self.grid,x,side="right")-1,0,len(self.h)-1)
        h=self.h[i];t=(x-self.grid[i])/h;c=self.c[i]
        vel=c[...,5];der=5*c[...,5];integ=c[...,5]/6
        for k in range(4,-1,-1):
            vel=vel*t+c[...,k];integ=integ*t+c[...,k]/(k+1)
            if k:der=der*t+k*c[...,k]
        pos=self.base[i]+h*t*integ;acc=der/h
        a,b=self.window;z=np.clip((x-a)/(b-a),0.,1.)
        smooth=z**3*(10.-15.*z+6.*z*z)
        slope=30.*z*z*(1.-z)**2/(b-a)
        second=60.*z*(1.-z)*(1.-2.*z)/(b-a)**2
        return np.stack((pos+self.adjust*smooth,vel+self.adjust*slope,acc+self.adjust*second),axis=-1)


def complex_pair(v):return complex(v[0],v[1])


@lru_cache(maxsize=1)
def fixed_guide():
    # The independent R945 material target remains its original analytic H²,0,1.
    # DOP853 endpoint constants are fixed once, independently of branch or grid.
    tol=2e-13
    old={j:src.primitive(src.angular_marks(),lambda s,j=j:src.polar(src.theta0(s,j)),tol) for j in (1,-1)}
    end=src.primitive(src.END.knots,lambda s:src.polar(src.END.angle(s)),tol)
    rad=src.primitive(src.radial_marks(),lambda s:src.polar(src.radial_angle(s))[::-1],tol)
    edge=old[1](src.SE)+[0.,src.Z0]
    arcs={j:IntegratedDirection(lambda s,j=j:original_angle(s,j),src.angular_marks(),src.SE).close(
        complex_pair(edge-[0.,src.Z0]),src.I1) for j in (1,-1)}
    cap_arc=IntegratedDirection(lambda s:turn_jet(src.END,s),src.END.knots,src.END.length).close(
        complex_pair(end(src.END.length)),(0.,src.END.length))
    def rangle(u):
        a=radial_angle(u);return np.array([np.pi/2-a[0],-a[1],-a[2]])
    radial=IntegratedDirection(rangle,src.radial_marks(),src.L).close(complex_pair(rad(src.L)),(src.U2,src.LONG))
    return old,edge,end,rad,arcs,cap_arc,radial


class Geometry(src.AlignedGeometry):
    def __init__(self,t,tol=2e-11):
        if not 0<=t<=.9:raise ValueError("phase outside R945 domain")
        self.t,self.tol=t,tol;self.tau=float(src.smooth(t/.9))
        self.lens=src.LensPair(self.tau,tol)
        self.delta=float(self.lens.shift[0]);self.bz=float(self.lens.dp[2])
        self.original,self.edge,self.endarc,self.rad,self.fixed_arms,self.fixed_end,self.fixed_radial=fixed_guide()
        self.dL,self.pL=self.rad(src.L)
        self.arms,self.mu,self.h,self.act,self.error,self.cuts={},{},{},{},{},{}
        self.material_arms={}
        for j in (1,-1):
            self._arm(j)
            if t:
                M=complex(self.delta/2,j*src.Z0+self.bz)
                E=complex(self.edge[0],j*self.edge[1])
                self.material_arms[j]=IntegratedDirection(lambda s,j=j:moving_angle(self,j,s),self.cuts[j],src.SE).close(
                    E-M,src.I1)
