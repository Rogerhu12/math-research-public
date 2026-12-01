"""Conjugate true circular latitude motion to the actual ellipse-parallel stadium, with a genuine spatial two-jet."""
import numpy as np
from r935_material_stadium_between_two_displaced_parallel_planar_ports import (
    DELTA,RIM,HALF,PARALLEL,HEIGHT,MINOR,Jet,jet,s5,sn,cs,length,sext,inverse)
from r935_eight_wide_curvature_caps_on_the_rounded_stadium import vec_jets

R0=1.32
RB=RIM+.95
SIDE=DELTA+PARALLEL*np.pi
TOTAL=2*(RB-R0)+SIDE


def support(p):
    c,s=cs(p),sn(p)
    H=length(c*c+MINOR**2*s*s)
    hp=(MINOR**2-1)*s*c*inverse(H)
    return c,s,H,hp


def chart(r,p):
    c,s,h,hp=support(p)
    w=s5((r-R0)*(1/.52))
    d=h-.95
    return (r+w*d)*c-w*hp*s,(r+w*d)*s+w*hp*c


def partials(r,p):
    c=np.cos(p);s=np.sin(p);h=np.hypot(c,MINOR*s)
    hp=(MINOR**2-1)*c*s/h
    z=np.clip((r-R0)/.52,0.,1.)
    w=z**3*(10-15*z+6*z*z);wr=30*z*z*(1-z)**2/.52
    n=np.column_stack((c,s));j=np.column_stack((-s,c))
    e=(h-.95)[:,None]*n+hp[:,None]*j
    value=r[:,None]*n+w[:,None]*e
    return value,n,j,1+wr*(h-.95),wr*hp,r+w*(MINOR**2/h**3-.95)


def solve2(v,n,j,a,b,c):
    vr=np.einsum('ni,ni->n',v,n)/a
    return vr,(np.einsum('ni,ni->n',v,j)-b*vr)/c


def inverse_chart(X):
    xy=X[:,0,:2]
    r=np.linalg.norm(xy,axis=1);p=np.arctan2(xy[:,1],xy[:,0])
    for _ in range(8):
        f,n,j,a,b,c=partials(r,p)
        dr,dp=solve2(xy-f,n,j,a,b,c);r+=dr;p+=dp
    f,n,j,a,b,c=partials(r,p)
    err=float(np.max(np.linalg.norm(xy-f,axis=1),initial=0.))
    if err>2e-10 or not np.isfinite(err) or np.any(a*c<=0):raise ValueError('horizontal stadium inverse failed')
    der=np.stack([solve2(X[:,i,:2],n,j,a,b,c) for i in (1,2)],axis=1)
    R=Jet(r,der[0,0],der[0,1]);P=Jet(p,der[1,0],der[1,1]);cx,cy=chart(R,P)
    h=np.stack((cx.six()[3:],cy.six()[3:]),axis=-1)
    sec=np.stack([solve2(X[:,idx,:2]-h[idx-3],n,j,a,b,c) for idx in (3,4,5)],axis=1)
    return Jet(r,der[0,0],der[0,1],*sec[0]),Jet(p,der[1,0],der[1,1],*sec[1]),err


def core_offset_clock(u):
    v=Jet(u-2.,u=1.);w=1-v
    a=DELTA*(1-6*v*v+4*v*v*v)
    b=280*HALF*v*v*v*w*w*w
    den=a.v*a.v+b.v*b.v
    th=np.arctan2(b.v,a.v)
    d=(a.v*b.u-b.v*a.u)/den
    dd=(a.v*b.uu-b.v*a.uu-2*(a.v*a.u+b.v*b.u)*d)/den
    return RB-R0+DELTA*v+PARALLEL*Jet(th,u=d,uu=dd)


def flat_speed(s,edge):
    # Integral of a clipped quintic derivative window, with zero initial/terminal speed and acceleration.
    t=np.clip(s.v/edge,0.,1.)
    val=edge*(2.5*t**4-3*t**5+t**6)+np.maximum(s.v-edge,0.)
    vel=t**3*(10-15*t+6*t*t)
    acc=30*t*t*(1-t)**2/edge
    return s.chain(val,vel,acc)


def angle_from_clock(s,edge):
    # I(s) = linear speed clock with identical small ramps at each end.
    a=flat_speed(s,edge)
    # Subtract the ramp beginning at TOTAL-edge. For s>=TOTAL this yields a constant.
    b=flat_speed(s-(TOTAL-edge),edge)
    return 1-2*(a-b)*(1/(TOTAL-edge))


def seed(X,u,t,clock):
    # X includes all original material reliefs. Only this true physical XY is inverted.
    edge,rate=clock
    out=X.copy();rad=np.linalg.norm(X[:,0,:2],axis=1);inner=rad<=R0-1e-8
    for side,sign in ((u<=2.,1.),(u>=3.,-1.)):
        ids=np.flatnonzero(side&inner)
        if len(ids):
            h=sign*t*np.pi/2
            c,s=(0.,sign) if t==1. else (np.cos(h),np.sin(h))
            out[ids,:,0]=c*X[ids,:,0]-s*X[ids,:,1]
            out[ids,:,1]=s*X[ids,:,0]+c*X[ids,:,1]
    ids=np.flatnonzero(~inner);error=0.
    if len(ids):
        R,P,error=inverse_chart(X[ids])
        side=(u[ids]>2.)&(u[ids]<3.)
        sig=np.array((R-R0).six()).copy()
        lower=u[ids]>=3.
        sig[:,lower]=np.array((TOTAL-(R-R0)).six())[:,lower]
        if np.any(side):sig[:,side]=np.array(core_offset_clock(u[ids][side]).six())
        phi=angle_from_clock(Jet(*sig),edge)
        # Redistribute speed away from the largest-radius side latitudes, retaining the same face rotations.
        phi=phi-(rate/np.pi)*sn(np.pi*phi)
        angle=(np.pi/2*t)*phi
        x,y=chart(R,P+angle)
        out[ids,:,0]=np.stack(x.six(),axis=1);out[ids,:,1]=np.stack(y.six(),axis=1)
    # A strictly signed microscopic x-stretch
    # supplies a second early-time image test while leaving the exact quarter-turn unchanged.
    out[:,:,0]*=1+2.**-20*t*(1-t)
    return out,error
