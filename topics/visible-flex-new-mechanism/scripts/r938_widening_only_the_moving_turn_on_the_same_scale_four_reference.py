"""Widen only the moving turned-back profile; the original binary reference remains the identical operand."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import CubicHermiteSpline
import r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere as original
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import (
    LEFT,START,END,smooth,initial,reference_frame,coordinates,constant,compose,prod,sine,cosine)
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import RAD,MAXANGLE,MUMIN,S,IS,profile
from fractions import Fraction as Q
from r938_the_two_quarter_witnesses_and_initial_mild_curvature import at
from math import pi
from copy import deepcopy
def criterion(kind, donor_results):
    r=deepcopy(donor_results)
    r['inherited_from_run']=46499498762
    r['new_comparisons']=['mild_below_one_hundredth']
    if kind=='wide':
        quarter=profile(.30,pi/2,1.)[1];c,j=[at(p,Q(7,32)) for p in quarter]
        r['new_comparisons'] += ['wide_quarter_horizontal','wide_quarter_vertical']
        r['wide_material_quarter']=[str(c),str(j)]
        r['comparisons']['wide_quarter_horizontal']=c>Q(199,1000)
        r['comparisons']['wide_quarter_vertical']=0<=j<Q(8,100)
    r['comparisons']['mild_below_one_hundredth']=Q(r['mild_curvature_upper'])<Q(1,100)
    return r
def shoulder_angle(u,kind):
    if kind=='old':return original.shoulder_angle(u)
    RADIUS=11/40;EPS=1/20;RIGHT=LEFT+np.pi*RADIUS+EPS
    a=(u-LEFT)/EPS;b=(u-RIGHT+EPS)/EPS
    f=np.where(u<=LEFT,0.,np.where(u>=RIGHT,np.pi,EPS*(IS(a)-IS(b))/RADIUS))
    return f,(S(a)-S(b))/RADIUS,(smooth(a)[1]-smooth(b)[1])/(EPS*RADIUS)

def directions(u,t,kind):
    (_,vx,ax),(_,vz,az)=initial(u)
    speed=np.hypot(vx,vz);vs=(vx*ax+vz*az)/speed
    if t<=.12:
        f=1.-S(t/.12);ang=f*np.arctan2(-vz,vx);da=f*(vz*ax-vx*az)/speed**2
    else:
        f=S((t-.12)/.88);al,ap,_=shoulder_angle(u,kind);ang=f*al;da=f*ap
    cs,sn=np.cos(ang),np.sin(ang)
    v=np.stack((speed*cs-vx,-speed*sn-vz),axis=-1)
    d=np.stack((vs*cs-speed*sn*da-ax,-vs*sn-speed*cs*da-az),axis=-1)
    return v,d

@lru_cache(maxsize=96)
def delta_primitive(t,kind):
    if kind=='old':return original.delta_primitive(t)
    RADIUS=11/40;EPS=1/20;RIGHT=LEFT+np.pi*RADIUS+EPS
    lo=min(LEFT,START);hi=max(END,RIGHT)
    _,old=profile(RAD,MAXANGLE,MUMIN)
    knots=np.unique(np.r_[lo,hi,START+old[0].x,
        np.linspace(LEFT,LEFT+EPS,17),np.linspace(LEFT+EPS,RIGHT-EPS,97),np.linspace(RIGHT-EPS,RIGHT,17)])
    v,d=directions(knots,t,kind)
    A=CubicHermiteSpline(knots,v,d,axis=0).antiderivative()
    return A,lo,hi

def world(F,t,kind,coords=None):
    if kind=='old':return original.world(F,t,coords)
    if not t:return F.copy()
    U,H,_=coordinates(F) if coords is None else coords
    u=U[...,0];A,lo,hi=delta_primitive(float(t),kind);w=np.clip(u,lo,hi);post=directions(np.asarray(hi+1.),t,kind)[0]
    G=A(w)-A(lo)+np.maximum(u-hi,0.)[...,None]*post
    V=np.where((u<lo)[...,None],0.,np.where((u>hi)[...,None],post,A(w,1)))
    D=A(w,2)*((u>lo)&(u<hi))[...,None]
    center=[compose(U,g+G[...,i],d+V[...,i],dd+D[...,i]) for i,(g,d,dd) in enumerate(initial(u))]
    if t<=.12:f=1-S(t/.12);v,d,dd=reference_frame(u)
    else:f=S((t-.12)/.88);v,d,dd=shoulder_angle(u,kind)
    sig=compose(U,f*v,f*d,f*dd)
    return np.stack((center[0]+prod(H,sine(sig)),F[...,1],center[1]+prod(H,cosine(sig))),axis=-1)
