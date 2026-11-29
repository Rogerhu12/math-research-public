#!/usr/bin/env python3
"""R859 softened turns on the R862 physical sphere, unit tangent controls and true three-component endpoint reprojection."""
import numpy as np
from scipy.interpolate import CubicSpline
from numpy.polynomial.chebyshev import chebvander
from r742_tilted_disk_two_jets import J
from r862_true_caps_and_both_concave_port_fans import EY,ref,step,stack

C=ref.B+ref.L0
L=2*C
I3=np.eye(3)


def norm(a):
    return np.linalg.norm(a,axis=-1)


def unit(a):
    return a/np.maximum(norm(a),1e-14)[...,None]


def scaled(x,a):
    return x[...,None]*a


def sections(s,o):
    (x,jx),(z,jz)=ref.section(J(s,s=1.),o)
    q=stack(x.v,z.v);t=stack(x.s,z.s);j=stack(jx.v,jz.v)
    k=np.sum(stack(x.ss,z.ss)*j,axis=-1)
    ks=-np.sum(stack(jx.ss,jz.ss)*t,axis=-1)
    return q,t,j,k,ks


def arcshape(s,P,f):
    ang=2*np.pi*s[:,None]*np.arange(1,f+1)/P
    return np.column_stack((np.ones(len(s)),np.cos(ang),np.sin(ang)))


def clock(y,r,angle):
    extent=r*angle+ref.E
    h=np.clip(y,0,extent);d=np.minimum(h,extent-h)/ref.E
    prim=np.where(d<1,np.clip(d,0,1)**4*(2.5-3*np.clip(d,0,1)+np.clip(d,0,1)**2),d-.5)
    v=ref.E*prim/r
    return np.where(h<=extent/2,v,angle-v)


def softcorr(r):
    z,w=np.polynomial.legendre.leggauss(10);v=ref.E*(z+1)/2
    a=ref.E*(v/ref.E)**4*(2.5-3*(v/ref.E)+(v/ref.E)**2)/r[...,None]
    b=.5*v/r[...,None]
    return ref.E/2*((np.cos(a)-.5*np.cos(b))@w),ref.E/2*((np.sin(a)-.5*np.sin(b))@w)


class Grid:
    def __init__(self,o,ns,nw,ng):
        self.o=o;self.P=4*ref.quarter(o);self.ng=ng
        self.s=np.arange(ns)*self.P/ns
        # Inject all true sector boundaries (both material half graphs); sampling retains the whole period.
        xx=np.array([-1.39,-1.31,-1.145,-.370,-.205,0,.025,.10,.325,.345,.510,1.145,1.31,1.39])
        beta=np.arccos(-xx/3)
        self.s=np.unique(np.r_[self.s,ref.arc(beta,o),ref.arc(2*np.pi-beta,o)])
        self.s=self.s[np.r_[True,np.diff(self.s)>1e-9]]
        self.w=np.unique(np.r_[np.linspace(-C,C,4*nw+1),-ref.B,ref.B,
            -C+ref.E*np.array([0,1/12,.5,1.]),C-ref.E*np.array([0,1/12,.5,1.])])
        self.sq,self.st,self.sj,self.sk,self.sks=sections(self.s,o)
        self.qd=float(ref.mer(J(np.asarray(ref.L0)),o)[1].v)
        self.hw=np.diff(self.w)/2;g,h=np.polynomial.legendre.leggauss(ng)
        self.qu=(self.w[:-1,None]+self.hw[:,None]*(g+1)).ravel()
        self.weights=(self.hw[:,None]*h).ravel()
        self.xx=np.r_[self.qu,self.w]
        self.ngq=len(self.qu)
        self.d=self.xx+C
        self.known=(abs(self.sq[:,0])>=1.39)|((self.sq[:,2]>0)&(self.sq[:,0]>=0)&(self.sq[:,0]<=.10))
        x=self.sq[:,0];self.fanweight=np.where(self.sq[:,2]>0,
            step((x+.016)/.016)*step((.116-x)/.016),0.)
        self.active=step((1.39-abs(x))/.035)*(1-self.fanweight)


class Words:
    def __init__(self,f,n):
        self.f=f;self.n=n;self.shape=(1+2*f,n,3)
    def prolong(self,old,values):
        out=np.zeros(self.shape)
        if old is not None and values is not None:
            a=values.reshape(old.shape);n=min(self.n,old.n);m=min(self.f,old.f)
            out[:1+m,:n]=a[:1+m,:n];out[1+self.f:1+self.f+m,:n]=a[1+old.f:1+old.f+m,:n]
        return out.ravel()


