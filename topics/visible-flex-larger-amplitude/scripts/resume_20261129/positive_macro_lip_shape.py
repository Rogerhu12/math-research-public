"""Physical arclength, three spherical turning arcs and the central variable-yaw word for R873."""
from math import comb
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.chebyshev import chebvander
import density_lip_controls as old
from density_lip_moment import Arc as LinearArc

L=.96
H=.50
R=.17
PAD=.004
WIDTH={"short-gc":.008,"middle-gc":.015,"long-gc":.022}
GAMMA={"short-gc":.0075,"middle-gc":.018,"long-gc":.035}
THETAS={"short-gc":(.02,.029),"middle-gc":(.023,.036),"long-gc":(.028,.04)}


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


def extra_local(edge):
    ar=np.unique(np.r_[edge*np.array([0.,.125,.25,.50,.75,.875,1.,1.05]),
                       L-edge*np.array([0.,.125,.25,.50,.75,.875,1.,1.05])])
    extra=np.array([edge-PAD,edge-PAD*.75,edge-PAD*.5,edge-PAD*.25])
    ar=np.unique(np.r_[ar,extra,L-extra])
    lo=np.zeros_like(ar);hi=np.ones_like(ar)
    for _ in range(50):
        m=(lo+hi)/2;v=clock(m)[0]
        lo=np.where(v<ar,m,lo);hi=np.where(v<ar,hi,m)
    return (lo+hi)/2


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

