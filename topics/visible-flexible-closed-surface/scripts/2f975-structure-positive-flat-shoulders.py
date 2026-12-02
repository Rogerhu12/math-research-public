"""Prove EG-G'^2/4>0 on the entire pair of native flat shoulders of a real free waist."""
import argparse
from fractions import Fraction as Q
import importlib
import json
import math
from pathlib import Path
import numpy as np

R=importlib.import_module('3f95_short_waist_correlated_radial')
T,S,I=R.T,R.S,R.I


def isum(v):
    n=v.l.size
    err=S.D.up(np.sum(np.maximum(abs(v.l),abs(v.h)))*(4*n*2.**-52)+1e-290)
    return I(S.D.down(np.sum(v.l)-err),S.D.up(np.sum(v.h)+err))


def add_native(c,z):
    a=np.zeros_like(c.l);b=a.copy()
    a[3,2]=z.l;b[3,2]=z.h
    return c+I(a,b)


def subtract_radial(c,m):
    a=(c[1,0]+c[m+1,1])/2
    x=np.zeros_like(c.l);y=x.copy()
    x[1,0]=x[m+1,1]=a.l;y[1,0]=y[m+1,1]=a.h
    return c-I(x,y),a


def divided(ctrl,w,scale):
    # Quintic Bernstein(5,i)(scale*w) divided by w^3, i>=3.
    t=scale*w
    def power(x,k):return S.powi(x,k)
    a=I(0);ap=I(0)
    for i in (3,4,5):
        p=i-3;q=5-i;c=math.comb(5,i)*power(scale,3)
        h=c*power(t,p)*power(1-t,q);hp=I(0)
        if p:hp+=c*scale*p*power(t,p-1)*power(1-t,q)
        if q:hp-=c*scale*q*power(t,p)*power(1-t,q-1)
        a+=h*ctrl[i];ap+=hp*ctrl[i]
    return a,3*a+w*ap


def bounds(co,up,l,h,kind):
    m=len(co.ks);w=T.box(l,h);sc=T.rat(Q(1,10))/co.arc.L
    sign=1 if up else -1
    r=T.rat(Q(51,50))+T.rat(Q(1,10))*w;sw=T.rat(Q(1,10))
    wt=np.r_[1.,np.full(2*m,.5)][:,None]
    ku=np.r_[0.,co.ks,co.ks][:,None]
    amp=sign*T.rat(S.eps)
    if kind=='rim':
        t=co.n*sc*w
        if t.h>1:raise ValueError('factorization crossed the first polynomial span')
        ctrl=co.bez[-1 if up else 0][0][0]
        if up:ctrl=ctrl[::-1]
        raw,vraw=divided(ctrl,w,co.n*sc)
        width=Q(1,10);val=S.p*S.R/3;der=3*S.p;d2=Q(96,5)*S.p/S.R
        ctr=[T.rat(q) for q in [0,0,0,val-2*width*der/5+width**2*d2/20,val-width*der/5,val]]
        z,zv=divided(ctr,w,I(1))
        raw=add_native(raw,amp*z);vraw=add_native(vraw,amp*zv)
    else:
        q=sc*w
        if up:q=1-q
        raw,first,_=co.cell(q)
        vraw=first*((-1 if up else 1)*sc)
        b=S.flat(w)
        raw=add_native(raw,amp*b[9]);vraw=add_native(vraw,amp*b[10])
    a,ax=subtract_radial(raw,m);b,bx=subtract_radial(vraw,m)
    p=isum(I(wt)*b.square());t=isum(I(wt*ku**2)*a.square());c=isum(I(wt*ku**2)*a*b)
    if kind=='rim':
        radius=r+w*w*w*ax;vel=sw+w*w*bx
        det=radius.square()*p+w.square()*vel.square()*t-2*w*radius*vel*c+S.powi(w,6)*(p*t-c.square())
        g=radius.square()+S.powi(w,6)*t;e=vel.square()+S.powi(w,4)*p
    else:
        radius=r+ax;vel=sw+bx
        det=radius.square()*p+vel.square()*t-2*radius*vel*c+p*t-c.square()
        g=radius.square()+t;e=vel.square()+p
    return det/(e*g)


def main():
    p=argparse.ArgumentParser();p.add_argument('field',type=Path)
    p.add_argument('--arc',type=int,default=8192);o=p.parse_args()
    co=T.Coeff(o.field,o.arc)
    rim=Q(1,128)
    for up in (False,True):
        completed=Q(0);worst={'rim':1e100,'other':1e100};upper={'rim':0.,'other':0.};count=0
        todo=[(Q(i,128),Q(i+1,128),0) for i in range(128)]
        while todo:
            a,b,dep=todo.pop();kind='rim' if b<=rim else 'other'
            val=bounds(co,up,a,b,kind)
            if val.l<=0:
                if dep>=16:raise ArithmeticError(('unresolved positivity',up,str(a),str(b),kind,float(val.l),float(val.h)))
                m=(a+b)/2;todo.extend([(a,m,dep+1),(m,b,dep+1)]);continue
            count+=1;completed+=b-a;worst[kind]=min(worst[kind],float(val.l));upper[kind]=max(upper[kind],float(val.h))
        if completed!=1:raise ValueError('incomplete full shoulder')
        end=bounds(co,up,Q(1),Q(1),'other')
        print(json.dumps(dict(field=co.sha,upper_sheet=up,arc=o.arc,complete_mass=str(completed),cells=count,
              rim=[0,str(rim)],rim_W_div_w4=[worst['rim'],upper['rim']],remaining_W=[worst['other'],upper['other']],
              W_end=[float(end.l),float(end.h)]),allow_nan=False),flush=True)


if __name__=='__main__':main()
