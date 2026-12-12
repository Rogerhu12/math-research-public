"""A complete family of isometric ruled planes, restricted to two moving, separated Hu disks."""
from fractions import Fraction as F
from math import factorial
import numpy as np
from numpy.polynomial.legendre import leggauss
import r940_certify_one_whole_isometric_hu_bending_disk_with_both_macro_distances_and_all_core_and_hard_rolling_contacts as old

rho=F(31,100);width=F(3,250);mu=F(1,25)
u,wu=leggauss(8);u=(u+1)/2;wu=wu/2


def states(t):
    def smooth(x):
        y=float(np.clip(x,0.,1.))
        return y**3*(10+y*(-15+6*y))
    lift=smooth(2*t);alpha=1.-smooth(2*t-1.)
    return alpha,.70+.20*lift


def curve(p,alpha):
    """Integrate the real tangent angle. Its curvature is continuous at both splice points."""
    r=float(rho);w=float(width);s0=r*np.pi/2-w/2
    x=np.abs(p);first=np.minimum(x,s0);v=np.clip((x-s0)/w,0.,1.)
    a=alpha*first/r
    X=first*np.sinc(a/np.pi)
    Y=.5*(alpha/r)*first**2*np.sinc(a/(2*np.pi))**2
    q=v[:,None]*u
    phase=(alpha/r)*(s0+w*(q-q*q/2))
    X+=w*v*(np.cos(phase)@wu);Y+=w*v*(np.sin(phase)@wu)
    tail=np.maximum(0.,x-(s0+w))
    X+=tail*np.cos(alpha*np.pi/2);Y+=tail*np.sin(alpha*np.pi/2)
    phi=alpha*(first+w*(v-v*v/2))/r
    curvature=np.where(x<s0,alpha/r,np.where(x<s0+w,alpha*(1-v)/r,0.))
    return np.sign(p)*X,Y,np.sign(p)*phi,curvature


def coordinates(px,yy,t,frame):
    alpha,h=states(t)
    X,Y,phi,_=curve(px,alpha)
    position=np.c_[X,Y-.5*alpha,h+yy]@frame.T
    normal=np.c_[np.sin(phi),-np.cos(phi),np.zeros(len(px))]@frame.T
    return position,normal


def disk(mat,t,frame):
    p=float(old.LAM)*mat[:,:,0];q=float(mu)*mat[:,:,1];alpha,h=states(t)
    X,Y,phi,curv=curve(p[0],alpha);cs,sn=np.cos(phi),np.sin(phi)
    z=np.zeros((*p.shape,3));z[0,:,0]=X;z[0,:,1]=Y-.5*alpha
    z[:,:,2]=q;z[0,:,2]+=h;z[1:,:,0]=p[1:]*cs;z[1:,:,1]=p[1:]*sn
    for i,(j,k) in enumerate(((1,1),(1,2),(2,2)),3):
        z[i,:,0]-=curv*sn*p[j]*p[k];z[i,:,1]+=curv*cs*p[j]*p[k]
    return z@frame.T


def certificate():
    # 333/106 < pi < 355/113. Bounding the smooth splice against the sharp
    # round U uses sup angle displacement w/(2r), over total length w.
    p=old.LAM*old.A;pi_lo=F(333,106);newr=old.R;bc=F(1,2);z0=F(7,10)
    angle=width/(2*rho);pos=width*angle
    y=max(bc,p-rho*pi_lo/2+rho-bc)
    cap=old.sqrt_up((rho+pos)**2+(y+pos)**2)
    initial_height=z0+mu*old.A
    hard=old.sqrt_down((old.RE-cap)**2+(z0-mu*old.A-old.Z0)**2)
    dpad=rho+newr
    shifted=max(bc+newr,old.sqrt_up(dpad*dpad+y*y))+pos+newr*angle
    ball=old.sqrt_up(shifted**2+initial_height**2)+newr
    e=old.LAM*old.B;yext=max(bc,e-rho*pi_lo/2+rho-bc)
    ext=old.sqrt_up((rho+pos)**2+(yext+pos)**2+(z0+mu*old.B)**2)
    direct=p-rho-pos;unmarked=old.sqrt_down(p*p+old.Z1**2)-old.HARD
    err=2*width*angle**8/factorial(8)
    assert err<F(2,10**20) and ball<old.HARD and ext<old.HARD
    assert hard>2*newr and old.Z1-mu*old.A-old.Z0>2*newr
    assert 2*(z0-mu*old.A)>2*newr and newr/rho<1
    assert direct>F(3,10)*old.D and unmarked>F(13,100)
    return dict(initial_expanded_disk_radius_upper=str(ext),both_offset_balls_radius_upper=str(ball),
                hard_lifting_distance_lower=str(hard),hard_unrolling_distance_lower=str(old.Z1-mu*old.A-old.Z0),
                start_opposite_distance_lower=str(2*(z0-mu*old.A)),two_sign_material_lower=str(direct),
                unmarked_lower=str(unmarked),complete_plane_reach_lower=str(rho),quadrature_analytic_error=str(err))


if __name__=='__main__':
    for key,val in certificate().items():print(key,val)
