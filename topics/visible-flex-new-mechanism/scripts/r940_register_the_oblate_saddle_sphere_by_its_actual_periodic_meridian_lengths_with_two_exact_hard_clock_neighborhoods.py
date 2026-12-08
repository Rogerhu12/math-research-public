"""Re-register the full material sphere with periodic arclength clocks on its true elliptic parallels."""
import numpy as np
from scipy.interpolate import CubicSpline
import oblate as ob
from star import mul,inv,exp,log,compose1,direct,const
PI=np.pi
def step(x):
    z=np.where(x.real<0,0,np.where(x.real>1,1,x))
    return z**3*(10-15*z+6*z*z)
def trig(a,cos=False):return compose1(a,np.cos if cos else np.sin,lambda z:-np.sin(z) if cos else np.cos(z),lambda z:-np.cos(z) if cos else -np.sin(z))
def band(d,lo=.016,hi=.046):
    b=np.sin(d)**2;return 1-step((b-np.sin(lo)**2)/(np.sin(hi)**2-np.sin(lo)**2))
def density(u,v,alpha):
    r=np.sqrt(1-v*v);s=np.sin(u);c=np.cos(u)
    M=np.stack([r*s,np.broadcast_to(v,u.shape),r*c],-1);V=np.stack([c,np.zeros_like(c),-s],-1)
    HM=M@ob.H;HV=V@ob.H;h=np.sqrt((M*HM).sum(-1))
    dv=ob.R*V+HV/h[:,None]-HM*((HM*V).sum(-1)/h**3)[:,None]
    raw=np.sqrt((dv*dv).sum(-1))
    fade=step((v*v-.88**2)/(.96**2-.88**2));c=(1-fade)*raw+fade
    chi=(1-fade)*band(u-alpha);halo=band(u-alpha,.088,.120)*(1-band(u-alpha,.050,.082))
    # Constant density in each prescribed tiny hard-angle neighborhood; local recovery of the removed mass.
    loss=(c-.68)*chi;return c-loss+halo*(loss[:-1].sum()/halo[:-1].sum())
class Clock:
    def __init__(self,v,t,ng):
        self.ng=ng;self.v=v;self.t=t;self.alpha=PI*t/2;self.u=np.linspace(0,PI,ng+1)
        self.base=self.coeff(0);self.target=self.coeff(self.alpha)
    def coeff(self,a):
        u=self.u;v=self.v
        vals=density(u,v,a);h=1e-18;d=.5e-5*(1-abs(v))
        first=density(u,v+1j*h,a).imag/h
        second=(density(u,v+d+1j*h,a).imag-density(u,v-d+1j*h,a).imag)/(2*h*d)
        z=np.array([vals.real,first,second]).T;z[-1]=z[0]
        sp=CubicSpline(u,z,axis=0,bc_type='periodic');I=sp.antiderivative()
        return sp,I,I(PI)-I(0)
    def arc(self,coeff,u):
        sp,I,total=coeff;k=np.floor(u/PI)
        return I(u-PI*k)-I(0)+k[...,None]*total
    def derivs(self,u):
        a=self.alpha;ra=self.arc(self.target,np.asarray(a));l0=self.arc(self.base,u);goal=l0[:,0]+ra[0]
        sp,I,full=self.target;k=np.floor(goal/full[0]);raw=goal-k*full[0]
        Fnodes=self.arc(self.target,self.u)[:,0]
        U=np.interp(raw,Fnodes,self.u)+k*PI
        for _ in range(3):
            q=self.arc(self.target,U)[:,0];U+=(goal-q)/sp(np.mod(U,PI))[:,0]
        b=self.base[0](np.mod(u,PI));c=sp(np.mod(U,PI));bu=self.base[0](np.mod(u,PI),1)[:,0];cu=sp(np.mod(U,PI),1)[:,0]
        lp=self.arc(self.target,U);au=b[:,0]/c[:,0];av=(l0[:,1]-lp[:,1]+ra[1])/c[:,0]
        auu=(bu-cu*au**2)/c[:,0];auv=(b[:,1]-(cu*av+c[:,1])*au)/c[:,0]
        avv=(l0[:,2]-lp[:,2]+ra[2]-cu*av**2-2*c[:,1]*av)/c[:,0]
        z=np.array([U-a,au,av,auu,auv,avv])
        # The defining two integrands are identical constants on these true intervals.
        exact=(abs(np.sin(u))<np.sin(.015))&(abs(self.v)<.88)
        if abs(self.v)>=.96:exact=np.ones_like(u,dtype=bool)
        z[:,exact]=0;z[0,exact]=u[exact];z[1,exact]=1
        return z,float(np.max(abs(self.arc(self.target,U)[:,0]-goal)))
def labels(u,v,U):
    V=np.zeros_like(U);V[0]=v;V[2]=1;one=const(1.,u)
    r=exp(.5*log(one-mul(V,V)))
    return np.stack([mul(r,trig(U)),V,mul(r,trig(U,True))],-1)
def row(v,u,t,ng=768,clock=True):
    loc=ob.Local(t);u=np.asarray(u);id=np.zeros((6,len(u)));id[0]=u;id[1]=1
    if clock:U,err=Clock(v,t,ng).derivs(u)
    else:U=id;err=0.
    m=labels(u,v,U);xyz=m[0];W=loc.jets(xyz)
    helper=np.broadcast_to([0.,0.,1.],xyz.shape).copy();helper[abs(xyz[:,2])>.85]=[0.,1.,0.]
    e=ob.unit(np.cross(helper,xyz));f=np.cross(xyz,e);j=(m*e).sum(-1);k=(m*f).sum(-1)
    j[0]=0;k[0]=0
    result=np.stack([np.moveaxis(direct(np.moveaxis(W[...,i],-1,0),j,k),0,-1) for i in range(3)],-1)
    return result,dict(inverse=err,lowest_derivative=float(U[1].min()))
