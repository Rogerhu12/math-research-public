"""Relative radial and angular mass registration on the actual entire free material disk."""
import os
import json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from r940_actual_marked_parabolic_initial_sphere_and_protected_polar_output_positions import Initial,Moving,jet

PI=np.pi

def smooth(x):
    x=np.clip(x,0.,1.)
    return x**3*(10-15*x+6*x*x)

def spherical(w,angle):
    return np.arctan2(np.sin(w)*np.cos(angle),-np.cos(w)),np.arcsin(np.clip(np.sin(w)*np.sin(angle),-1.,1.))

def radius(angle):
    lo=np.full(angle.shape,1.0)
    hi=np.full(angle.shape,2.60)
    for _ in range(48):
        mid=(lo+hi)/2
        s,v=spherical(mid,angle)
        S=1.383+.323*np.exp(-(v/.185)**4)
        outside=(np.abs(s/S)**256+np.abs(v/1.009)**256)>1.
        lo=np.where(outside,mid,lo);hi=np.where(outside,hi,mid)
    return (lo+hi)/2

def coords(t,ang,L=None):
    if L is None:L=radius(ang)
    u=np.clip((t-.24)/.52,0.,1.)
    w=t*(1+(L-1)*smooth(u))
    wt=1+(L-1)*(smooth(u)+t*30*u*u*(1-u)**2/.52)
    s,v=spherical(w,ang)
    return s,v,np.sin(w)*wt

