#!/usr/bin/env python3
"""Complete moving clock, unequal cap levels and periodic embedding of the local reversed-axis centers."""
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import PchipInterpolator
from r742_tilted_disk_two_jets import J
from r808_balanced_two_caps_and_whole_graph import material
from r810_preloaded_central_and_full_sewing import profile_jets
import r813_signed_band_metric_and_material_frames as geo

B,T,L=material.B,material.T,material.L0
S=B+T
EZ=np.array([0.,0.,1.])
def smooth(x):return material.smooth(x)
def unit(x):return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1e-100)
def length(x):return np.linalg.norm(x,axis=-1)
def alpha(x):return material.alpha(np.asarray(x))[0]
def period_delta(x,P):return (x+P/2)%P-P/2

def moment(d,u,o):
    # Split both original shoulder end layers and the moving end layers exactly.
    u=np.asarray(u,float);q,w=material.rule(o)
    cuts=np.unique(np.r_[0.,S+.01,B+np.array(material.MC),B-d+np.array(material.MC)])
    cuts=cuts[(cuts>=0)&(cuts<=S+.01)];result=np.zeros(u.shape+(2,))
    for lo,hi in zip(cuts,cuts[1:]):
        h=np.clip(u-lo,0,hi-lo)/2;v=lo+h[...,None]*(1+q)
        ang=.09*alpha(v-B)+.91*alpha(v-B+d)
        result+=np.stack((h*(np.cos(ang)@w),h*(np.sin(ang)@w)),axis=-1)
    return result

@lru_cache(maxsize=12)
def inverse(o):
    ds=np.linspace(-.004,B,193);v=np.asarray([moment(d,S,o) for d in ds])
    return PchipInterpolator(v[::-1,0],ds[::-1]),PchipInterpolator(v[::-1,0],v[::-1,1])

@lru_cache(maxsize=12)
def marks(o):
    q=material.quarter(o)
    return np.array([material.arc(np.arccos(-.43/3),o),4*q-material.arc(np.arccos(-.43/3),o)])

def cap_paths(s,sg,o):
    # The last .0005 of the planar lip retires the material x derivative, with a .0001 constant-x tail.
    g,w=material.rule(o);h=.0005
    def components(z):
        (x,j),(a,k)=material.section(J(np.asarray(z),s=1.),o)
        return x,j,a,k
    x,j,_,_=components(s);dt=material.end(o)[1];x0=x.v+(dt-h)*j.v
    dc=.0004*(1-smooth((1+g)/2))@w/2
    xt=x0+j.v*dc
    z=float(s)
    for _ in range(5):
        X,I,_,_=components(z);z-=(X.v+dt*I.v-xt)/(X.s+dt*I.s)
    # Integrate the actual metric arclength including its mixed term and slanted material acceleration.
    def length_from(a,b,end):
        if b<=a:return 0.
        u=(a+b)/2+(b-a)*g/2
        ss=np.full_like(u,s);ds=np.zeros_like(u)
        if end:
            v=np.clip(u-(T-h),0.,h);ww=np.minimum(v,.0004)
            pp=(1-smooth((ww[:,None]*(1+g)/2)/.0004))@w
            target=x0+j.v*ww*pp/2
            for _ in range(5):
                X,I,_,_=components(ss);dv=dt-T+u
                ss-=(X.v+dv*I.v-target)/(X.s+dv*I.s)
            X,I,_,_=components(ss)
            ds=(j.v*(1-smooth(v/.0004))-I.v)/(X.s+(dt-T+u)*I.s)
        R=geo.full_jets(ss,sg*(B+u),o,True)
        return (b-a)/2*(length(R[:,1]*ds[:,None]+sg*R[:,2])@w)
    cuts=sorted(set([*material.MC,T-h,T-.0001]))
    return z,B+sum(length_from(a,b,a>=T-h-1e-14) for a,b in zip(cuts,cuts[1:]))

@lru_cache(maxsize=12)
def paths(o):
    return [[cap_paths(float(s),sg,o) for sg in (-1,1)] for s in marks(o)]

class Clock:
    def __init__(self,g,side):
        self.g=g;self.h=(1,-1)[side];self.s=marks(g.order)[side];self.paths=paths(g.order)[side]
        v=[geo.full_jets(np.array([z]),np.array([sg*S]),g.order,True,g)[0] for sg,(z,_) in zip((-1,1),self.paths)]
        self.cap=np.array(v);p=self.cap[:,0];self.D=unit(np.r_[p[1,:2]-p[0,:2],0.])
        J0=length(p[1,:2]-p[0,:2])/2;ell=np.array([a-S for _,a in self.paths]);inv,_=inverse(g.order)
        def shift(j):
            d=float(inv(j));lo=max(-.004,d-.003);hi=min(B,d+.003)
            return brentq(lambda x:moment(x,S,g.order)[0]-j,lo,hi,xtol=2e-14)
        def hdiff(delta):
            return moment(shift(J0+delta),S,g.order)[1]-moment(shift(J0-delta),S,g.order)[1]-(self.h*(p[0,2]-p[1,2])+ell[0]-ell[1])
        delta=brentq(hdiff,-.001,.001,xtol=2e-14)
        j=np.array([J0-delta,J0+delta]);self.dd=np.array([shift(a) for a in j]);self.center=p[0]+j[0]*self.D
        self.center[2]=p[0,2]+self.h*(moment(self.dd[0],S,g.order)[1]+ell[0])
        self.b=self.h*unit(np.cross(self.D,EZ))
    def angles(self,w):
        w=np.asarray(w,float);u=abs(w);id=(w>=0).astype(int);d=self.dd[id]
        A=.09*alpha(u-B)+.91*alpha(u-B+d)
        K=.09*material.alpha(u-B)[1]+.91*material.alpha(u-B+d)[1]
        return A,K
    def curve(self,w):
        w=np.asarray(w,float);m=np.zeros(w.shape+(2,))
        for sg,d in zip((-1,1),self.dd):
            ix=(w<0) if sg<0 else (w>=0)
            if np.any(ix):m[ix]=moment(d,abs(w[ix]),self.g.order)
        return self.center+np.sign(w)[...,None]*m[...,0,None]*self.D-self.h*m[...,1,None]*EZ
    def report(self):
        u=np.array([-self.paths[0][1],self.paths[1][1]])
        return {'material_half_lengths':abs(u),'clock_shifts':self.dd,'full_length_endpoint_distances':length(self.curve(u)-self.cap[:,0]),'cap_normals':geo.frame(self.cap)[3][...,2]}

def axis_window(s,center,P):
    return 1-smooth((abs(period_delta(s-center,P))-.030)/.36)

def time_mix(t):return smooth((t-.003)/.067)
def radial_seed(s,w,clocks,P):
    # At either marked port the plane normal of the complete cross-width center is fixed.
    val=np.zeros(np.broadcast_shapes(np.shape(s),np.shape(w)))
    for c in clocks:
        a,k=c.angles(w);val+=axis_window(s,c.s,P)*k
    return val
