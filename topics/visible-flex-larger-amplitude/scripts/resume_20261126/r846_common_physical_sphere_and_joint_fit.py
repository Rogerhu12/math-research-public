#!/usr/bin/env python3
"""Smooth physical atlas, exact paid plateau/lobes, original cap traces, nonlinear shooting and signed reach residuals."""
import numpy as np
from scipy.interpolate import CubicSpline
from r846_two_compressing_caps_and_closed_waist import bind_reference
bind_reference()
import r846_flat_plateau_and_true_material_sphere as material
from r742_tilted_disk_two_jets import J,unary
from r808_four_quarters_cauchy_full_metric import native
from r808_whole_sphere_geometry_and_meshes import metric_values
import r813_signed_band_metric_and_material_frames as geo
from r813_signed_gauss_weingarten_transfer import exp
from r813_c2_sewn_sphere_from_stress import Surface,weights
from r825_oriented_inside_outside_ball_constraints import sides,chord_neighbours,normal,R
from r846_signed_gauss_and_radius_control import Shape
def scale(x,f=1.):
    a=np.ravel(x)
    return f*a/np.sqrt(max(1,len(a)))

def maskjet(s,w,F,o):
    (qx,_),_=material.section(J(s,s=1.),o)
    x=J(*(F[...,k,0] for k in range(6)))
    def part(x,threshold,span,sg):
        ax=unary(x,abs(x.v),np.sign(x.v),0*x.v);u=sg*(ax.v-threshold)/span
        k=np.clip(u,0,1)
        return unary(ax,material.smooth(k),sg*material.smoothp(k)/span,60*k*(1-k)*(1-2*k)/span**2)
    z=part(qx,.025,.026,1)*part(x,1.92,.056,-1)
    return np.stack([np.broadcast_to(v,np.shape(s)) for v in z.parts()],axis=-1)
def multiply(F,v):
    a,b,c,d,e,f=np.moveaxis(F,-2,0)
    x,y,z,yy,yz,zz=np.moveaxis(v[...,None],-2,0)
    return np.stack((x*a,x*b+y*a,x*c+z*a,x*d+2*y*b+yy*a,x*e+y*c+z*b+yz*a,x*f+2*z*c+zz*a),axis=-2)
def scalar_norm(v):return np.linalg.norm(v,axis=-1)

class Physical(Surface):
    def __init__(self,g,t,z,G):
        self.g=g;self.o=t.o
        # True microscopic RK/CK stations remain in the physical transport and its comparisons. Interpolate
        # displacement on a separate radial grid to avoid dividing position roundoff by nanometre steps.
        use=(abs(t.w)<=geo.R+2e-13)&((abs(abs(t.w)-geo.R)>.0006)|(abs(abs(t.w)-geo.R)<2e-13))
        use&=(abs(abs(t.w)-material.B)>.0006)|(abs(abs(t.w)-material.B)<2e-13)
        j=np.flatnonzero(use);w=t.w[j]
        d=z['raw'][:,j][:,:,[0,2,5]]-G[:,j][:,:,[0,2,5]]
        edges=np.concatenate((d[:,0],d[:,-1]),axis=1);length=w[-1]-w[0];v=(w-w[0])/length
        corr=np.stack([np.einsum('wf,sfk->swk',weights(v,length,k),edges) for k in (0,1,2)],axis=2)
        self.correction=np.max(scalar_norm(corr),axis=(0,1));d-=corr;d[:,[0,-1]]=0.
        class Knots:pass
        self.t=Knots();self.t.s=t.s;self.t.P=t.P;self.t.w=w
        self.c=CubicSpline(np.r_[t.s,t.P],np.concatenate((d,d[:1]),axis=0),bc_type='periodic').c
    def signed(self,s,w,G,F,masks):
        out=G.copy();inside=(abs(w)<geo.R)&(masks[:,0]>0)
        ix=np.flatnonzero(inside)
        if len(ix):out[ix]+=multiply(self.delta(s[ix],w[ix]),masks[ix])
        return out
    def field(self,ch,s,u):
        G=self.g.field(native(ch),s,u)
        if not self.g.phase or ch.startswith(('disk','normal')):return G
        sg=1 if ch.endswith('+') else -1;w=u if ch=='center' else sg*(material.B+u)
        signs=np.array([1,1,-1,1,-1,1]) if ch.startswith('roll') and sg<0 else np.ones(6)
        F=geo.full_jets(s,w,self.o,False)
        return self.signed(s,w,G*signs[None,:,None],F,maskjet(s,w,F,self.o))*signs[None,:,None]

