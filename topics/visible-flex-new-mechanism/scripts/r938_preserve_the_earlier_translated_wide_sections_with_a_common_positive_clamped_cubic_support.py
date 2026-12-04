"""A clamped positive-section fallback on the same physical knot sequence for a new slope field."""
import copy
import numpy as np
from scipy.interpolate import BSpline
import r938_build_two_ended_horizontal_slope_primitives_and_pay_both_full_angular_support_moments as slope

def compatible(P,edges):
    z=P.z;lo=z[0];hi=z[-1];t=np.r_[np.repeat(lo,3),z,np.repeat(hi,3)]
    n=len(t)-4;B=BSpline(t,np.eye(n),3);v=np.array([t[i+1:i+4].mean() for i in range(n)])
    x=(v-lo)/(hi-lo);w=x*x*(3-2*x);A=(1-w[:,None])*edges[0][0]+w[:,None]*edges[1][0]
    for zz,E,idx in ((lo,edges[0],np.arange(3)),(hi,edges[1],np.arange(n-3,n))):
        mat=np.array([B(zz,j)[idx] for j in range(3)])
        A[idx]=np.linalg.solve(mat,E)
    H=BSpline(t,A,3)
    S=copy.copy(P);S.acc=H(z,2);S.vel=H(z,1);S.pos=H(z)
    return S

def mixed(P,S,v):
    C=copy.copy(P);C.acc=(1-v)*S.acc+v*P.acc
    # Canonical output uses a single double integral of the continuous angular acceleration.
    vel,off=slope.steps(C.z,C.acc);C.vel=P.vel[:1]+vel;C.pos=P.pos[:1]+(C.z-C.lo)[:,None]*P.vel[:1]+off
    return C
