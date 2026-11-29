#!/usr/bin/env python3
"""Full spatial form modes, central pose, physical two-sided cap shooting and simultaneous nonlinear objective."""
import numpy as np
from scipy.interpolate import BSpline
from r838_moving_clock_and_material_axis import Clock,length,unit,B,S,marks
from r838_actual_prebent_cap_cauchy_collars import Collar
from r838_slanted_six_endpoint_and_physical_field import Ray,Closed,cap_data
from r813_signed_gauss_weingarten_transfer import exp,mv,periodic_derivative
from r825_oriented_inside_outside_ball_constraints import sides,normal,chord_neighbours,R
from r808_whole_sphere_geometry_and_meshes import metric_values
from r808_balanced_two_caps_and_whole_graph import material
import r813_signed_band_metric_and_material_frames as geo

def scale(x,f=1.):
    a=np.ravel(x);return f*a/np.sqrt(max(1,len(a)))
def peak(x):
    a=np.asarray(x);return float(np.max(abs(a))) if a.size else 0.
def norms(x):return float(np.max(length(x)))
def cheb_basis(w,n):return np.polynomial.chebyshev.chebvander(w,n-1)

class Space:
    def __init__(self,t,f,n):
        self.f=f;self.n=n;self.t=t;A=2*np.pi*t.s[:,None]*np.arange(1,f+1)/t.P
        self.a=np.column_stack((np.ones(len(A)),np.cos(A),np.sin(A),*t.focus))*t.active[:,None]
        self.na=self.a.shape[1];self.width=self.na*(6+3*n)
        self.rad=cheb_basis(np.clip(t.w/geo.R,-1,1),n)
        # A fixed narrow end taper keeps the true two boundary curvatures free from numerical control there.
        self.rad*=material.smooth((geo.R-abs(t.w))/.012)[:,None]
    def unpack(self,x):
        c=x.reshape(self.na,6+3*self.n);anchor=self.a@c[:,:6];y=(self.a@c[:,6:]).reshape(len(self.t.s),self.n,3)
        d=np.einsum('snc,wn->swc',y,self.rad)
        return anchor,d
    def prolong(self,old,word):
        if old is None or word is None:return np.zeros(self.width)
        v=np.zeros((self.na,6+3*self.n));z=word.reshape(old.na,6+3*old.n)
        pairs=[(0,0),*[(1+i,1+i) for i in range(old.f)],*[(1+self.f+i,1+old.f+i) for i in range(old.f)],
            (self.na-2,old.na-2),(self.na-1,old.na-1)]
        for a,b in pairs:v[a,:6]=z[b,:6];v[a,6:6+3*old.n]=z[b,6:]
        return v.ravel()

