#!/usr/bin/env python3
"""Full-width material-angle correction of the R1221 closed sphere.

The coordinate clock and its two derivatives come from a single polynomial
primitive.  The physical support sections, rigid caps and metric are R1221's.
"""
from __future__ import annotations
import math
import numpy as np
from scipy.special import ellipeinc
import r1221_equal_perimeter_round_tail_seed as original

A,B,R,EDGE,H=original.A,original.B,original.R,original.EDGE,original.H
FLAT,NECK,PLANE_BLEND,PLANE_LENGTH=original.FLAT,original.NECK,original.PLANE_BLEND,original.PLANE_LENGTH
PLANAR_START_SCALE,CAP_R=original.PLANAR_START_SCALE,original.CAP_R
LARC,W,ACTIVE_END=original.LARC,original.W,original.ACTIVE_END
PERIMETER,R0,AEND,ZARC,ZTOP=original.PERIMETER,original.R0,original.AEND,original.ZARC,original.ZTOP
cap_points,cap_height_jet=original.cap_points,original.cap_height_jet
profile,material_normal_angle,smooth=original.profile,original.material_normal_angle,original.smooth
reference_metric=original.pooled_reference_metric

# On each native box-polynomial panel the clock speed is quadratic.  The
# three-point Gauss rule is exact in real arithmetic for its square, including
# on the final partial panel.  No mesh density enters the frozen clock.
_BREAKS=FLAT+np.sort(np.array([shift+edge for shift in
        (0.,original.CLOCK_UP,original.CLOCK_TIME-original.CLOCK_DOWN,
         original.CLOCK_TIME) for edge in (0.,original.CLOCK_BOX)]))
_RULE=np.array([-math.sqrt(.6),0.,math.sqrt(.6)])
_WEIGHTS=np.array([5./9,8./9,5./9])

def _speed_square_integral(w):
    w=np.asarray(w,float)
    total=np.zeros_like(w)
    for a,b in zip(_BREAKS[:-1],_BREAKS[1:]):
        width=np.clip(w-a,0.,b-a)
        sites=a+width[...,None]*((1.+_RULE)/2.)
        speeds=original.round_clock(sites)[1]
        total+=width*np.sum(_WEIGHTS*speeds**2,axis=-1)/2.
    return total

_MU=float(_speed_square_integral(H))

def _adjustment(w):
    lam,v,accel=original.round_clock(w)
    free=(w>FLAT)&(w<H)
    delta=np.where(free,.6*(_speed_square_integral(w)-_MU*lam),0.)
    return delta,np.where(free,.6*v*(v-_MU),0.),np.where(free,.6*accel*(2*v-_MU),0.)

def _angle(q,lam,off,delta):
    f=R0-off
    lo=np.zeros_like(q)
    hi=np.full_like(q,2*math.pi)
    u=q.copy()
    for _ in range(64):
        _,_,h,_,rho,_,arc=original._ellipse_data(u)
        primitive=2*ellipeinc(u,.75)-R0*u
        residual=(1-lam)*arc+(lam*R0-off)*u+delta*primitive-f*q
        derivative=(1-lam)*rho+lam*R0-off+delta*(h-R0)
        lo=np.where(residual<0,u,lo)
        hi=np.where(residual>=0,u,hi)
        trial=u-residual/derivative
        interior=(trial>lo)&(trial<hi)
        u=np.where(residual==0,u,np.where(interior,trial,(lo+hi)/2))
    return np.where(q==0,0.,u)

def _neck_jet(q,w):
    lam,v,accel=original.round_clock(w)
    off,op,opp=original.base._neck(w)
    d,dp,dpp=_adjustment(w)
    f=R0-off
    u=_angle(q,lam,off,d)
    co,si,h,hp,rho,rhop,arc=original._ellipse_data(u)
    primitive=2*ellipeinc(u,.75)-R0*u
    k=(1-lam)*h+lam*R0-off
    ku=(1-lam)*hp
    kw=v*(R0-h)-op
    kuw=-v*hp
    kww=accel*(R0-h)-opp
    kuww=-accel*hp
    physical_radius=(1-lam)*rho+lam*R0-off
    radius_u=(1-lam)*rhop
    radius_w=v*(R0-rho)-op
    denominator=physical_radius+d*(h-R0)
    den_u=radius_u+d*hp
    den_w=radius_w+dp*(h-R0)
    clock_w=v*(R0*u-arc)-op*u+dp*primitive
    clock_ww=accel*(R0*u-arc)-opp*u+dpp*primitive
    uq=f/denominator
    uw=(-op*q-clock_w)/denominator
    uqq=-den_u*uq**2/denominator
    uqw=(-op-(den_w+den_u*uw)*uq)/denominator
    uww=(-opp*q-clock_ww-2*den_w*uw-den_u*uw**2)/denominator

    zero=np.zeros_like(q)
    n=np.stack((co,si,zero),axis=-1)
    tangent=np.stack((-si,co,zero),axis=-1)
    vertical=np.stack((zero,zero,np.ones_like(q)),axis=-1)
    def mul(scalar,vec):
        return scalar[...,None]*vec
    Y=mul(k,n)+mul(ku,tangent)+mul(w,vertical)
    Yu=mul(physical_radius,tangent)
    Yw=mul(kw,n)+mul(kuw,tangent)+vertical
    Yuu=mul(radius_u,tangent)-mul(physical_radius,n)
    Yuw=mul(radius_w,tangent)
    Yww=mul(kww,n)+mul(kuww,tangent)
    return (Y,mul(uq,Yu),Yw+mul(uw,Yu),
            mul(uq*uq,Yuu)+mul(uqq,Yu),
            mul(uq,Yuw)+mul(uq*uw,Yuu)+mul(uqw,Yu),
            Yww+mul(2*uw,Yuw)+mul(uw*uw,Yuu)+mul(uww,Yu))

def seed_jet(q,w):
    """F,Fq,Fw,Fqq,Fqw,Fww on the same upper-annulus material."""
    q,w=np.broadcast_arrays(np.mod(np.asarray(q,float),2*math.pi),np.asarray(w,float))
    shape=q.shape
    q,w=q.ravel(),w.ravel()
    answer=[np.empty((q.size,3)) for _ in range(6)]
    for mask,operation in ((w<H,_neck_jet),(w>=H,original._round_jet)):
        if np.any(mask):
            for dest,val in zip(answer,operation(q[mask],w[mask])):
                dest[mask]=val
    return tuple(val.reshape(shape+(3,)) for val in answer)

CONSTANTS=dict(original.CONSTANTS,material_angle_response=.6,clock_speed_second_moment=_MU)
