#!/usr/bin/env python3
"""Physical R862 cap jets, both real end poses, upper fan, and whole R846 initial shape. No stored coordinates."""
from functools import lru_cache
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
import r846_flat_plateau_and_true_material_sphere as ref
from r742_tilted_disk_two_jets import J

EY=np.array([0.,1.,0.])
EX=np.array([1.,0.,0.])
EZ=np.array([0.,0.,1.])
HMAX=.79
WIDTH=.165
EXIT=1.31
FAN_END=.10
FAN_STRAIGHT=.325


def stack(x,z):
    return np.stack((x,np.zeros_like(x),z),axis=-1)


def flat_values(x,o):
    x=np.asarray(x,dtype=float)
    h,fp,fpp,_=ref.flatjet(np.clip(x,0,.13),o)
    use=(x>=.13)
    if np.any(use):
        h=np.where(use,.7*(1+x*x/3)*np.sqrt(np.maximum(1-x*x/9,0)),h)
        p,q,_=ref.fp(np.minimum(x,.326))
        fp=np.where(use,p,fp);fpp=np.where(use,q,fpp)
    return h,fp,fpp


def step(v):
    return ref.smooth(np.clip(v,0,1))


def stepd(v):
    return ref.smoothp(np.clip(v,0,1))


def smooth_linear(v):
    v=np.asarray(v);d=.02
    small=np.clip(np.minimum(v,1-v)/d,0,1)
    integral=d*(2.5*small**4-3*small**5+small**6)
    half=np.where(np.minimum(v,1-v)<d,integral,np.minimum(v,1-v)-d/2)/(.98)
    return np.where(v<=0,0,np.where(v>=1,1,np.where(v<=.5,half,1-half))),step(v/d)*step((1-v)/d)/.98


def quadrature(f,lo,hi,o=24):
    nodes,weights=np.polynomial.legendre.leggauss(o)
    return (hi-lo)/2*np.einsum('i,i...->...',weights,f(lo+(hi-lo)*(nodes+1)/2))


class Spine:
    def __init__(self,a,o):
        self.a=a;self.o=o
        self.h0=float(flat_values(0.,o)[0])
        self.m0=float(flat_values(.10,o)[1])
        def rate(x):
            return flat_values(x,o)[2]*(1-step((x-.10)/.005))
        self.patch=solve_ivp(lambda x,y: [float(rate(x))],(.10,.105),[self.m0],method='DOP853',
            rtol=3e-12,atol=1e-14,dense_output=True).sol
        self.m1=float(self.patch(.105)[0])
        cuts=(0.,.025,.10,.105,.325)
        self.arcs=[];p=np.array([0.,self.h0,self.h0])
        def rhs(x,p):
            m=float(self.slope(x)[0]);theta=np.arctan(m)/a;speed=np.hypot(1.,m)
            return [speed*np.cos(theta),speed*np.sin(theta),m]
        for l,r in zip(cuts[:-1],cuts[1:]):
            sol=solve_ivp(rhs,(l,r),p,method='DOP853',rtol=2e-12,atol=2e-14,dense_output=True)
            if not sol.success:raise RuntimeError(sol.message)
            self.arcs.append((l,r,sol.sol));p=sol.y[:,-1]
        self.end=p
    def slope(self,x):
        x=np.asarray(x,dtype=float)
        _,m,dm=flat_values(np.clip(x,0,.10),self.o)
        p=np.clip(x,.10,.105)
        m=np.where(x>.10,self.patch(p.ravel())[0].reshape(x.shape),m)
        dm=np.where(x>.10,flat_values(p,self.o)[2]*(1-step((p-.10)/.005)),dm)
        y=(x-.105)/.220
        m=np.where(x>=.105,self.m1*(1-step(y)),m)
        dm=np.where(x>=.105,-self.m1*stepd(y)/.220,dm)
        return np.where(x<0,0,m),np.where(x<0,0,dm)
    def values(self,x):
        x=np.asarray(x,dtype=float);sh=x.shape;v=x.ravel()
        out=np.empty((len(v),3));left=v<0;right=v>=.325
        out[left]=np.column_stack((v[left],np.full(sum(left),self.h0),np.full(sum(left),self.h0)))
        out[right]=self.end+np.column_stack((v[right]-.325,0*v[right],0*v[right]))
        for l,r,sol in self.arcs:
            k=(v>=l)&(v<r)
            if np.any(k):out[k]=sol(v[k]).T
        return out.reshape(sh+(3,))
    def frame(self,x):
        z=self.values(x);m,dm=self.slope(x);beta=np.arctan(m)
        c=np.cos(beta);s=np.sin(beta);u=beta/self.a
        t=stack(np.cos(u),np.sin(u));j=stack(np.sin(u),-np.cos(u))
        return stack(z[...,0],z[...,1]),t,j,z[...,2],c,s,-dm/(1+m*m)**1.5
    def foot(self,x,z):
        x,z=np.broadcast_arrays(x,z);v=x.copy()
        for _ in range(8):
            h=self.values(v)[...,2];m,dm=self.slope(v)
            v-=(v+(h-z)*m-x)/(1+m*m+(h-z)*dm)
        h=self.values(v)[...,2];m=self.slope(v)[0]
        return v,(h-z)*np.hypot(1,m)


