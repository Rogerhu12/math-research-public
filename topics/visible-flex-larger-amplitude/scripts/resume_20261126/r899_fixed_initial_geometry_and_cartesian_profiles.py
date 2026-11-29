#!/usr/bin/env python3
"""Shared finite C2 position model, frozen across all phases and all refinement families.

Each polynomial is represented by its local integrated displacement. This avoids
subtraction of macro-scale coordinates across a millionth-length softened end.
The three returned rows are genuinely the value and its two analytic derivatives.
"""
from functools import lru_cache
import numpy as np
import r897_genuinely_curved_long_shoulders_and_distance_convex_middle as analytic
from r897_genuinely_curved_long_shoulders_and_distance_convex_middle import (
    A0,A1,PORT,RAMP,GUARD,Z,B,RHO,E,ROLL,T,RE,EE,TURN,LONG,RADIUS,EY,SHALLOW,SLOW_ANGLE,radial_angle,
    step,step1,soft,clock,angle,xyz,gate_f,P_CUTS,U_CUTS,E_CUTS)


class Primitive:
    def __init__(self,cuts,velocity,acceleration):
        self.knots=np.unique(np.concatenate([np.linspace(left,right,max(2,1+int(np.ceil((right-left)/.032))))
                                            for left,right in zip(cuts,cuts[1:])]))
        l=self.knots[:-1];h=np.diff(self.knots)
        g,w=analytic.quadrature(48)
        x=l[:,None]+h[:,None]*(1.+g)/2
        avg=np.einsum('ijc,j->ic',velocity(x),w/2)
        v=velocity(self.knots);a=acceleration(self.knots)
        H=h[:,None]
        drift=avg-v[:-1]-.5*H*a[:-1]
        dv=v[1:]-v[:-1]-H*a[:-1]
        da=H*(a[1:]-a[:-1])
        self.coeff=np.stack((v[:-1],.5*H*a[:-1],10*drift-4*dv+.5*da,
                             -15*drift+7*dv-da,6*drift-3*dv+.5*da),axis=1)
        self.anchor=np.vstack((np.zeros((1,avg.shape[-1])),np.cumsum(H*avg,axis=0)))

    def jet(self,x):
        x=np.clip(np.asarray(x,dtype=float),self.knots[0],self.knots[-1])
        i=np.clip(np.searchsorted(self.knots,x,side='right')-1,0,len(self.knots)-2)
        h=(self.knots[i+1]-self.knots[i])[...,None]
        z=(x-self.knots[i])[...,None]/h
        a,b,c,d,e=np.moveaxis(self.coeff[i],-2,0)
        p=self.anchor[i]+h*z*(a+z*(b+z*(c+z*(d+z*e))))
        v=a+z*(2*b+z*(3*c+z*(4*d+z*5*e)))
        acc=(2*b+z*(6*c+z*(12*d+z*20*e)))/h
        return p,v,acc


@lru_cache(maxsize=256)
def long_curve(phase):
    def velocity(v):
        a=angle(v,phase)[0]
        return np.stack((np.cos(a),np.sin(a)),axis=-1)
    def acc(v):
        a,k,_=angle(v,phase)
        return np.stack((-np.sin(a)*k,np.cos(a)*k),axis=-1)
    return Primitive(P_CUTS,velocity,acc)


@lru_cache(maxsize=2)
def turn_curve(radial):
    radius,soften,end=(RHO,E,ROLL) if radial else (RE,EE,TURN)
    def vel(v):
        a=(radial_angle(v) if radial else soft(v,radius,soften))[0]
        cs=np.stack((np.cos(a),np.sin(a)),axis=-1)
        return cs[...,::-1] if radial else cs
    def acc(v):
        a,k,_=radial_angle(v) if radial else soft(v,radius,soften)
        cs=np.stack((-np.sin(a)*k,np.cos(a)*k),axis=-1)
        return cs[...,::-1] if radial else cs
    knots=(0.,SHALLOW,SHALLOW+soften,end-soften,end) if radial else (0.,soften,end-soften,end)
    return Primitive(knots,vel,acc)


def direct(v,phase,n=None):
    return long_curve(float(phase)).jet(v)[0]


@lru_cache(maxsize=1)
def fixed_dimensions():
    corner=turn_curve(False).jet(TURN)[0]
    straight=float(2*(Z-corner[1]))
    side=2*TURN+straight
    return corner,straight,side,2*(LONG+side)


