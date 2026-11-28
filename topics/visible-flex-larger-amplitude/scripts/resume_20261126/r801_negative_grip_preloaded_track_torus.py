"""An explicitly thick torus with a nonconvex preloaded centerline.

s is true initial/physical centerline arclength and v the full normal-circle
angle. Output is F,Fs,Fv,Fss,Fsv,Fvv in Cartesian world coordinates.
The signed planar curvature is positive for a counterclockwise circle.
"""
from functools import lru_cache
from math import factorial
import numpy as np
from r740_rolled_disk_seed import rule

A=.09
LIP=.001
RAMP=.02
HOLD=.25
HALFB=.14
PI=np.pi
GRIP_HALF_S=.248
GRIP_HALF_V=.10
D_UPPER=2.181
REACH_LOWER=.07
MARKS=np.array([0.,LIP,HOLD,HOLD+RAMP,PI/2-HALFB,PI/2,PI/2+HALFB,
                PI-HOLD-RAMP,PI-HOLD,PI])
B_NORMAL=HALFB*2**13*factorial(6)**2/factorial(13)
W_AREA=PI-2*HOLD-RAMP


def ramp(t):
    x=np.clip(t,0.,1.)
    f=x**4*(35+x*(-84+x*(70-20*x)))
    p=140*x**3*(1-x)**3
    pp=420*x*x*(1-x)**2*(1-2*x)
    return f,p,pp


def bump6(z):
    v=np.maximum(1-z*z,0.)
    return (v**6,-12*z*v**5,-12*v**4*(1-11*z*z),
            360*z*v**4-960*z**3*v**3)


def control(theta,phase):
    x=np.mod(theta,PI)
    lo=x<=PI/2
    edge=np.where(lo,x,PI-x)
    w,wp,wpp=ramp((edge-HOLD)/RAMP)
    wp=wp*np.where(lo,1.,-1.)/RAMP
    wpp=wpp/(RAMP*RAMP)
    bb,bp,bpp,_=bump6((x-PI/2)/HALFB)
    factor=.8*np.sin(float(phase))**2
    return (1+factor*(W_AREA*bb/B_NORMAL-w),
            factor*(W_AREA*bp/(HALFB*B_NORMAL)-wp),
            factor*(W_AREA*bpp/(HALFB**2*B_NORMAL)-wpp))


def dent(theta):
    signed=np.mod(theta,2*PI)-PI
    f,p,pp,ppp=bump6(signed/LIP)
    amp=(LIP*LIP)/6
    return amp*f,(amp/LIP)*p,(amp/LIP**2)*pp,(amp/LIP**3)*ppp


def rates(theta,phase):
    r,rp,rpp=control(theta,phase)
    _,dp,dpp,dppp=dent(theta)
    c,s=np.cos(theta),np.sin(theta)
    gx=-r*s+dp
    gy=r*c
    gxx=-rp*s-r*c+dpp
    gyy=rp*c-r*s
    gxxx=-rpp*s-2*rp*c+r*s+dppp
    gyyy=rpp*c-2*rp*s-r*c
    return gx,gy,gxx,gyy,gxxx,gyyy


def integrate(lo,hi,phase,order):
    q,weights=rule(order)
    lo,hi=np.broadcast_arrays(lo,hi)
    width=hi-lo
    x=lo[...,None]+width[...,None]*q
    r=control(x,phase)[0]
    gx,gy,*_=rates(x,phase)
    return width[...,None]*np.stack(((-r*np.sin(x))@weights,
                      (r*np.cos(x))@weights,np.hypot(gx,gy)@weights),axis=-1)


@lru_cache(maxsize=256)
def table(phase,order):
    cuts=np.unique(np.r_[MARKS,PI+MARKS,PI-LIP,2*PI-LIP])
    rows=integrate(cuts[:-1],cuts[1:],phase,order)
    cum=np.vstack((np.zeros(3),np.cumsum(rows,axis=0)))
    return cuts,cum


def period(order=24):
    return float(table(0.,int(order))[1][-1,2])


def stations(s,phase,order):
    cuts,tab=table(float(phase),int(order))
    target=np.mod(s,period(order))
    ii=np.clip(np.searchsorted(tab[:,2],target,side='right')-1,0,len(cuts)-2)
    left,right=cuts[ii].copy(),cuts[ii+1].copy()
    base=target-tab[ii,2]
    for _ in range(44):
        mid=(left+right)/2
        value=integrate(cuts[ii],mid,phase,order)[...,2]
        left=np.where(value<base,mid,left)
        right=np.where(value<base,right,mid)
    return (left+right)/2


def chart_jet(s,v,phase=0.,order=24):
    s,v=np.broadcast_arrays(np.asarray(s,float),np.asarray(v,float))
    shape=s.shape
    theta=stations(s.ravel(),float(phase),int(order))
    v=v.ravel()
    cuts,tab=table(float(phase),int(order))
    ii=np.clip(np.searchsorted(cuts,theta,side='right')-1,0,len(cuts)-2)
    row=tab[ii]+integrate(cuts[ii],theta,phase,order)
    gx,gy,gxx,gyy,gxxx,gyyy=rates(theta,phase)
    speed=np.hypot(gx,gy)
    cross=gx*gyy-gy*gxx
    k=cross/speed**3
    ks=(gx*gyyy-gy*gxxx)/speed**4-3*cross*(gx*gxx+gy*gyy)/speed**6
    zero=np.zeros_like(theta)
    t=np.column_stack((gx/speed,gy/speed,zero))
    n=np.column_stack((gy/speed,-gx/speed,zero))
    z=np.column_stack((zero,zero,1+zero))
    curve=np.column_stack((1.+row[:,0]+dent(theta)[0],row[:,1],zero))
    c=np.cos(v)[:,None]
    si=np.sin(v)[:,None]
    m=1+A*k[:,None]*c
    nv=c*n+si*z
    return np.stack((curve+A*nv,m*t,A*(-si*n+c*z),
            A*ks[:,None]*c*t-m*k[:,None]*n,-A*k[:,None]*si*t,-A*nv),
            axis=1).reshape(shape+(6,3))


def in_grip(s,v,order=24):
    p=period(order)
    sl=np.mod(np.asarray(s)+p/2,p)-p/2
    vl=np.mod(np.asarray(v),2*PI)-PI
    return (np.abs(sl)<=GRIP_HALF_S)&(np.abs(vl)<=GRIP_HALF_V)
