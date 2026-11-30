#!/usr/bin/env python3
"""R1221: equal-perimeter ellipse-to-circle necks and exact round returns.

Physical six jets differentiate one implicitly arclength-parametrized surface.
The finite elliptic inverse and edge quadratures evaluate the analytic formulas.
Both a common R1220 reference and an explicitly modified design are exposed.
"""
from __future__ import annotations
import math
import numpy as np
from scipy.special import ellipe, ellipeinc
import r1220_tall_ellipse_static_seed as base

A,B,R,EDGE,H=base.A,base.B,base.R,base.EDGE,base.H
FLAT,NECK=base.FLAT,base.NECK
PLANE_BLEND,PLANE_LENGTH=base.PLANE_BLEND,base.PLANE_LENGTH
PLANAR_START_SCALE,CAP_R=base.PLANAR_START_SCALE,base.CAP_R
LARC,W,ACTIVE_END=base.LARC,base.W,base.ACTIVE_END
PERIMETER,R0,AEND,ZARC,ZTOP=base.PERIMETER,base.R0,base.AEND,base.ZARC,base.ZTOP
cap_points,cap_height_jet=base.cap_points,base.cap_height_jet
profile,reference_metric=base.profile,base.reference_metric
material_normal_angle,smooth=base.material_normal_angle,base.smooth
CLOCK_BOX=0.005
CLOCK_V=1.15
CLOCK_ACCEL=2.70
CLOCK_TIME=H-FLAT-CLOCK_BOX
CLOCK_UP=CLOCK_V/CLOCK_ACCEL
CLOCK_DOWN=2*(CLOCK_TIME-1/CLOCK_V)-CLOCK_UP
CLOCK_DECEL=CLOCK_V/CLOCK_DOWN

def _box_primitive(x):
    """Box convolution of x_+^2/2 and its first two derivatives."""
    x=np.asarray(x,float)
    v=np.clip(x,0.,CLOCK_BOX)
    right=np.maximum(x-CLOCK_BOX,0.)
    return (v**3/(6*CLOCK_BOX)+right*(CLOCK_BOX+right)/2,
            v*v/(2*CLOCK_BOX)+right, v/CLOCK_BOX)

def round_clock(w):
    w=np.asarray(w,float)
    x=np.clip(w-FLAT,0.,H-FLAT)
    value=[np.zeros_like(x) for _ in range(3)]
    for shift,coefficient in ((0.,CLOCK_ACCEL),(CLOCK_UP,-CLOCK_ACCEL),
              (CLOCK_TIME-CLOCK_DOWN,-CLOCK_DECEL),(CLOCK_TIME,CLOCK_DECEL)):
        primitive=_box_primitive(x-shift)
        for j in range(3):
            value[j]=value[j]+coefficient*primitive[j]
    going=(w>FLAT)&(w<H)
    return (np.where(going,value[0],np.where(w>=H,1.,0.)),
            np.where(going,value[1],0.),np.where(going,value[2],0.))

def pooled_reference_metric(w):
    """Optional separate target chosen prior to any freezing."""
    E,G=base.reference_metric(w)
    derivative=round_clock(w)[1]
    return E+.11*derivative**2,G

def _ellipse_data(u):
    c,s=np.cos(u),np.sin(u)
    h=np.sqrt(4*c*c+s*s)
    hp=-3*c*s/h
    rho=4/h**3
    rhop=-3*rho*hp/h
    beta=np.arctan2(s,2*c)
    beta=np.where(beta<0,beta+2*math.pi,beta)
    beta=np.where(u<=0,0.,np.where(u>=2*math.pi,2*math.pi,beta))
    arclength=2*(ellipeinc(beta-math.pi/2,.75)+ellipe(.75))
    return c,s,h,hp,rho,rhop,arclength

def _stationary_angle(q,lam,offset):
    """Invert the strictly positive true perimeter primitive."""
    f=R0-offset
    target=f*q
    lo=np.zeros_like(q)
    hi=np.full_like(q,2*math.pi)
    u=q.copy()
    for _ in range(64):
        *_,rho,unused,arc=_ellipse_data(u)
        residual=(1-lam)*arc+(lam*R0-offset)*u-target
        lo=np.where(residual<0,u,lo)
        hi=np.where(residual>=0,u,hi)
        speed=(1-lam)*rho+lam*R0-offset
        trial=u-residual/speed
        accept=(trial>lo)&(trial<hi)
        u=np.where(residual==0,u,np.where(accept,trial,(lo+hi)/2))
    return np.where(q==0,0.,u)