def dimensions(n=None):
    return fixed_dimensions()


def profile_jet(u):
    u=np.asarray(u,dtype=float)
    p,v,a=turn_curve(True).jet(np.minimum(u,ROLL))
    line=np.zeros_like(p);line[...,0]=1.
    tail=np.maximum(u-ROLL,0.)[...,None]
    return p+tail*line,np.where((u>=ROLL)[...,None],line,v),np.where((u>=ROLL)[...,None],0.,a)


def profile(u,n=None):
    return profile_jet(u)[0]


def section_jet(s,phase,n=None):
    _,straight,side,per=dimensions()
    s=np.mod(np.asarray(s,dtype=float),per)
    top=s<=LONG;right=(s>LONG)&(s<=LONG+side)
    bottom=(s>LONG+side)&(s<=2*LONG+side)
    side_mask=~(top|bottom)
    v=np.where(top,s,np.where(bottom,2*LONG+side-s,0.))
    p,vv,aa=long_curve(float(phase)).jet(v)
    shift=direct(LONG,0.)-direct(LONG,phase)
    zz=np.where(top,Z,-Z)
    graph=p+shift+np.stack((np.zeros_like(s),zz),axis=-1)
    u=np.clip(np.where(right,s-LONG,s-2*LONG-side),0.,side)
    half=np.where(u<=side/2,1.,-1.)
    w=np.minimum(u,side-u)
    end,tan,acc=turn_curve(False).jet(np.minimum(w,TURN))
    straight_t=np.zeros_like(end);straight_t[...,1]=1.
    tan=np.where((w>=TURN)[...,None],straight_t,tan)
    acc=np.where((w>=TURN)[...,None],0.,acc)
    depth=end[...,1]+np.maximum(w-TURN,0.)
    cap=np.stack((end[...,0],np.where(half>0,-depth,-2*Z+depth)),axis=-1)
    cap1=np.stack((half*tan[...,0],-tan[...,1]),axis=-1)
    cap2=np.stack((acc[...,0],-half*acc[...,1]),axis=-1)
    face=np.where(right,1.,-1.)[...,None]
    off=np.where(right[...,None],direct(LONG,0.)+np.array([0.,Z]),shift+np.array([0.,-Z]))
    q=np.where(side_mask[...,None],off+face*cap,graph)
    qs=np.where(side_mask[...,None],face*cap1,np.where(top,1.,-1.)[...,None]*vv)
    qss=np.where(side_mask[...,None],face*cap2,aa)
    ang,k,kp=angle(v,phase)
    bend,sk,skp=soft(np.minimum(w,TURN),RE,EE)
    theta=np.where(side_mask,np.where(half>0,-bend,-np.pi+bend)+np.where(right,0.,np.pi),
                   ang+np.where(top,0.,np.pi))
    k=np.where(side_mask,sk,np.where(top,-k,k));kp=np.where(side_mask,half*skp,-kp)
    tangent=np.stack((np.cos(theta),np.sin(theta)),axis=-1)
    j=np.stack((tangent[...,1],-tangent[...,0]),axis=-1)
    js=-k[...,None]*tangent
    jss=-kp[...,None]*tangent-k[...,None]**2*j
    return q,qs,qss,j,js,jss,k,kp


def section(s,phase,n=None):
    q,qs,qss,j,js,jss,k,kp=section_jet(s,phase)
    tangent=np.stack((-j[...,1],j[...,0]),axis=-1)
    return q,tangent,j,k,kp


def rim(s,depth,phase,n=None):
    q,qs,qss,j,js,jss,k,kp=section_jet(s,phase)
    return q+np.asarray(depth)[...,None]*j


def source_core_center(n=None):
    return direct(LONG,0.)/2


def raw_cap_long(s,lam,sign,phase,n=None):
    d,p=profile(T)
    q=direct(s,phase)+direct(LONG,0.)-direct(LONG,phase)
    beta=angle(s,phase)[0]
    j=np.stack((np.sin(beta),-np.cos(beta)),axis=-1)
    f=gate_f(lam);g=(d+.02)*f/Z-.02*lam
    return xyz(q+g[...,None]*j+np.stack((np.zeros_like(f),f),axis=-1),sign*(B+p))
