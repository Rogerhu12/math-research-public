"""R866 exact recompiled sleeve and variable-yaw central trace for the R869 physical solver."""
from math import comb
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.chebyshev import chebvander
import density_lip_controls as old
from density_lip_moment import Arc as LinearArc

L=.90
H=.47
R=.17
YAW=.025
BASE=.001
SLEEVE=2*R*YAW+BASE
CENTRAL=L-2*SLEEVE
THETAS={"low-yaw":(.02,.055),"middle-yaw":(.035,.095),"high-yaw":(.065,.12)}


def size(sp):
    return (2,1+sp["radial_modes"],1+2*sp["angular_modes"],sp["time_modes"],1)


def lift(z,sp):
    out=np.zeros(size(sp));_,r,a,t,_=z.shape;out[:,:r,:a,:t]=z;return out


def radial(s,n):
    # A constant in s cancels in the normalized residual density.
    return chebvander(2*s-1,n)[...,1:]


def clock(t):
    a,b,c=old.clock(t)
    k=(L-1)/(old.L-1)
    return t+k*(a-t),1+k*(b-1),k*c


def stop(x):
    return old.shared_stop(comb, x)


def central_angles(s,theta):
    return old.shared_central_angles(stop, s, theta)


def pulse_angle(v):
    v=np.asarray(v);z=np.clip(2*v,0,1)
    first=1-(1-z)**8*(1+8*z);der=144*z*(1-z)**7
    second,dp=stop(2-2*v)
    return YAW*np.where(v<=.5,first,second),YAW*np.where(v<=.5,der,-2*dp)


def pulse_parameter(l):
    l=np.asarray(l);lo=np.zeros_like(l);hi=np.ones_like(l)
    for _ in range(49):
        v=(lo+hi)/2;g,_=pulse_angle(v)
        m=R*np.where(v<=.5,g,2*YAW-g)+BASE*v
        lo=np.where(m<l,v,lo);hi=np.where(m<l,hi,v)
    v=np.where(l<=0,0.,np.where(l>=SLEEVE,1.,(lo+hi)/2))
    return v


def extra_local():
    return old.shared_extra_local(L, SLEEVE, clock)


def trace(s,theta):
    return old.shared_trace(central_angles, s, theta)


def primitive(s,theta):
    return old.shared_primitive(R, central_angles, s, theta)


class Arc(LinearArc):
    # The inherited integral/adjoint act only on the *residual* part. The
    # full preallocated length and position are analytical at every query.
    def __init__(self,s,p,l,theta):
        return old.shared_arc_init(R, primitive, trace, self, s, p, l, theta)

def theta_derivative(s,theta):
    phi,_,eta,_=central_angles(s,theta)
    h=1-2*stop((s-.38)/.24)[0]
    return np.stack(np.broadcast_arrays(0*phi,-np.sin(phi)*np.sin(eta)*h,np.sin(phi)*np.cos(eta)*h),axis=-1)


class Sleeve:
    def __init__(self,donor,side,level):
        self.a=(2.,1.)[side];self.e=(1.,-1.)[side];self.donor=donor
        def rhs(v,y):
            radius,shift=y;g,gp=pulse_angle(np.array(v))
            length=R*abs(gp)+BASE
            angular=np.sin(g)/np.hypot(radius*donor.lam,1.e-7)
            return length*np.array([self.e*np.cos(g)-donor.h*angular,angular])
        self.steps=[];initial=[self.a,0.]
        for a,b in ((0.,.5),(.5,1.)):
            call=solve_ivp(rhs,(a,b),initial,method="DOP853",dense_output=True,
                     rtol=2e-12/level,atol=2e-14/level,max_step=.045/level)
            if not call.success:raise ArithmeticError("physical common-material sleeve integration failed")
            self.steps.append(call.sol);initial=call.y[:,-1]
        self.radius,self.shift=map(float,initial)

    def at(self,l):
        v=pulse_parameter(l)
        y=np.empty((2,len(v)))
        for i,k in enumerate((v<=.5,v>.5)):
            if np.any(k):y[:,k]=self.steps[i](v[k])
        gamma=pulse_angle(v)[0]
        return y[0],y[1],np.cos(gamma),np.sin(gamma)
