#!/usr/bin/env python3
"""R1220: tall ellipse-waist sphere with unshortened protected waist distances.
The seed and the full three-coordinate solve use an angular-invariant target.
The initial seed is geometric input, not an isometry or a reach certificate.
The jets are analytic derivative formulas of the specified real field. Elliptic
inversion and 48-point edge quadrature are floating evaluations, not interval
certificates or exact derivatives of the finite quadrature/inversion program.
"""
from __future__ import annotations
import math
import numpy as np
from scipy.special import ellipe, ellipeinc
from numpy.polynomial.legendre import leggauss

A,B,R,EDGE,H=2.0,1.0,0.498,0.0001,1.255
FLAT=0.005
NECK=0.00002
PLANE_BLEND=0.05
PLANE_LENGTH=0.35
PLANAR_START_SCALE=0.0005
CAP_R=0.15
LARC=math.pi*R/2+EDGE
W=H+LARC+PLANE_LENGTH
ACTIVE_END=H+LARC+PLANE_BLEND
PERIMETER=4*A*float(ellipe(1-(B/A)**2))
R0=PERIMETER/(2*math.pi)
_GX,_GW=leggauss(48)

def smooth(x):
    v=np.clip(np.asarray(x,float),0.,1.)
    d=((np.asarray(x)>0)&(np.asarray(x)<1)).astype(float)
    return (v**3*(10-15*v+6*v*v),
            d*(30*v*v-60*v**3+30*v**4),
            d*(60*v-180*v*v+120*v**3))

def _angle(x):
    x=np.clip(np.asarray(x,float),0,LARC)
    def p(v): return 2.5*v**4-3*v**5+v**6
    v=x/EDGE; z=(LARC-x)/EDGE
    aa=np.where(x<EDGE,EDGE/R*p(v),
        np.where(x>LARC-EDGE,math.pi/2-EDGE/R*p(z),(x-EDGE/2)/R))
    left=smooth(v);right=smooth(z)
    ap=np.where(x<EDGE,left[0]/R,
        np.where(x>LARC-EDGE,right[0]/R,1/R))
    app=np.where(x<EDGE,left[1]/(R*EDGE),
        np.where(x>LARC-EDGE,-right[1]/(R*EDGE),0.))
    return aa,ap,app

def _quad(lo,hi,trig):
    lo,hi=np.broadcast_arrays(lo,hi)
    t=(hi-lo)[...,None]*(_GX+1)/2+lo[...,None]
    return (hi-lo)/2*np.sum(_GW*trig(_angle(t)[0]),axis=-1)

def _arc(x):
    x=np.clip(np.asarray(x,float),0,LARC)
    t=np.minimum(x,EDGE)
    aa=_quad(np.zeros_like(x),t,np.sin)
    zz=_quad(np.zeros_like(x),t,np.cos)
    mid=np.clip(x-EDGE,0,LARC-2*EDGE)
    a0=EDGE/(2*R);a1=a0+mid/R
    aa+=R*(np.cos(a0)-np.cos(a1))
    zz+=R*(np.sin(a1)-np.sin(a0))
    end=np.maximum(x,LARC-EDGE)
    aa+=_quad(np.full_like(x,LARC-EDGE),end,np.sin)
    zz+=_quad(np.full_like(x,LARC-EDGE),end,np.cos)
    al,al1,_=_angle(x)
    return aa,zz,np.sin(al),np.cos(al),np.cos(al)*al1,-np.sin(al)*al1

AEND,ZARC=map(float,_arc(np.asarray(LARC))[:2])
ZTOP=H+ZARC

def material_normal_angle(q):
    """Closed ellipse arclength inverse, with its actual first two derivatives."""
    q=np.mod(np.asarray(q,float),2*math.pi)
    m=1-(B/A)**2
    target=q*PERIMETER/(2*math.pi)
    lo=np.zeros_like(q);hi=np.full_like(q,2*math.pi)
    beta=q.copy()
    for _ in range(64):
        value=A*(ellipeinc(beta-math.pi/2,m)+ellipe(m))-target
        lo=np.where(value<0,beta,lo);hi=np.where(value>=0,beta,hi)
        speed=np.sqrt(A*A*np.sin(beta)**2+B*B*np.cos(beta)**2)
        proposal=beta-value/speed
        # Exact fixed points are kept. Otherwise use a safeguarded full Newton step.
        beta=np.where(value==0,beta,
              np.where((proposal>lo)&(proposal<hi),proposal,(lo+hi)/2))
    normal=np.arctan2(A*np.sin(beta),B*np.cos(beta))
    u=q+np.arctan2(np.sin(normal-q),np.cos(normal-q))
    h=np.sqrt(A*A*np.cos(u)**2+B*B*np.sin(u)**2)
    hp=(B*B-A*A)*np.sin(u)*np.cos(u)/h
    rho=A*A*B*B/h**3
    rhop=-3*rho*hp/h
    up=R0/rho
    upp=-R0*R0*rhop/rho**3
    return u,up,upp

