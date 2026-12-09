"""Two clamped symmetry meridians share a free physical length and a free pole height."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import minimize
from numpy.polynomial.legendre import leggauss

def hermite(t,order):
    if order==0:return 1-3*t*t+2*t**3,t-2*t*t+t**3,3*t*t-2*t**3
    if order==1:return -6*t+6*t*t,1-4*t+3*t*t,6*t-6*t*t
    return -6+12*t,-4+6*t,6-12*t
class Curves:
    def __init__(self,base,flat,preferred_length,preferred_height,cells=8):
        self.front=base;self.flat=flat
        ext=np.r_[[0.]*3,np.linspace(0,1,cells+1),[1.]*3];n=len(ext)-4
        self.B=BSpline(ext,np.eye(n)[:,2:-2],3)
        self.nc=n-4;self.n=2*self.nc+2
        self.alpha=[];self.k=[]
        for p in base:
            T=p[1];self.alpha.append(np.arctan2(-T[0],T[1]))
            self.k.append(p[2]@np.array([-np.cos(self.alpha[-1]),-np.sin(self.alpha[-1])])/(T@T))
        self.target=np.r_[preferred_length,preferred_height,np.zeros(2*self.nc)]
        self.last=None;self.cached=None
        self.g,self.weight=leggauss(8);self.nq=64
        self.u=(np.arange(self.nq)[:,None]+(self.g+1)/2)/self.nq
    def angles(self,x,i,u,order=0):
        h0,h1,h2=hermite(u,order);b=self.B(u,nu=order)
        phi=h0*self.alpha[i]+h1*self.k[i]*(x[0]-self.flat)+h2*np.pi/2+b@x[2+i*self.nc:2+(i+1)*self.nc]
        grad=np.zeros(u.shape+(self.n,));grad[...,0]=h1*self.k[i]
        grad[...,2+i*self.nc:2+(i+1)*self.nc]=b
        return phi,grad
    def values(self,x):
        if self.last is not None and np.array_equal(x,self.last):return self.cached
        L=x[0]-self.flat;eq=[];je=[];iq=[];ji=[];details=[]
        for i in range(2):
            phi,DP=self.angles(x,i,self.u)
            V=np.stack((-np.sin(phi),np.cos(phi)),axis=-1);N=np.stack((-np.cos(phi),-np.sin(phi)),axis=-1)
            iv=np.einsum("nqc,q->nc",V,self.weight)/(2*self.nq)
            pos=self.front[i][0]+L*np.cumsum(iv,axis=0)
            dv=np.einsum("nqc,nqk,q->nck",N,DP,self.weight)/(2*self.nq)
            deriv=L*np.cumsum(dv,axis=0);deriv[:,:,0]+=np.cumsum(iv,axis=0)
            eq.extend(pos[-1]-np.array([self.flat,x[1]]))
            end=deriv[-1].copy();end[1,1]-=1;je.extend(end)
            arg=np.linspace(0,1,self.nq+1);ang,_=self.angles(x,i,arg)
            val,gr=self.angles(x,i,arg,1);curv=val/L;dc=gr/L;dc[:,0]-=curv/L
            # A strictly positive radius before reaching the circular flat pole and the actual centered diameter budget.
            budget=5.035**2-np.sum(pos*pos,axis=1)
            iq.extend(np.r_[.965-curv,.965+curv,budget,pos[:,0]-.95*self.flat])
            ji.extend(np.vstack((-dc,dc,-2*np.einsum("nc,nck->nk",pos,deriv),deriv[:,0])))
            details.append(dict(end=pos[-1].tolist(),curvature=float(abs(curv).max()),diameter=float(2*np.linalg.norm(pos,axis=1).max()),
                minimum_angle=float(ang.min()),maximum_angle=float(ang.max())))
        self.last=x.copy();self.cached=np.asarray(eq),np.asarray(je),np.asarray(iq),np.asarray(ji),details
        return self.cached
    def solve(self):
        w=np.r_[.075,.14,np.full(2*self.nc,.006)]
        def fun(x):return .5*np.sum(w*(x-self.target)**2)
        def grad(x):return w*(x-self.target)
        con=[dict(type="eq",fun=lambda x:self.values(x)[0],jac=lambda x:self.values(x)[1]),
             dict(type="ineq",fun=lambda x:self.values(x)[2],jac=lambda x:self.values(x)[3])]
        bounds=[(4.5,7.45),(1.7,4.85)]+[(-3.25,3.25)]*(2*self.nc)
        outputs=[];records=[]
        for L,P,weak in ((5.1,2.8,-1.),(5.45,3.25,-1.6),(5.8,3.6,-1.8),(5.1,3.6,-.85),
                         (5.8,3.1,-2.2),(6.2,3.8,-1.7),(5.35,4.1,-1.45),(6.4,4.15,-2.1)):
            x0=self.target.copy();x0[:2]=[L,P];x0[2+self.nc:2+self.nc+max(2,self.nc//2)]=weak
            ans=minimize(fun,x0,jac=grad,bounds=bounds,constraints=con,method="SLSQP",
                         options=dict(maxiter=170,ftol=2e-11,disp=False))
            eq,je,iq,ji,det=self.values(ans.x)
            info=dict(start=[L,P,weak],message=str(ans.message),equality=float(abs(eq).max()),
               least_inequality=float(iq.min()),length=float(ans.x[0]),pole=float(ans.x[1]),axis=det,
               objective=float(fun(ans.x)),coefficients=ans.x.tolist())
            records.append(info)
            if info["equality"]<5e-8 and info["least_inequality"]>-3e-7:
                if not any(np.max(abs(ans.x-y))<2e-5 for y in outputs):outputs.append(ans.x.copy())
        return records,outputs
    def concrete(self,x,i,s,S,stop,flat_speed):
        # The true meridian arclength clock equals the given unit speed at the shoulder
        # and the actual plane's radial speed in the entire retained polar neighborhood.
        s=np.asarray(s);z=np.clip(s/stop,0,1);L=x[0];v=flat_speed
        h=6*z**5-15*z**4+10*z**3
        prim=z**6-3*z**5+2.5*z**4
        # The integral of 30 z²(1-z)² is precisely h.
        bump=30*z*z*(1-z)**2;extra=(L-v*(S-stop))/stop-(1+v)/2
        ell=stop*(z+(v-1)*prim+extra*h)+v*np.maximum(s-stop,0)
        speed=1+(v-1)*h+extra*bump
        accel=((v-1)*30*z**2*(1-z)**2+extra*60*z*(1-z)*(1-2*z))/stop
        if min(speed)<=0:raise ArithmeticError("the common length clock reverses")
        flat=s>=stop-1e-13;ell[flat]=L-v*(S-s[flat]);speed[flat]=v;accel[flat]=0.
        extent=L-self.flat;u=np.clip(ell/extent,0,1)
        # Split quadrature at every angle-spline breakpoint before accumulating.
        P=np.tile(self.front[i][0],(len(s),1))
        for left,right in zip(np.unique(self.B.t)[:-1],np.unique(self.B.t)[1:]):
            width=np.clip(u-left,0,right-left)
            t=left+width[:,None]*(1+self.g[None])/2
            a,_=self.angles(x,i,t);v0=np.stack((-np.sin(a),np.cos(a)),axis=-1)
            P+=extent*width[:,None]*np.einsum("nqc,q->nc",v0,self.weight)/2
        a,_=self.angles(x,i,u);ap,_=self.angles(x,i,u,1)
        norm=np.stack((-np.cos(a),-np.sin(a)),axis=-1)
        T=np.stack((-np.sin(a),np.cos(a)),axis=-1)
        D=speed[:,None]*T;DD=(speed**2*ap/extent)[:,None]*norm+accel[:,None]*T
        # Correct the actual small shooting residual in the defined position, with zero first
        # and second corrections at both ends; record the pre-correction discrepancy separately.
        err=self.values(x)[0][2*i:2*i+2]
        smooth=6*u**5-15*u**4+10*u**3;sp=30*u**2*(1-u)**2
        spp=60*u*(1-u)*(1-2*u)
        P-=smooth[:,None]*err;D-=(sp*speed/extent)[:,None]*err
        DD-=(spp*(speed/extent)**2+sp*accel/extent)[:,None]*err
        P[flat]=np.column_stack((v*(S-s[flat]),np.full(flat.sum(),x[1])))
        D[flat]=[-v,0];DD[flat]=0
        return np.stack((P,D,DD),axis=1)