def _neck_jet(q,w):
    lam,lw,lww=round_clock(w)
    a,aw,aww=base._neck(w)
    f=R0-a
    u=_stationary_angle(q,lam,a)
    co,si,h,hp,rho,rhop,arc=_ellipse_data(u)
    k=(1-lam)*h+lam*R0-a
    ku=(1-lam)*hp
    k_w=lw*(R0-h)-aw
    k_uw=-lw*hp
    k_ww=lww*(R0-h)-aww
    k_uww=-lww*hp
    radius=(1-lam)*rho+lam*R0-a
    radius_u=(1-lam)*rhop
    radius_w=lw*(R0-rho)-aw
    arc_w=lw*(R0*u-arc)-aw*u
    arc_ww=lww*(R0*u-arc)-aww*u
    uq=f/radius
    uw=(-aw*q-arc_w)/radius
    uqq=-radius_u*uq**2/radius
    uqw=(-aw-(radius_w+radius_u*uw)*uq)/radius
    uww=(-aww*q-arc_ww-2*radius_w*uw-radius_u*uw**2)/radius

    zero=np.zeros_like(q)
    one=np.ones_like(q)
    n=np.stack((co,si,zero),axis=-1)
    tangent=np.stack((-si,co,zero),axis=-1)
    vertical=np.stack((zero,zero,one),axis=-1)
    def mul(scalar,vec):
        return scalar[...,None]*vec
    Y=mul(k,n)+mul(ku,tangent)+mul(w,vertical)
    Yu=mul(radius,tangent)
    Yw=mul(k_w,n)+mul(k_uw,tangent)+vertical
    Yuu=mul(radius_u,tangent)-mul(radius,n)
    Yuw=mul(radius_w,tangent)
    Yww=mul(k_ww,n)+mul(k_uww,tangent)
    return (Y,mul(uq,Yu),Yw+mul(uw,Yu),
            mul(uq*uq,Yuu)+mul(uqq,Yu),
            mul(uq,Yuw)+mul(uq*uw,Yuu)+mul(uqw,Yu),
            Yww+mul(2*uw,Yuw)+mul(uw*uw,Yuu)+mul(uww,Yu))

def _round_jet(q,w):
    a,z,ap,zp,app,zpp=base.profile(w)
    f,fp,fpp=R0-a,-ap,-app
    planar=w>H+LARC
    v=np.maximum(0.,w-H-LARC)
    aa,aa1,aa2,off,off1,off2=base._planar_profile(v)
    f=np.where(planar,aa*(R0-AEND)+off,f)
    fp=np.where(planar,aa1*(R0-AEND)+off1,fp)
    fpp=np.where(planar,aa2*(R0-AEND)+off2,fpp)
    z=np.where(planar,ZTOP,z)
    zp=np.where(planar,0.,zp)
    zpp=np.where(planar,0.,zpp)
    c,s=np.cos(q),np.sin(q)
    zero=np.zeros_like(q)
    return (np.stack((f*c,f*s,z),axis=-1),
            np.stack((-f*s,f*c,zero),axis=-1),
            np.stack((fp*c,fp*s,zp),axis=-1),
            np.stack((-f*c,-f*s,zero),axis=-1),
            np.stack((-fp*s,fp*c,zero),axis=-1),
            np.stack((fpp*c,fpp*s,zpp),axis=-1))

def seed_jet(q,w):
    """F,Fq,Fw,Fqq,Fqw,Fww on the unchanged material chart."""
    q,w=np.broadcast_arrays(np.mod(np.asarray(q,float),2*math.pi),np.asarray(w,float))
    shape=q.shape
    q,w=q.ravel(),w.ravel()
    answer=[np.empty((q.size,3)) for _ in range(6)]
    for mask,operation in ((w<H,_neck_jet),(w>=H,_round_jet)):
        if np.any(mask):
            for dest,val in zip(answer,operation(q[mask],w[mask])):
                dest[mask]=val
    return tuple(v.reshape(shape+(3,)) for v in answer)

CONSTANTS=dict(base.CONSTANTS,round_neck=True,clock_box=CLOCK_BOX,
               maximum_clock_speed=CLOCK_V,positive_acceleration=CLOCK_ACCEL,
               negative_acceleration=CLOCK_DECEL,conditional_pooled_gamma=.11)