def _neck(w):
    v=(np.asarray(w)-FLAT)/(H-FLAT)
    mask=((v>0)&(v<1)).astype(float)
    x=np.clip(v,0,1)
    b=64*(x**3-3*x**4+3*x**5-x**6)
    bp=64*(3*x*x-12*x**3+15*x**4-6*x**5)/(H-FLAT)
    bpp=64*(6*x-36*x*x+60*x**3-30*x**4)/(H-FLAT)**2
    return -NECK*b*mask,-NECK*bp*mask,-NECK*bpp*mask

def profile(w):
    """Support offset and vertical coordinate on the entire nonplanar half."""
    w=np.asarray(w,float)
    av,zv,a1,z1,a2,z2=_arc(np.clip(w-H,0,LARC))
    ne,ne1,ne2=_neck(w)
    a=np.where(w<=H,ne,av)
    z=np.where(w<=H,w,H+zv)
    ap=np.where(w<=H,ne1,a1);zp=np.where(w<=H,1.,z1)
    app=np.where(w<=H,ne2,a2);zpp=np.where(w<=H,0.,z2)
    return a,z,ap,zp,app,zpp

def _planar_profile(v):
    """Support h = blend * hin + offset and its two true v derivatives."""
    v=np.asarray(v,float)
    sm,sm1,sm2=smooth(v/PLANE_BLEND)
    sm1=sm1/PLANE_BLEND
    sm2=sm2/PLANE_BLEND**2
    # Saturate the incoming normal shift before reaching the least radius
    # of curvature of the inner parallel ellipse. Both join jets agree.
    t=np.tanh(v/PLANAR_START_SCALE)
    j=PLANAR_START_SCALE*t
    j1=1.-t*t
    j2=-2.*t*j1/PLANAR_START_SCALE
    r=.5-v
    aa=1.-sm
    offset=sm*r-aa*j
    offset1=sm1*(r+j)-sm-aa*j1
    offset2=sm2*(r+j)+2.*sm1*(j1-1.)-aa*j2
    return aa,-sm1,-sm2,offset,offset1,offset2

def reference_metric(w):
    """An angular-invariant starting design, before any metric freezing."""
    w=np.asarray(w,float)
    a,_,_,_,_,_=profile(w)
    v=np.maximum(0.,w-H-LARC)
    aa,aa1,_,offset,offset1,_=_planar_profile(v)
    mean_inner_support=R0-AEND
    f=aa*mean_inner_support+offset
    fp=aa1*mean_inner_support+offset1
    g=np.where(w<=H+LARC,(R0-a)**2,f*f)
    e=np.where(w<=H+LARC,1.,fp*fp)
    return e,g

def seed_jet(q,w):
    """F,Fq,Fw,Fqq,Fqw,Fww for the upper annulus, 0<=w<=W."""
    q,w=np.broadcast_arrays(np.asarray(q,float),np.asarray(w,float))
    q=np.mod(q,2*math.pi)
    uq,uq1,uq2=material_normal_angle(q)
    span=ACTIVE_END-H
    ss=smooth((w-H)/span)
    chi,chi1,chi2=ss[0],ss[1]/span,ss[2]/span**2
    gap=uq-q
    u=q+(1-chi)*gap
    u1=chi+(1-chi)*uq1
    u2=(1-chi)*uq2
    uw=-chi1*gap;uqw=chi1*(1-uq1);uww=-chi2*gap
    co,si=np.cos(u),np.sin(u)
    n=np.stack((co,si),axis=-1)
    tangent=np.stack((-si,co),axis=-1)
    h0=np.sqrt(A*A*co*co+B*B*si*si)
    hp=(B*B-A*A)*si*co/h0
    rho0=A*A*B*B/h0**3
    rhop=-3*rho0*hp/h0
    a,z,ap,zp,app,zpp=profile(w)
    planar=w>H+LARC
    v=np.maximum(0,w-H-LARC)
    aa,aa1,aa2,offset,offset1,offset2=_planar_profile(v)
    hin=h0-AEND;rin=rho0-AEND
    h=np.where(planar,offset+aa*hin,h0-a)
    hu=np.where(planar,aa*hp,hp)
    rho=np.where(planar,offset+aa*rin,rho0-a)
    rhou=np.where(planar,aa*rhop,rhop)
    hw=np.where(planar,offset1+aa1*hin,-ap)
    huw=np.where(planar,aa1*hp,0.)
    rhow=np.where(planar,offset1+aa1*rin,-ap)
    hww=np.where(planar,offset2+aa2*hin,-app)
    huww=np.where(planar,aa2*hp,0.)
    z=np.where(planar,ZTOP,z);zp=np.where(planar,0.,zp);zpp=np.where(planar,0.,zpp)
    xy=h[...,None]*n+hu[...,None]*tangent
    xu=rho[...,None]*tangent
    xw=hw[...,None]*n+huw[...,None]*tangent
    xuu=rhou[...,None]*tangent-rho[...,None]*n
    xuw=rhow[...,None]*tangent
    xww=hww[...,None]*n+huww[...,None]*tangent
    def xyz(x,zz):return np.concatenate((x,zz[...,None]),axis=-1)
    zero=np.zeros_like(w)
    f=xyz(xy,z);fu=xyz(xu,zero);fw=xyz(xw,zp)
    fuu=xyz(xuu,zero);fuw=xyz(xuw,zero);fww=xyz(xww,zpp)
    fq=fu*u1[...,None]
    d_w=fw+fu*uw[...,None]
    d_qq=fuu*(u1*u1)[...,None]+fu*u2[...,None]
    d_qw=(fuw*u1[...,None]+fuu*(u1*uw)[...,None]+fu*uqw[...,None])
    d_ww=(fww+2*fuw*uw[...,None]+fuu*(uw*uw)[...,None]+fu*uww[...,None])
    return f,fq,d_w,d_qq,d_qw,d_ww

