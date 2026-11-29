#!/usr/bin/env python3
"""R897 central-first, periodic exact flat cylinder and all charts of its original moving closed guide."""
from functools import lru_cache
import argparse
import json
import numpy as np
from numpy.polynomial.legendre import leggauss


A0 = .02
A1 = 1.02
PORT = 20.
RAMP = 3.
GUARD = .70
Z = 4.15
B = 7.
RHO = 2.08
E = 1e-6
SHALLOW = 21.3
SLOW_ANGLE = .0005
ROLL = SHALLOW + np.pi * RHO / 2 + E
T = ROLL + .006
RE = 2.70
EE = .0001
TURN = np.pi * RE / 2 + EE
LONG = PORT + 2*GUARD
RADIUS = 2.025
EY = np.array([0., 1., 0.])


def step(x):
    x = np.clip(x, 0., 1.)
    return x**3 * (10. + x*(-15. + 6.*x))


def step1(x):
    x = np.clip(x, 0., 1.)
    return 30.*x*x*(1.-x)**2


def soft(x, r, e):
    angle = np.pi/2
    end = r*angle + e
    x = np.clip(x, 0., end)
    m = np.minimum(x, end-x) / e
    u = np.clip(m, 0., 1.)
    prim = np.where(m<1., u**4*(2.5-3*u+u*u), m-.5)
    v = e*prim/r
    return np.where(x <= end/2, v, angle-v), step(m)/r, np.where(x<=end/2,1.,-1.)*step1(m)/(r*e)


@lru_cache(maxsize=32)
def quadrature(n):
    return leggauss(n)


def integral(x, knots, fn, n):
    x = np.asarray(x, dtype=float)
    out = np.zeros(x.shape + (2,))
    nodes, weights = quadrature(n)
    for l, r in zip(knots, knots[1:]):
        half = (np.clip(x, l, r)-l)/2
        v = l + half[...,None]*(nodes+1)
        a, b = fn(v)
        out += half[...,None]*np.stack((a@weights, b@weights), axis=-1)
    return out


def clock(v):
    delta = .02
    low = np.minimum(v, 1.-v)
    m = np.clip(low/delta, 0., 1.)
    primitive = np.where(low<delta, delta*m**4*(2.5-3*m+m*m), low-delta/2)/(1.-delta)
    value = np.where(v<=0.,0.,np.where(v>=1.,1.,np.where(v<=.5,primitive,1.-primitive)))
    first = step(low/delta)/(1.-delta)
    second = np.where(v<=.5,1.,-1.)*step1(low/delta)/(delta*(1.-delta))
    return value, first, second


def angle(s, phase):
    s = np.asarray(s)
    u = s-GUARD
    z = np.minimum(u, PORT-u)/RAMP
    w, d, dd = clock(z)
    a = A0 + (A1-A0)*step(phase/.9)
    return a*w, a*d*np.where(u<=PORT/2,1.,-1.)/RAMP, a*dd/RAMP**2


P_CUTS = tuple(np.unique(np.r_[0., LONG, GUARD+np.array([0.,.02*RAMP,.98*RAMP,RAMP,
                          PORT-RAMP,PORT-.98*RAMP,PORT-.02*RAMP,PORT])]))
U_CUTS = (0.,SHALLOW,SHALLOW+E,ROLL-E,ROLL,T)
E_CUTS = (0.,EE,TURN-EE,TURN)


def direct(s, phase, n=24):
    def velocity(x):
        a = angle(x, phase)[0]
        return np.cos(a),np.sin(a)
    return integral(s, P_CUTS, velocity, n)


@lru_cache(maxsize=32)
def dimensions(n=24):
    def velocity(x):
        a = soft(x, RE, EE)[0]
        return np.cos(a), np.sin(a)
    corner = integral(TURN, E_CUTS, velocity, n)
    straight = 2*(Z-corner[1])
    side = 2*TURN+straight
    return corner, float(straight), float(side), float(2*(LONG+side))


def side_curve(s, n):
    end, straight, length, _ = dimensions(n)
    def velocity(x):
        a=soft(x, RE, EE)[0]
        return np.cos(a),np.sin(a)
    w=np.minimum(s,length-s)
    v=integral(np.minimum(w,TURN),E_CUTS,velocity,n)
    posx=v[...,0]
    top=-v[...,1]-np.maximum(w-TURN,0.)
    z=np.where(s<=length/2,top,-2*Z-top)
    a,k,kp=soft(np.minimum(w,TURN),RE,EE)
    theta=np.where(s<=length/2,-a,-np.pi+a)
    return np.stack((posx,z),axis=-1),theta,k,np.where(s<=length/2,kp,-kp)