class Pulse:
    def __init__(self,side,tau,stations):
        self.side=side;self.tau=tau;self.zaxis=-EZ
        self.axis=side*EX;self.dy=-side
        self.lo=.205 if side<0 else .345
        self.entry=0. if side<0 else .325
        self.level=stations
        knots=np.unique(np.r_[self.entry,self.lo,self.lo+WIDTH*.02,self.lo+WIDTH/2,
            self.lo+WIDTH*.98,self.lo+WIDTH,EXIT-WIDTH,EXIT-WIDTH*.98,EXIT-WIDTH*.02,EXIT])
        self.segs=[];p=np.zeros(3)
        for l,r in zip(knots[:-1],knots[1:]):
            sol=solve_ivp(lambda x,y:self.frame(x)[0],(l,r),p,method='DOP853',rtol=1e-12,
                atol=1e-14,dense_output=True);self.segs.append((l,r,sol.sol));p=sol.y[:,-1]
        self.end=p
        self.delta=p-(EXIT-self.entry)*self.axis
        self.z0=np.cross(self.axis,self.zaxis)
        if tau:
            self.white=self.whitener()
    def angle(self,x):
        v=np.asarray(x);u=np.minimum(v-self.lo,EXIT-v)/WIDTH
        h,dh=smooth_linear(u)
        return HMAX*self.tau*h,HMAX*self.tau*dh*np.where(v<(self.lo+EXIT)/2,1.,-1.)/WIDTH
    def frame(self,x):
        h,k=self.angle(x)
        t=np.cos(h)[...,None]*self.axis+self.dy*np.sin(h)[...,None]*EY
        n=np.cross(t,self.zaxis)
        return t,n,k*self.dy*np.cross(self.axis,self.zaxis)[1]
    def pos(self,x):
        x=np.asarray(x);v=x.ravel();p=np.empty((len(v),3))
        before=v<self.entry;after=v>=EXIT
        p[before]=(v[before]-self.entry)[:,None]*self.axis
        p[after]=self.end+(v[after]-EXIT)[:,None]*self.axis
        for l,r,sol in self.segs:
            use=(v>=l)&(v<r)
            if np.any(use):p[use]=sol(v[use]).T
        return p.reshape(x.shape+(3,))
    def wrench(self,x):
        x=np.asarray(x);t,n,k=self.frame(x);p=self.pos(x)
        d=np.broadcast_to(self.zaxis,t.shape)
        return np.concatenate((d,np.cross(p,d)),axis=-1),k[...,None]*np.concatenate((t,np.cross(p,t)),axis=-1)
    def weight(self,x):
        u=np.clip((np.asarray(x)-self.lo)/WIDTH,0,1)
        return (4*u*(1-u))**4
    def whitener(self):
        def fn(x):
            u,v=self.wrench(x)
            return self.weight(x)[:,None,None]*(u[:,:,None]*u[:,None,:]+v[:,:,None]*v[:,None,:])
        M=quadrature(fn,self.lo,self.lo+WIDTH,max(48,self.level))
        e,V=np.linalg.eigh(M)
        return (V/np.sqrt(np.maximum(e,1.e-24)))@V.T