class Paths:
    def __init__(self,grid,caps,space):
        self.g=grid;self.cap=caps;self.space=space
        q,t,j=grid.sq,grid.st,grid.sj;r=q+grid.qd*j;self.rim=[]
        for sg in (-1,1):
            jet=caps.field(r[:,0],r[:,2],sg);dx=j[:,0];dz=j[:,2]
            tangent=scaled(dx,jet[:,1])+scaled(dz,jet[:,2])
            acc=scaled(dx**2,jet[:,3])+scaled(2*dx*dz,jet[:,4])+scaled(dz**2,jet[:,5])
            self.rim.append((jet[:,0],unit(tangent),acc))
        self.start,d0,k0=self.rim[0];end,d1,k1=self.rim[1];self.target=end-self.start
        D=unit(d0+d1);projection=np.sum(self.target*D,axis=1)
        n=unit(self.target-scaled(projection,D));radius=np.full(len(q),.205)
        for _ in range(8):
            a,b=softcorr(radius);p=self.target-scaled(2*(radius+b),n);e=unit(p)
            val=np.pi*radius+2*ref.E-2*a+norm(p)-L
            der=np.pi-2*np.sum(e*n,axis=1)
            radius=np.clip(radius-val/der,.11,.31)
        a,b=softcorr(radius);e=unit(self.target-scaled(2*(radius+b),n))
        beta=np.arccos(np.clip(-np.sum(e*D,axis=1),-1,1))
        phi=clock(grid.d[None,:],radius[:,None],beta[:,None])
        phi+=clock(grid.d[None,:]-L+(radius*(np.pi-beta)+ref.E)[:,None],radius[:,None],(np.pi-beta)[:,None])
        seed=-np.cos(phi)[:,:,None]*D[:,None]+np.sin(phi)[:,:,None]*n[:,None]
        # Use the actual two different cap tangents and full spatial acceleration on their respective ends.
        for delta,kt,dist,orientation in ((D-d0,k0,grid.d,1),(d1-D,k1,L-grid.d,-1)):
            z=step(1-dist/.025)
            h=np.clip(1-dist/(ref.E/12),0,1)**3
            seed+=delta[:,None]*z[None,:,None]+orientation*kt[:,None]*(dist*h)[None,:,None]
        # True prescribed upper sector and rigid sectors, with a smooth collar extension of the tangent.
        ww=grid.xx;sg=np.sign(ww);u=np.maximum(0,abs(ww)-ref.B)
        alpha=ref.alpha(u)[0];sj=grid.sj
        jr=caps.sp.frame(np.clip(q[:,0],-.020,.120))[2]
        va=sg*caps.a*np.sin(alpha);ve=np.hypot(np.cos(alpha),caps.b*np.sin(alpha))
        fan=jr[:,None]*va[None,:,None]+EY*ve[None,:,None]
        z=grid.fanweight[:,None,None];seed=(1-z)*seed+z*fan
        rigid=(abs(q[:,0])>=1.39)
        seed[rigid]=sj[rigid,None]*(sg*np.sin(alpha))[None,:,None]+EY*np.cos(alpha)[None,:,None]
        self.seed=unit(seed);self.radius=radius;self.beta=beta
        self.angle=arcshape(grid.s,grid.P,space.f)*grid.active[:,None]
        x=grid.xx/C;self.poly=(1-x*x)[:,None]**3*chebvander(x,space.n-1)
        self.weight=np.maximum(0,1-x*x)**3
        self.momentmask=(~grid.known).astype(float)
    def solve(self,word):
        g=self.g;w=word.reshape(self.space.shape)
        angular=np.einsum('sf,fnk->snk',self.angle,w,optimize=True)
        raw=self.seed+np.einsum('snk,wn->swk',angular,self.poly,optimize=True)
        z=np.zeros((len(g.s),3));nq=g.ngq;wv=g.weights;wei=self.weight[:nq]
        # Each angular station has its own simultaneous three spatial endpoint equations.
        for _ in range(7):
            u=raw[:,:nq]+z[:,None]*wei[None,:,None];length=np.maximum(norm(u),1e-12);v=u/length[:,:,None]
            miss=self.target-np.einsum('w,swk->sk',wv,v,optimize=True)
            weight=(wv*wei)[None,:]/length
            mat=np.sum(weight,axis=1)[:,None,None]*I3-np.einsum('sw,swi,swj->sij',weight,v,v,optimize=True)
            dz=np.linalg.solve(mat+2e-12*I3,miss[...,None])[...,0]
            z+=self.momentmask[:,None]*dz/np.maximum(1.,norm(dz)[:,None]/.7)
            if np.max(norm(miss)*self.momentmask)<3e-13:break
        v=unit(raw+z[:,None]*self.weight[None,:,None])
        dq=(v[:,:nq]*wv[None,:,None]).reshape(len(g.s),-1,g.ng,3).sum(axis=2)
        pos=np.concatenate((self.start[:,None],self.start[:,None]+np.cumsum(dq,axis=1)),axis=1)
        tangent=v[:,nq:]
        return pos,tangent,{'cell_displacement':dq,'end_vector':pos[:,-1]-self.rim[1][0],'moment_coeff':z,
            'radius':self.radius,'turn':self.beta,'unit_error':abs(norm(v)-1).max(axis=1)}