def section(s,phase,n=24):
    """xz position, tangent, inward normal, inward signed curvature, and its s derivative."""
    if not 0. <= phase <= .9:
        raise ValueError("phase outside [0,.9]")
    _,_,side,p = dimensions(n)
    s=np.mod(np.asarray(s,dtype=float),p)
    top=s<=LONG
    right=(s>LONG)&(s<=LONG+side)
    bottom=(s>LONG+side)&(s<=2*LONG+side)
    left=~(top|right|bottom)
    v=np.where(top,s,np.where(bottom,2*LONG+side-s,0.))
    w=np.clip(np.where(right,s-LONG,np.where(left,s-2*LONG-side,0.)),0.,side)
    a,da,dda=angle(v,phase)
    shift=direct(LONG,0.,n)-direct(LONG,phase,n)
    graph=direct(v,phase,n)+shift
    cap,theta,k,kp=side_curve(w,n)
    q1=graph+np.stack((np.zeros_like(v),np.where(top,Z,-Z)),axis=-1)
    q2=np.where(right[...,None],direct(LONG,0.,n)+np.array([0.,Z])+cap,
                shift+np.array([0.,-Z])-cap)
    th=np.where(top,a,np.where(bottom,a+np.pi,np.where(right,theta,theta+np.pi)))
    curv=np.where(top,-da,np.where(bottom,da,k))
    curvp=np.where(top|bottom,-dda,kp)
    tan=np.stack((np.cos(th),np.sin(th)),axis=-1)
    return np.where((top|bottom)[...,None],q1,q2),tan,np.stack((tan[...,1],-tan[...,0]),axis=-1),curv,curvp


def radial_angle(u):
    u=np.asarray(u,dtype=float)
    x=np.clip(u/ROLL,0.,1.)
    inc,k,dk=soft(u-SHALLOW,RHO,E)
    ratio=1.-2*SLOW_ANGLE/np.pi
    return (SLOW_ANGLE*step(x)+ratio*inc,
            SLOW_ANGLE*step1(x)/ROLL+ratio*k,
            SLOW_ANGLE*60*x*(1-x)*(1-2*x)/ROLL**2+ratio*dk)


def profile(u,n=24):
    def velocity(v):
        a=radial_angle(v)[0]
        return np.sin(a),np.cos(a)
    return integral(u,U_CUTS,velocity,n)


def xyz(p,y):
    x,y,z=np.broadcast_arrays(p[...,0],y,p[...,1])
    return np.stack((x,y,z),axis=-1)


def middle(s,y,phase,n=24):
    return xyz(section(s,phase,n)[0],y)


def shoulder(s,u,sign,phase,n=24):
    q,t,j,k,ks=section(s,phase,n)
    dp=profile(u,n)
    return xyz(q+dp[...,0,None]*j,sign*(B+dp[...,1]))


def exact_long_shoulder(s,u,sign,phase,n=24):
    """Exact on either long side and its true shoulders; this separate collar is not fixed by the full solve."""
    s=np.asarray(s)
    _,_,side,period=dimensions(n)
    z=np.mod(s,period)
    if np.any(~((z<=LONG)|((z>=LONG+side)&(z<=2*LONG+side)))):
        raise ValueError("the scaled fan is restricted to the two genuine longitudinal arcs")
    factor=A0/(A0+(A1-A0)*step(phase/.9))
    q,t,j,k,ks=section(s,phase,n)
    def velocity(v):
        a=radial_angle(v)[0]
        return factor*np.sin(a),np.sqrt(np.maximum(0.,1.-(factor*np.sin(a))**2))
    dp=integral(u,U_CUTS,velocity,n)
    return xyz(q+dp[...,0,None]*j,sign*(B+dp[...,1]))


def rim(s,depth,phase,n=24):
    q,t,j,k,ks=section(s,phase,n)
    return q+depth*j


def gate_f(lam):
    """Odd monotone coordinate, constant on genuine cap fan collars."""
    return Z*(2*step((lam+.90)/1.80)-1.)


def raw_cap_long(s,lam,sign,phase,n=24):
    """The rectangle joins both real end pieces. lam increasing from bottom to top section."""
    d,p=profile(T,n)
    q=direct(s,phase,n)+direct(LONG,0.,n)-direct(LONG,phase,n)
    beta=angle(s,phase)[0]
    j=np.stack((np.sin(beta),-np.cos(beta)),axis=-1)
    f=gate_f(lam)
    g=(d+.02)*f/Z-.02*lam
    return xyz(q+g[...,None]*j+np.stack((np.zeros_like(f),f),axis=-1),sign*(B+p))


def source_core_center(n=24):
    return direct(LONG,0.,n)/2


def reference_disk(s,radius):
    d,p=profile(T)
    ctr=source_core_center()
    xy=ctr+np.asarray(radius)[...,None]*(rim(s,d,0.)-ctr)
    return xy


def terminal():
    p0=direct(LONG,0.)
    p1=direct(LONG,.9)
    print(json.dumps(dict(reference_angular_period=dimensions()[3],
                          relative_left_translation=(p0-p1).tolist(),
                          hold_lower=float(p1[1]-p0[1]),whole_guide_radius=2.025,
                          initial_diameter_upper=67.1),sort_keys=True))


if __name__=="__main__":
    cmd=argparse.ArgumentParser(description=__doc__)
    cmd.parse_args()
    terminal()
