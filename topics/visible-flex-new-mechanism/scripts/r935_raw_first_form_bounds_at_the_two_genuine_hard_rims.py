"""Directed raw-coordinate all-angle first forms, with the true R937 hard inlet and folded rim."""
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,interval,wave
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import drift,smooth,one
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import theta_turn
from r937_directed_two_open_collars_and_frozen_target import window,meridian
from r935_analytic_hard_Hermite_data_on_the_R937_core import A,L,W
from r935_directed_area_on_the_shared_r937_core import JUNCTION
from r935_directed_ninety_six_angular_speeds_and_reference_quadrature import (
    Box,box,vector,trig_small,length,radial_jet,up,down)

ZERO=interval(0);ONE=interval(1);D0=Q(33,40);PORT=Q(1,400)
# This is a published, absolute fraction of the core material coordinate on either side.
EDGE=Q(1,2**30)


@lru_cache(maxsize=3)
def angles(n):
    rows=[[],[],[],[]]
    for j in range(n):
        p,q=Q(j,n),Q(j+1,n)
        l,r=theta_turn(p,Q(1,80)).lo,theta_turn(q,Q(1,80)).hi
        c,s=wave(p,q,1);c2,_=wave(l,r,2);c3,s3=wave(l,r,3)
        shift=(I(l,r)-I(p,q))*2*PI
        left=(theta_turn(p,Q(1,80))-p)*2*PI;right=(theta_turn(q,Q(1,80))-q)*2*PI
        slack=PI/(8*n)
        dt=I(max(-Q(1,25),shift.lo,min(left.lo,right.lo)-slack.hi),
             min(Q(1,25),shift.hi,max(left.hi,right.hi)+slack.hi))
        v=ONE/(ONE+(-Q(3,2)*c2-2*(c3+s3))/(80*D0))
        for dest,z in zip(rows,(c,s,dt,v),strict=True):dest.append(z)
    return tuple(vector(row) for row in rows)


def maxnorm(v):
    return Q(float(np.max(length(v).h)))


def bounded_vec(x,n):
    return np.broadcast_to(x.l,(n,)),np.broadcast_to(x.h,(n,))


def enclose(a,b,n,strip=False):
    t=radial_jet(a,b);scale=W*L
    if a<JUNCTION<b:raise ValueError('physical seam inside a single cell')
    if a>=JUNCTION:
        rho,oldh,w=meridian(t);h=Q(47,40)+window((w-A)/A)*(oldh-Q(47,40))
        r=box(rho.d[0]);p=box(rho.d[1]*scale);z=box(h.d[1]*scale)
        # Full-height bend. Its restriction to horizontal vectors is an isometry.
        e=p.sq()+z.sq()+2*p*z*box(I(-PORT,PORT))
        f=r*z*box(I(-PORT,PORT));g=r.sq()
    else:
        u=t/Q(4,5);f0,_=drift((u-Q(1,20))/Q(19,20));rr=smooth((u-Q(15,100))/Q(65,100))
        cp,sp,d0,sv=angles(n);reg=box(rr.d[0]);se,ce=trig_small((1-reg)*d0)
        cs=cp*ce-sp*se;sn=sp*ce+cp*se;theta_p=(1-reg)*sv+reg
        theta_t=-box(rr.d[1])*d0
        c2=cs.sq()-sn.sq();s2=2*sn*cs;c3=c2*cs-s2*sn;s3=c2*sn+s2*cs
        h=c2/2+(c3+s3)/4;dh=-s2+3*(c3-s3)/4;hk=-3*c2/2-2*(c3+s3)
        F=box(f0.d[0]);f1=box(f0.d[1]);f2=box(f0.d[3])
        form=box(Q(1,10))-box(Q(11,20))*cs-h/80;form_p=box(Q(11,20))*sn-dh/80
        q=f1*form;qt=f2*form;qp=f1*form_p
        R=box(Q(21,200));ll=(1+q.sq()).sqrt();k=R/(ll*ll*ll)
        rad=box(Q(18,25))+F/10+(1-F)*hk/80+R/ll
        vv=[-k*q*qp,rad,-k*qp];v=[theta_p*z for z in vv]
        u=[x+theta_t*z for x,z in zip([q*(1-k*qt),qp,1-k*qt],vv,strict=True)]
        if t.d[0].hi<=Q(12,100):
            v[1]=box(D0)+theta_p*(F*(box(Q(1,10))-hk/80)+R*(1/ll-1))
        early=t.d[0].lo<Q(1,25)+W*2*A
        if early:
            if t.d[0].hi>Q(1,25)+W*2*A:raise ValueError('uncut inlet transition')
            D=[F*form+R*(1/ll-1),F*form_p,-R*q/ll]
            du=[u[0],u[1],u[2]-1]
            dv=[v[0],theta_p*(F*(box(Q(1,10))-hk/80)+R*(1/ll-1)),v[2]]
            if strip:return maxnorm(D),maxnorm(du)*scale,maxnorm(dv)
            g0=window(((t-Q(1,25))/W-A)/A)
            chi=box(g0.d[0]);ct=box(g0.d[1])
            u=[x+chi*y+ct*z for x,y,z in zip((0,0,1),du,D,strict=True)]
            v=[x+chi*z for x,z in zip((0,box(D0),0),dv,strict=True)]
        u=[z*scale for z in u]
        e=sum((z.sq() for z in u),box(0));g=sum((z.sq() for z in v),box(0))
        f=sum((z*w for z,w in zip(u,v,strict=True)),box(0))
        hgt=box(Q(13,50))+box(t.d[0])-R*q/ll
        if not early and np.max(hgt.h)>=down(.45):
            d=Q(1,400) if np.min(hgt.l)>up(.85) else Q(35,1000)
            # |v^T(Dpsi^TDpsi-I)w| <= d |v| |w|.
            le=length(u);lg=length(v);f=f+box(I(-d,d))*le*lg
            fac=box(I(1-d,1+d));e=e*fac;g=g*fac
    ee=bounded_vec(e,n)[1];ff=bounded_vec(f,n);gg=bounded_vec(g,n)[1]
    return np.column_stack((ee,ff[0],ff[1],gg))


def endpoints(n):
    s=2*EDGE
    dp,dy,dv=enclose(Q(0),s,n,True)
    c=L/A
    by=140*c**4*dp+35*c**4*s*dy;bt=35*c**4*dv
    v=W*L
    ce=(2*v+by*s**3)*by;cf=D0*by+v*bt*s+by*bt*s**4;cg=(2*D0+bt*s**4)*bt
    lower=[ce*s+cf+1,cg+cf+1]
    t=radial_jet(1-s,1);rho,old,w=meridian(t)
    rr=rho.d[0];vel=-v*rho.d[1]
    if vel.lo<=0 or rr.lo<=0:raise ArithmeticError('returning meridian is not increasing away from the hard rim')
    z=old.d[0]-Q(47,40);sz=-v*old.d[1];c=39*L/A
    az=140*c**4*max(abs(z.lo),abs(z.hi))+35*c**4*s*max(abs(sz.lo),abs(sz.hi))
    # Three times k*vel.lo remains after bounding the nonflat E terms.
    kk=1+(2*vel.hi*PORT*az*s+az*az*s**4)/(3*vel.lo)
    kk+=rr.hi*PORT*az*interval(s/(6*vel.lo*rr.lo)).sqrt().hi
    return lower,kk,dict(inlet=[str(q) for q in (dp,dy,dv)],outer=[str(q) for q in (rr.lo,rr.hi,vel.lo,vel.hi,az)])