class Rectifier:
    def __init__(self,pulse,initial,origin,desired,fan,o):
        self.p=pulse;self.R0=initial;self.origin=origin;self.o=o
        self.tail=desired+self.p.delta
        self.baseR=np.column_stack((pulse.axis,pulse.zaxis,np.cross(pulse.axis,pulse.zaxis)))
        self.ref0=desired-(EXIT-pulse.entry)*pulse.axis
        self.ctrl=np.zeros(6);self.stats={'cost':0.,'success':True,'nfev':0}
        if not fan:
            self.sol=None;return
        lo,hi=pulse.lo,pulse.lo+WIDTH
        # Interpolate only ODE coefficient functions, retaining all named ramp endpoints.
        x=np.unique(np.r_[np.linspace(lo,hi,max(101,3*o)),lo+.02*WIDTH,hi-.02*WIDTH])
        u,v=pulse.wrench(x);weight=pulse.weight(x)[:,None]
        self.coef=CubicSpline(x,np.stack((weight*u@pulse.white,weight*v@pulse.white),axis=1),axis=0)
        self.ext=(lo,hi)
        def residual(z):
            sol=self.integrate(z)
            y=sol(EXIT);r=y[3:].reshape(3,3)
            return np.r_[y[:3]-self.tail,Rotation.from_matrix(r@self.baseR.T).as_rotvec()]
        ans=least_squares(residual,np.zeros(6),xtol=1e-12,gtol=2e-12,ftol=1e-13,max_nfev=50,
            diff_step=2e-5,x_scale='jac')
        self.ctrl=ans.x;self.sol=self.integrate(ans.x)
        self.stats={'cost':float(np.max(abs(residual(ans.x)))),'success':bool(ans.success),'nfev':int(ans.nfev)}
    def mod(self,x,z):
        x=np.asarray(x);l,r=self.ext
        a=self.coef(np.clip(x,l,r))@z
        d=self.coef(np.clip(x,l,r),1)@z
        active=(x>=l)&(x<=r)
        return np.where(active,a[...,0],0),np.where(active,a[...,1],0),np.where(active,d[...,1],0)
    def integrate(self,z):
        # Integrate each pulse break even when the matching controls are extremely small.
        y=np.r_[self.origin,self.R0.ravel()];parts=[]
        def rhs(x,y):
            dk,eta,_=self.mod(x,z);k=self.p.frame(x)[2]+dk
            r=y[3:].reshape(3,3);t,d,n=r.T
            return np.r_[t,np.column_stack((k*n,-eta*k*n,-k*t+eta*k*d)).ravel()]
        for l,r,_ in self.p.segs:
            sol=solve_ivp(rhs,(l,r),y,method='DOP853',rtol=4e-11,atol=2e-13,dense_output=True)
            if not sol.success:raise RuntimeError(sol.message)
            parts.append((l,r,sol.sol));y=sol.y[:,-1]
        def evaluate(x):
            x=np.asarray(x);xf=x.ravel();out=np.empty((12,len(xf)))
            for i,(l,r,sol) in enumerate(parts):
                ix=(xf>=l)&((xf<r) if i+1<len(parts) else (xf<=r))
                if np.any(ix):out[:,ix]=sol(xf[ix])
            return out.reshape((12,)+x.shape)
        return evaluate
    def jets(self,x,z):
        x,z=np.broadcast_arrays(x,z);sh=x.shape;v=x.ravel();ch=z.ravel()
        if self.sol is None:
            t,n,k=self.p.frame(v);d=np.broadcast_to(self.p.zaxis,t.shape)
            pos=self.ref0+self.p.pos(v)+ch[:,None]*d
            eta=0*v;ep=0*v
        else:
            xi=v.copy()
            for _ in range(8):
                _,eta,ep=self.mod(xi,self.ctrl);den=1+ch*ep
                if np.any(den<=0):raise ValueError("rectifying cap ruling map folded")
                xi-=(xi+ch*eta-v)/den
            dk,eta,ep=self.mod(xi,self.ctrl);k=self.p.frame(xi)[2]+dk
            y=self.sol(np.clip(xi,self.p.entry,EXIT));m=y[3:].T.reshape(-1,3,3)
            t,d,n=m[:,:,0],m[:,:,1],m[:,:,2]
            pos=y[:3].T+(np.maximum(xi-EXIT,0)+np.minimum(xi-self.p.entry,0))[:,None]*t+ch[:,None]*(d+eta[:,None]*t)
        # Report the actual integrated terminal pose. Do not overwrite it using the requested translation.
        fac=k/(1+ch*ep);side=self.p.side
        cols=[pos,side*t,-d,fac[:,None]*n,side*(eta*fac)[:,None]*n,(eta*eta*fac)[:,None]*n]
        return np.stack(cols,1).reshape(sh+(6,3))