class Problem:
    def __init__(self,t,space,g,clocks):
        self.t=t;self.g=g;self.space=space;self.clocks=clocks
        self.G,self.base,self.p,self.R=t.prepare(g,clocks)
        if not g.phase:self.G=t.F.copy();self.base=t.I.copy();self.p=t.F[:,t.mid,0].copy();self.R=np.broadcast_to(np.eye(3),(len(t.s),3,3)).copy()
        self.rays=[Ray(t,j,sg) for j in (0,1) for sg in (-1,1)]
        self.ck=cap_data(t,g)
        for collar in self.ck:
            ns=len(collar.values)
            if not ns:continue
            ii=np.array([np.argmin(abs(t.s-v)) for v in collar.s]);jj=np.array([np.argmin(abs(t.w-v)) for v in collar.w[:ns]])
            a=t.a[ii[:,None],jj];b=t.b[ii[:,None],jj];c=t.c[ii[:,None],jj]
            h=geo.ortho(collar.values.transpose(1,0,2),a,b,c)
            m=material.smooth((.026-abs(collar.s-np.mean(collar.s)))/.005)
            self.base[ii[:,None],jj]+=m[:,None,None]*(h-self.base[ii[:,None],jj])
        if not g.phase:self.base=t.I.copy()
        self.si=np.unique(np.r_[np.arange(0,len(t.s),4),[r.i for r in self.rays]])
        self.wi=np.unique(np.r_[np.arange(0,len(t.w),4),t.mid,0,len(t.w)-1])
        self.si=self.si.astype(int);self.wi=self.wi.astype(int)
        ix,iz=material.cap_samples(0,t.o);self.caps=np.concatenate([g.field('cap-'+sg,ix[::9],iz[::9]) for sg in ('+','-')])
        self.cw=np.r_[np.full(len(self.caps)//2,S),np.full(len(self.caps)//2,-S)]
        self.sub=(self.si[:,None],self.wi)
    def eval(self,x):
        t=self.t;an,delta=self.space.unpack(x);p=self.p+an[:,:3];rot=exp(an[:,3:])@self.R
        if not self.g.phase:p=self.p;rot=self.R;delta=delta*0
        z=t.shoot(self.base+delta,p,rot,self.G);rr=[r.trace(z,p,rot,self.g) for r in self.rays]
        cc=[c.comparisons(t,z['cov']) for c in self.ck];return z,rr,cc
    def actual_sub(self,field):
        t=self.t;s=t.S[self.sub].ravel();w=t.W[self.sub].ravel()
        G=self.G[self.sub].reshape(-1,6,3).copy()
        if not self.g.phase:return t.F[self.sub].reshape(-1,6,3)
        ix=np.flatnonzero(abs(w)<geo.R)
        if len(ix):G[ix]+=field.delta(s[ix],w[ix])
        return G
    def cost(self,x):
        t=self.t;z,rays,ck=self.eval(x);surf=Closed(self.g,t,z,self.G)
        # Numerical sewing and all reach costs are on the one actual spatial field.
        F=self.actual_sub(surf);ref=t.F[self.sub].reshape(-1,6,3);gr,k,area,ok,h=metric_values(F,ref)
        P=np.concatenate((F,self.caps));N=normal(P);N[len(F):len(F)+len(self.caps)//2]*=-1
        ball,_=sides(P[:,0],N);arc,_,_=chord_neighbours(P[:,0],np.r_[t.W[self.sub].ravel(),self.cw],True)
        I=z['II'];l,m,n=np.moveaxis(I,-1,0);a=(l+n)/2;d=np.hypot((l-n)/2,m)
        sign=np.sign(t.I[...,0]+t.I[...,2]);wrong=np.where(t.K>0,np.maximum(0,-sign*a),0.)
        c=[scale(h,3),scale(np.maximum(0,k-1/R),.05),scale(z['gauss'],.34),scale(wrong,.25),
            scale(np.maximum(0,abs(a)+d-1/R),.10),scale(z['angular_R'],.23),scale(z['angular_p'],.8),
            scale(z['period_R'],.36),scale(z['period_p'],.6),scale(z['edges'][:,:,:1],6),
            scale(z['edges'][:,:,1:3],2.8),scale(z['edges'][:,:,3:],.26),
            scale(arc,4),scale(x,.0008),scale(np.maximum(0,.96-area),.35)]
        c.extend(scale(np.maximum(0,q),3.5) for q in ball);c.extend(scale(v,.35) for v in ck)
        for r in rays:
            e=r['signed_six_spatial_jet_vectors'];c.extend((scale(e[0],2.5),scale(e[1:3],.8),scale(e[3:],.15),
                scale(max(0,r['endpoint_turn_lower_deficit']),3.)))
        return np.concatenate(c)
    def fit(self,guess,rounds,dirs,rng):
        x=guess.copy();r=self.cost(x);hist=[];direction=None
        if not self.g.phase:return x,[[0,float(r@r),0.,0]]
        for k in range(rounds):
            # Random global directions across all modes alternate with localized central and radial form directions.
            dd=rng.normal(size=(len(x),dirs));a=dd.reshape(self.space.na,6+3*self.space.n,dirs)
            for j in range(dirs):
                if j%3==0:a[:,6:,j]=0.
                elif j%3==1:a[:,:6,j]=0.;a[:,:,j]*=np.array([1 if i%3==k%3 or i>=self.space.na-2 else .12 for i in range(self.space.na)])[:,None]
            if direction is not None:dd[:,0]=direction
            D=np.linalg.qr(dd,mode='reduced')[0];eps=2e-5
            J=np.column_stack([(self.cost(x+eps*v)-r)/eps for v in D.T])
            H=J.T@J;reg=.00015+.0005*np.trace(H)/max(1,len(H))
            d=-D@np.linalg.solve(H+reg*np.eye(len(H)),J.T@r);d/=max(1.,np.linalg.norm(d)/1.6)
            base=float(r@r);best=base;step=0.
            for a in (1.,.5,.25,.1):
                nr=self.cost(x+a*d);val=float(nr@nr)
                if val<best:best=val;step=a;pick=nr
            if step:x+=step*d;r=pick;direction=d/max(np.linalg.norm(d),1e-80)
            hist.append([k,base,best,step])
        return x,hist