class Problem:
    def __init__(self,t,space,g):
        self.t=t;self.space=space;self.g=g;self.G,H,self.p,self.rot,self.ck=t.prepare(g)
        self.shape=Shape(t,self.G,H,1/R)
        i=np.unique(np.r_[np.arange(0,len(t.s),4),t.marked]).astype(int)
        j=np.unique(np.r_[np.arange(0,len(t.w),4),t.mid,0,len(t.w)-1]).astype(int)
        self.sub=(i[:,None],j);self.ss=t.S[self.sub].ravel();self.ww=t.W[self.sub].ravel()
        self.ref=t.F[self.sub].reshape(-1,6,3);self.gsub=self.G[self.sub].reshape(-1,6,3)
        self.ms=maskjet(self.ss,self.ww,self.ref,t.o)
        ix,iz=material.cap_samples(0,t.o);self.caps=np.concatenate([g.field('cap-'+sg,ix[::8],iz[::8]) for sg in ('+','-')])
        cap=np.full(len(self.caps)//2,material.B+material.T);self.ws=np.r_[self.ww,cap,-cap]
        self.cm=[]
        for col,(vals,rep) in zip(t.collars,self.ck):
            n=len(vals);sl=(col.i[:,None],col.j[None,:n]);s=t.S[sl].ravel();w=t.W[sl].ravel()
            f=t.F[sl].reshape(-1,6,3);G=self.G[sl].reshape(-1,6,3)
            self.cm.append((sl,s,w,f,G,maskjet(s,w,f,t.o),vals.transpose(1,0,2) if n else np.empty((len(col.i),0,3))))
    def evaluate(self,x):
        t=self.t;an,d=self.space.unpack(x)
        if self.g.phase:
            II=self.shape.field(d);p=self.p+an[:,:3];rot=exp(an[:,3:])@self.rot
        else:II=t.I;p=self.p;rot=self.rot
        z=t.shoot(II,p,rot,self.G);sf=Physical(self.g,t,z,self.G)
        F=sf.signed(self.ss,self.ww,self.gsub,self.ref,self.ms) if self.g.phase else self.ref
        cmp=[]
        for sl,s,w,f,G,m,v in self.cm:
            if s.size:
                ph=sf.signed(s,w,G,f,m) if self.g.phase else f
                hh=np.einsum('...ij,...j->...i',ph[:,3:],normal(ph)).reshape(v.shape)
                cmp.append((z['cov'][sl]-v,hh-v))
            else:cmp.append((np.array([1e3]),np.array([1e3])))
        return z,sf,F,cmp
    def cost(self,x):
        t=self.t;z,sf,F,cc=self.evaluate(x);gr,k,area,ok,h=metric_values(F,self.ref);P=np.concatenate((F,self.caps))
        N=normal(P);N[len(F):len(F)+len(self.caps)//2]*=-1;balls,_=sides(P[:,0],N)
        chord,_,_=chord_neighbours(P[:,0],self.ws,False);e=z['edges']
        rr=[scale(h,4.),scale(np.maximum(k-1/R,0),.11),scale(np.maximum(0,.92-area),.7),
            scale(z['angular_R'],.36),scale(z['angular_p'],.8),scale(z['period_R'],.45),scale(z['period_p'],.8),
            scale(e[:,:,:1],5),scale(e[:,:,1:3],2.4),scale(e[:,:,3:],.23),scale(chord,4),scale(x,.0007)]
        rr.extend(scale(np.maximum(v,0),3.5) for v in balls)
        for a,b in cc:rr.extend((scale(a,.09),scale(b,.15)))
        return np.concatenate(rr)
    def fit(self,guess,rounds,dirs,rng):
        x=guess.copy();r=self.cost(x);hist=[];last=None
        if not self.g.phase:return x,[[0,float(r@r),float(r@r),0.]]
        for k in range(rounds):
            dd=rng.normal(size=(len(x),dirs));v=dd.reshape(self.space.na,6+2*self.space.n,dirs)
            for j in range(dirs):
                if j%4==0:v[:,6:,j]=0.
                elif j%4==1:v[:,:6,j]=0.;v[:,7::2,j]=0.
                elif j%4==2:v[:,:6,j]=0.;v[:,6::2,j]=0.
            if last is not None:dd[:,0]=last
            D=np.linalg.qr(dd,mode='reduced')[0];eps=2e-5
            A=np.column_stack([(self.cost(x+eps*q)-r)/eps for q in D.T]);H=A.T@A;lam=.0002+.0004*np.trace(H)/len(H)
            dx=-D@np.linalg.solve(H+lam*np.eye(len(H)),A.T@r);dx/=max(1,np.linalg.norm(dx)/1.8)
            base=float(r@r);best=base;step=0.
            for fac in (1.,.5,.25,.1):
                rr=self.cost(x+fac*dx);v=float(rr@rr)
                if v<best:best=v;step=fac;pick=rr
            if step:x+=step*dx;r=pick;last=dx/max(np.linalg.norm(dx),1e-80)
            hist.append([k,base,best,step])
        return x,hist
