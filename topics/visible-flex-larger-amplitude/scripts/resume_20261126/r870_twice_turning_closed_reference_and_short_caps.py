#!/usr/bin/env python3
"""Reconstruct R870's closed reference sphere and exact two-stage cap/end motion, using actual material lengths."""
from functools import lru_cache
import argparse
import json
import numpy as np
from numpy.polynomial.legendre import leggauss

S=2.30
BETA=.04
END_R=.74
END_E=1e-4
END_L=END_R*(np.pi/2+BETA)+END_E
Q=S+END_L
B=.46
RHO=.21
E=1e-6
THETA=1.2
L1=RHO*np.pi/2+E
LA=RHO*THETA+E
L2=L1+LA
LC=L2+LA
T=LC+.006
WALL=2.27
PORT=1.85
DURATION=.22
R=.201


def step(v):
    x=np.clip(v,0,1)
    return x**3*(10+x*(-15+6*x))


def step_derivative(v):
    x=np.clip(v,0,1)
    return 30*x*x*(1-x)**2


def soft_clock(v,omega,r,e):
    ell=r*omega+e
    y=np.clip(v,0,ell)
    h=np.minimum(y,ell-y)/e
    k=np.clip(h,0,1)
    prim=np.where(h<1,k**4*(2.5-3*k+k*k),h-.5)
    angle=np.where(y<=ell/2,e*prim/r,omega-e*prim/r)
    return angle,step(h)/r


def angle(s):
    s=np.asarray(s);a,k=soft_clock(s-S,np.pi/2+BETA,END_R,END_E)
    return np.where(s<=S,BETA*step(s/S),BETA-a),np.where(s<=S,-BETA*step_derivative(s/S)/S,k)


def turn(u):
    a0,k0=soft_clock(u,np.pi/2,RHO,E)
    a1,k1=soft_clock(u-L1,THETA,RHO,E)
    a2,k2=soft_clock(u-L2,THETA,RHO,E)
    return a0+a1-a2,k0+k1-k2


@lru_cache(maxsize=32)
def rule(n):
    return leggauss(n)


def integral(x,bounds,fn,n):
    x=np.asarray(x,dtype=float)
    nodes,weights=rule(n);out=np.zeros(x.shape+(2,))
    for l,r in zip(bounds[:-1],bounds[1:]):
        h=(np.clip(x,l,r)-l)/2;v=l+h[...,None]*(nodes+1)
        a=fn(v)
        out+=h[...,None]*np.stack((a[0]@weights,a[1]@weights),axis=-1)
    return out


SECTION_KNOTS=(0.,S,S+END_E,Q-END_E,Q)
ROLL_KNOTS=(0.,E,L1-E,L1,L1+E,L2-E,L2,L2+E,LC-E,LC,T)


def full_section(s,n=24):
    # Start at the upper midpoint and travel through right tip, lower midpoint, then left tip.
    v=np.mod(s,4*Q);sector=np.minimum(3,np.floor(v/Q).astype(int))
    z=v-sector*Q;arc=np.where((sector==0)|(sector==2),z,Q-z)
    signx=np.where(sector<2,1.,-1.);signz=np.where((sector==0)|(sector==3),1.,-1.)
    direction=np.where((sector==0)|(sector==2),1.,-1.)
    def tangent(t):
        a,_=angle(t);return np.cos(a),np.sin(a)
    base=integral(arc,SECTION_KNOTS,tangent,n)
    tip=integral(np.asarray(Q),SECTION_KNOTS,tangent,n)
    q=np.stack((signx*base[...,0],signz*(base[...,1]-tip[1])),axis=-1)
    a,k=angle(arc);t=np.stack((signx*direction*np.cos(a),signz*direction*np.sin(a)),axis=-1)
    inward=np.stack((t[...,1],-t[...,0]),axis=-1)
    return q,t,inward,k


def profile(u,n=24):
    def tangent(v):
        a,_=turn(v);return np.sin(a),np.cos(a)
    return integral(u,ROLL_KNOTS,tangent,n)


def heights(n=24):
    d,p=profile(np.asarray(T),n);peak=B+profile(np.asarray(L1),n)[1]
    return float(d),float(B+p),float(peak)


def reference(s,u,sign,n=24):
    q,t,j,k=full_section(s,n);dp=profile(u,n);d=dp[...,0];p=dp[...,1]
    planar=q+d[...,None]*j
    return np.stack((planar[...,0],sign*(B+p),planar[...,1]),axis=-1)


def linear_step(v):
    z=np.asarray(v);d=.02;m=np.minimum(z,1-z);q=np.clip(m/d,0,1)
    half=np.where(m<d,d*q**4*(2.5-3*q+q*q),m-d/2)/(1-d)
    return np.where(z<=0,0,np.where(z>=1,1,np.where(z<=.5,half,1-half)))


def amplitudes(time):
    if not 0<=time<=.9:raise ValueError("phase outside [0,.9]")
    return (float(step(time/.45)),float(step(time/.45))) if time<=.45 else (1.,float(1-step((time-.45)/.45)))


def cap_angle(x,time):
    x=np.asarray(x);a,b=amplitudes(time);left=(x<0);v=np.where(left,x+PORT,x)
    h=linear_step(np.minimum(v,PORT-v)/DURATION)
    return np.where(left,a,-b)*h


def pulse_knots():
    d=DURATION;v=np.array([0,.02*d,.98*d,d,PORT-d,PORT-.98*d,PORT-.02*d,PORT])
    return tuple(np.unique(np.r_[v-PORT,v]))


def cap_mid(x,t,n=24):
    x=np.asarray(x,dtype=float);p=pulse_knots()
    def tangent(v):
        a=cap_angle(v,t);return np.cos(a),np.sin(a)
    disp=integral(x,p,tangent,n)
    pos=disp+np.stack((-PORT+np.minimum(x+PORT,0)+np.maximum(x-PORT,0),0*x),axis=-1)
    end=integral(np.asarray(PORT),p,tangent,n)+np.array([-2*PORT,0.])
    return pos-end


def cap(x,z,sign,time,n=24):
    _,Y,_=heights(n);x,z=np.broadcast_arrays(x,z);xy=cap_mid(x,time,n)
    return np.stack((xy[...,0],xy[...,1]+sign*Y,z),axis=-1)


def unfolded_axis(u,sign,n=24):
    def tangent(v):
        a,_=turn(v);return np.sin(a),abs(np.cos(a))
    return sign*(B+integral(u,ROLL_KNOTS,tangent,n)[...,1])


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--phase',type=float,default=.9)
    ap.add_argument('--order',type=int,default=24)
    opt=ap.parse_args();dt,Y,M=heights(opt.order)
    left=cap_mid(np.asarray(-PORT),opt.phase,opt.order)-np.array([-PORT,0.])
    unfolded=unfolded_axis(np.asarray(T),1,opt.order)
    print(json.dumps(dict(phase=opt.phase,penetration=dt,cap_half_height=Y,actual_axial_peak=M,
        true_unfolded_cap_half_height=float(unfolded),registered_left_translation=left.tolist(),
        uniform_opposite_cap_squared_margin_lower=float(4*unfolded**2-4*Y**2-4*Y*1.40),
        normal_radius=R,initial_diameter_upper=6.49),sort_keys=True))


if __name__=='__main__':
    main()