def tables(obj,t,ang,L):
    S,V,J=coords(t,ang,L)
    result=np.zeros(t.size)
    for ix in np.array_split(np.arange(t.size),max(1,t.size//4000)):
        s=S.ravel()[ix];v=V.ravel()[ix]
        # At the spherical-coordinate singularity sample the two-sided cap
        # limit. It only occurs on angular axes of the quadrature table.
        v=np.clip(v,-PI/2+1e-6,PI/2-1e-6)
        _,u,w,n=jet(obj,s,v)
        result[ix]=np.linalg.norm(np.cross(u,w),axis=1)*J.ravel()[ix]
    return result.reshape(t.shape)

def cumulative(M,h):
    return np.c_[np.zeros(len(M)),np.cumsum(.5*h*(M[:,:-1]+M[:,1:]),axis=1)]

class Conditional:
    def __init__(self,old,obj,n,m,collar):
        self.dt=1./n;self.da=2*PI/m
        r=np.linspace(0,1,n+1);a=np.linspace(0,2*PI,m+1)
        T,A=np.meshgrid(r,a)
        L=radius(a)[:,None]
        I=tables(old,T,A,L);N=tables(obj,T,A,L)
        I[-1]=I[0];N[-1]=N[0]
        soft=smooth((1-T)/.045)
        area=lambda g:np.trapezoid(np.trapezoid(g,dx=self.dt,axis=1),dx=self.da)
        self.oldarea=area(I);self.newarea=area(N)
        # The outermost table row can be set exactly to its actual shared
        # value. Correct only the free quadrature mass, logarithmically.
        N[:,-1]=I[:,-1]
        weight=np.minimum(1.,4*T)*soft
        mu=brentq(lambda b:area(N*np.exp(b*weight))-self.oldarea,-3,3)
        self.mass_rescale=mu;N=N*np.exp(mu*weight)
        eta=1-smooth((T-.02)/.04)*smooth(((1-T)-.012)/collar)
        p=np.trapezoid(I-eta*N,dx=self.dt,axis=1)
        q=np.trapezoid(N,dx=self.da,axis=0)
        if p.min()<=0:raise ArithmeticError('selected exact collar consumes a complete spoke mass')
        total=np.trapezoid(p,dx=self.da)
        M=eta*N+(1-eta)*p[:,None]*q[None,:]/total
        self.margin=float(np.min(p/np.trapezoid(I,dx=self.dt,axis=1)))
        if np.any(M[:,1:]<=0):raise ArithmeticError('nonpositive intermediate density')
        self.ri=(I,cumulative(I,self.dt))
        self.rm=(M,cumulative(M,self.dt))
        self.am=(M.T,cumulative(M.T,self.da))
        self.an=(N.T,cumulative(N.T,self.da))

    @staticmethod
    def partial(data,x,y,h,step):
        vals,prefix=data
        ix=np.minimum(np.maximum(np.floor(x/h).astype(int),0),vals.shape[1]-2)
        iy=np.minimum(np.maximum(np.floor(y/step).astype(int),0),vals.shape[0]-2)
        dx=np.clip(x/h-ix,0,1)
        dy=np.clip(y/step-iy,0,1)
        def blend(tab,k):
            return (1-dy)*tab[iy,k]+dy*tab[iy+1,k]
        base=blend(prefix,ix)
        left=blend(vals,ix);right=blend(vals,ix+1)
        return base+h*dx*(left+.5*dx*(right-left))

    def step(self,src,dest,x,y,h,step,upper):
        aim=self.partial(src,x,y,h,step)
        lo=np.zeros_like(x);hi=np.full(x.shape,upper)
        for _ in range(46):
            mid=(lo+hi)/2
            less=self.partial(dest,mid,y,h,step)<aim
            lo=np.where(less,mid,lo);hi=np.where(less,hi,mid)
        return (lo+hi)/2

    def transport(self,r,a):
        a=a%(2*PI)
        rr=self.step(self.ri,self.rm,r,a,self.dt,self.da,1.)
        aa=self.step(self.am,self.an,a,rr,self.da,self.dt,2*PI)
        return rr,aa

def metrics(obj,r,a):
    s,v,_=coords(r,a)
    _,U,V,_=jet(obj,s,v)
    h=1.e-6
    cols=[]
    for dr,da in [(h,0),(0,h)]:
        sp,vp,_=coords(r+dr,a+da);sm,vm,_=coords(r-dr,a-da)
        ds=(sp-sm+PI)%(2*PI)-PI
        cols.append(U*(np.cos(v)*ds/(2*h))[:,None]+V*((vp-vm)/(2*h))[:,None])
    return cols

def price(flow,old,obj,t,a):
    h=3.e-6
    r,b=flow.transport(t,a)
    C=metrics(obj,r,b)
    cols=[]
    for dr,da in [(h,0),(0,h)]:
        rp,bp=flow.transport(t+dr,a+da);rm,bm=flow.transport(t-dr,a-da)
        cols.append(C[0]*((rp-rm)/(2*h))[:,None]+C[1]*(((bp-bm+PI)%(2*PI)-PI)/(2*h))[:,None])
    def metric(D):
        return np.sum(D[0]**2,axis=1),np.sum(D[0]*D[1],axis=1),np.sum(D[1]**2,axis=1)
    e0,f0,g0=metric(metrics(old,t,a));e,f,g=metric(cols)
    a0=np.sqrt(e0*g0-f0**2)
    x=e/e0-1;w=(f-e*f0/e0)/a0;z=(g-2*f*f0/e0+e*(f0/e0)**2)*e0/(a0*a0)-1
    err=(abs(x+z)+np.hypot(x-z,2*w))/2
    ratio=np.sqrt(np.maximum(0,e*g-f*f))/a0
    band=t>.99
    return dict(peak=float(np.max(err)),q90=float(np.quantile(err,.9)),median=float(np.median(err)),
                area_percentiles=np.quantile(ratio,[0,.01,.1,.5,.9,.99,1]).tolist(),
                mean_dirichlet_excess=float(np.average(.5*(x+z),weights=a0)),
                outer_ring_shift=float(np.max(np.hypot(r[band]-t[band],(b[band]-a[band]+PI)%(2*PI)-PI))),
                sampled_area_min=float(ratio.min()))

def main():
    pose=int(os.environ['POSE']);old=Initial(1600);obj=Moving(pose)
    ta=(np.arange(112)+.315)*2*PI/112
    rt=(np.arange(76)+.471)/76
    T,A=np.meshgrid(rt,ta);T=T.ravel();A=A.ravel()
    out=[]
    for n,m in [(210,384),(420,768)]:
        for collar in [.04,.135]:
            f=Conditional(old,obj,n,m,collar)
            info=dict(pose=pose,n=n,m=m,collar=collar,old_area=f.oldarea,new_area=f.newarea,
                      log_mass_rescale=f.mass_rescale,radial_margin=f.margin,test=price(f,old,obj,T,A))
            print('POSITIVE_DISK_FACTORIZATION',json.dumps(info),flush=True);out.append(info)
    Path('conditional-transport.json').write_text(json.dumps(out,indent=2))

if __name__=='__main__':
    main()