class Caps:
    def __init__(self,time,o,epsilon=2.**-16):
        self.time=time;self.order=o;self.tau=float(step(time/.9))
        self.b=epsilon*float(step((self.tau-.5)/.25));self.a=np.sqrt(1-self.b*self.b)
        self.sp=Spine(self.a,o);self.Y,self.dt=ref.end(o)
        self.pt=float(self.profile(np.asarray(ref.T))[1])
        self.pulses={j:Pulse(j,self.tau,o) for j in (-1,1)}
        self.deltas={j:p.delta for j,p in self.pulses.items()}
        self.strips={}
        for j,p in self.pulses.items():
            x=p.entry;qp,t,jj,h,c,s,k=self.sp.frame(np.asarray(x))
            for sg in (-1,1):
                ray=self.a*jj+sg*self.b*EY
                initial=np.column_stack((j*t,ray,np.cross(j*t,ray)))
                origin=qp+sg*(ref.B+self.pt-self.b*self.dt)*EY
                desired=np.array([p.side*EXIT,sg*self.Y,float(h)])
                self.strips[j,sg]=Rectifier(p,initial,origin,desired,self.b,o)
        self.shift=self.deltas[1]
    def profile(self,u):
        u=np.asarray(u);g,w=ref.rule(self.order)
        out=np.zeros(u.shape+(2,))
        for l,r in zip(ref.MC[:-1],ref.MC[1:]):
            end=np.clip(u,l,r);a=(end-l)/2;v=l+a[...,None]*(1+g)
            ang=ref.alpha(v)[0]
            out[...,0]+=a*(np.sin(ang)@w)
            out[...,1]+=a*(np.hypot(np.cos(ang),self.b*np.sin(ang))@w)
        return out[...,0],out[...,1]
    def field(self,x,z,sg):
        x,z=np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(z,dtype=float));sh=x.shape
        x=x.ravel();z=z.ravel();out=np.empty((len(x),6,3))
        for j,mask in ((-1,x<=0),(1,x>=FAN_STRAIGHT)):
            if np.any(mask):
                entry=self.pulses[j].entry;h=self.sp.values(np.asarray(entry))[2]
                out[mask]=self.strips[j,sg].jets(j*x[mask],h-z[mask])
        mid=(x>0)&(x<FAN_STRAIGHT)
        if np.any(mid):
            v,w=self.sp.foot(x[mid],z[mid]);q,t,d,h,c,s,k=self.sp.frame(v)
            ray=self.a*d+sg*self.b*EY;normal=-self.b*d+sg*self.a*EY
            cur=-k*self.b/(self.a*(1-w*k))
            def mul(k,p):return k[:,None]*p
            out[mid]=np.stack((q+mul(self.a*w,d)+mul(sg*(ref.B+self.pt+self.b*(w-self.dt)),np.broadcast_to(EY,q.shape)),
                mul(c,t)+mul(s,ray),mul(s,t)-mul(c,ray),mul(cur*c*c,normal),
                mul(cur*c*s,normal),mul(cur*s*s,normal)),1)
        out[:,0]-=self.shift
        return out.reshape(sh+(6,3))
    def upper(self,x,w):
        x,w=np.broadcast_arrays(np.asarray(x),np.asarray(w));q,_,j,*_=self.sp.frame(x)
        u=np.maximum(abs(w)-ref.B,0);d,p=self.profile(np.clip(u,0,ref.T))
        y=np.where(abs(w)<=ref.B,w,np.sign(w)*(ref.B+p))
        return q+(self.a*d)[...,None]*j+y[...,None]*EY-self.shift
    def report(self):
        return {'fan_tilt':self.b,'left_translation':(self.deltas[-1]-self.shift).tolist(),
            'right_translation':self.deltas[1].tolist(),'cap_shoots':{str(k):v.stats for k,v in self.strips.items()}}