def _radial(r,p,radius,inner=0.):
    """r^p times a C2 cutoff, with radial derivatives through order two."""
    r=np.asarray(r,float)
    x=(r-inner)/(radius-inner)
    sm=smooth(x)
    c=1-sm[0];c1=-sm[1]/(radius-inner);c2=-sm[2]/(radius-inner)**2
    if p==0:
        return c,c1,c2
    rp=np.power(r,p)
    first=p*np.power(r,p-1)
    second=p*(p-1)*np.power(r,p-2)
    return rp*c,first*c+rp*c1,second*c+2*first*c1+rp*c2

def _radial_xy(dx,dy,p,radius,inner=0.):
    r=np.hypot(dx,dy)
    f,f1,f2=_radial(r,p,radius,inner)
    ir=np.divide(1.,r,out=np.zeros_like(r),where=r>0)
    nx,ny=dx*ir,dy*ir
    a=f1*ir;b=f2-a
    return f,f1*nx,f1*ny,a+b*nx*nx,b*nx*ny,a+b*ny*ny

def cap_height_jet(x,y):
    """One tiny genuine nonaxisymmetric C2 graph with four distinct isolated markers."""
    x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float))
    c,cx,cy,cxx,cxy,cyy=_radial_xy(x,y,0.,.12,.08)
    scale=.001
    h=scale*x*y*c
    hx=scale*(y*c+x*y*cx);hy=scale*(x*c+x*y*cy)
    hxx=scale*(2*y*cx+x*y*cxx)
    hxy=scale*(c+y*cy+x*cx+x*y*cxy)
    hyy=scale*(2*x*cy+x*y*cyy)
    for (px,py),alpha in zip(((0.,0.),(.04,0.),(0.,.04),(.04,.04)),(.2,.35,.5,.65)):
        vals=_radial_xy(x-px,y-py,2+alpha,.006)
        h+=.001*vals[0];hx+=.001*vals[1];hy+=.001*vals[2]
        hxx+=.001*vals[3];hxy+=.001*vals[4];hyy+=.001*vals[5]
    return h,hx,hy,hxx,hxy,hyy

def cap_points(x,y,upper=True,phase=0.):
    x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float))
    h=cap_height_jet(x,y)[0] if upper else np.zeros_like(x)
    co,si=np.cos(phase),np.sin(phase)
    return np.stack((co*x-si*y,si*x+co*y,(ZTOP+h) if upper else -ZTOP+0*x),axis=-1)

CONSTANTS={
 "ellipse_axes":[A,B],"fillet_radius":R,"fillet_easing_width":EDGE,
 "waist_half_height":H,"exact_flat_waist_half_height":FLAT,
 "neck_amplitude":NECK,"plane_blend_length":PLANE_BLEND,
 "plane_return_length":PLANE_LENGTH,"plane_incoming_scale":PLANAR_START_SCALE,
 "cap_radius":CAP_R,"protected_flat_disk_radius":.5-PLANE_BLEND,
 "arc_length":LARC,"annular_half_length":W,"correction_end":ACTIVE_END,
 "ellipse_perimeter":PERIMETER,"material_period":2*math.pi,
 "full_phase_interval":[0.,1.],"phase_clock":"pi*t/2",
 "material_chord_initial":4.,"material_chord_terminal":2.,
 "delta_mat_lower_bound":1.,
 "claimed_reach_certificate":False,
 "claimed_whole_metric_certificate":False,
}
