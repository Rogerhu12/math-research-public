"""True regular-pole pressure cap and R1511 locked core, without a seam reset."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq
from guarded_pressure_core import Guarded
from pressure_left_core import PR,G2,poleh
from regular_left_core import C,T,rl,wleft,target,tr
class Physical:
    def __init__(self,L,parent):
        self.L=L;self.d=Guarded(L,2100);self.rc=rl*np.exp(-L)
        c=parent.copy();h=2e-5;d=self.d
        sp=d.snapshot(np.r_[c+np.eye(8)*h,c-np.eye(8)*h])[0]
        g=(sp[:8]-sp[8:])/(2*h);direction=g/np.linalg.norm(g)
        def residual(t):
            return self.prepare(c+t*direction,False)
        e=residual(0);ab=None
        for a in [2e-6,2e-5,2e-4,2e-3,.015]:
            va=residual(-a);vb=residual(a)
            if va*vb<=0:
                ab=[-a,a];break
        t=0. if ab is None else brentq(residual,*ab,xtol=2e-13,rtol=2e-14)
        self.controls=c+t*direction
        e1=self.prepare(self.controls,True)
        self.registration=dict(rawSine=float(e),bracket=ab,parameter=float(t),finalSine=float(e1))
    def prepare(self,c,save):
        d=self.d; x=d.x;logP=CubicHermiteSpline(x,d.p0+d.B@c,d.d0+d.Q@c)
        def back(s,y):
            p=np.exp(logP(s));k=-(12*y[0]/p+3+logP(s,1))
            return [4*y[0]+p,k]
        opt=dict(method="DOP853",rtol=3e-12,atol=3e-14,dense_output=True,max_step=.004)
        backsol=solve_ivp(back,(0,-self.L),[G2,np.log(wleft)],**opt)
        if not backsol.success:raise RuntimeError(backsol.message)
        f,lw=backsol.y[:,-1];pr=np.exp(logP(-self.L));t=-6*f/pr-3
        h,dh=poleh(t);y=np.array([h,3*h+2*t*dh]);v=np.linalg.norm(y);y/=v
        def three(s,y):
            p=np.exp(logP(s));f=backsol.sol(s)[0];k=-(12*f/p+3+logP(s,1))
            return [y[1],y[1]+k*(9*y[0]-y[1])]
        ff=solve_ivp(three,(-self.L,0),y,**opt)
        if not ff.success:raise RuntimeError(ff.message)
        y1=ff.y[:,-1];n=np.linalg.norm(y1);sine=(tr[1,0]*y1[1]-tr[1,1]*y1[0])/n
        if save:
            self.b=backsol.sol;self.f3=ff.sol;self.logP=logP;self.t=t
            self.c=np.exp(lw-t)/self.rc;self.A=-pr/(2*self.rc**2)
            scale=self.f3scale=target[1]@y1/n**2
            self.P3=scale/(v*self.rc**3)
            def rhs(r,y):
                _,w,k,_,_=C["core"](r)
                return [y[1],k*(9*y[0]/r-y[1])]
            ext=solve_ivp(rhs,(rl,.6),[scale*y1[0],scale*y1[1]/rl],method="DOP853",rtol=2e-12,atol=2e-14,dense_output=True,max_step=.0009)
            if not ext.success:raise RuntimeError(ext.message)
            self.ext=ext.sol
        return sine
    def at(self,r):
        r=np.asarray(r);r=np.maximum(r,1e-14)
        w=np.empty_like(r);k=w.copy();F=np.empty((len(r),2));D=F.copy()
        low=r<self.rc
        t=self.t*(r[low]/self.rc)**2;h,hp=poleh(t);R=r[low]
        F[low,0]=self.A*R*R*(1+t/3);D[low,0]=self.A*R*(2+4*t/3)
        F[low,1]=self.P3*R**3*h;D[low,1]=self.P3*R*R*(3*h+2*t*hp)
        w[low]=self.c*R*np.exp(t);k[low]=1+2*t
        mid=(~low)&(r<rl)
        x=np.log(r[mid]/rl);R=r[mid]
        if len(x):
            f,lw=self.b(x);p=np.exp(self.logP(x));k[mid]=-(12*f/p+3+self.logP(x,1))
            F[mid,0]=f;D[mid,0]=(4*f+p)/R;F[mid,1],dp=self.f3(x)*self.f3scale;D[mid,1]=dp/R
            w[mid]=np.exp(lw)
        right=r>=rl
        if right.any():
            xx,w[right],kr,_,_=C["core"](r[right]);k[right]=kr*r[right]
            ff,fd,_=C["core_modes"](xx);F[right,0]=ff[0];D[right,0]=fd[0]
            F[right,1],D[right,1]=self.ext(r[right])
        DD=k[:,None]*(np.array([4,9])*F-D*r[:,None])/r[:,None]**2
        return w,k*w/r,F,D,DD
