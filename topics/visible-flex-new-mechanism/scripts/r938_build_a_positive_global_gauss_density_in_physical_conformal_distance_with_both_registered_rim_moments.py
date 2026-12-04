"""One positive longitude density on the physical conformal interval, including all intrinsic turns."""
import hashlib
import numpy as np
from scipy.interpolate import BSpline, CubicSpline, PPoly, BPoly
from r938_recover_the_complete_small_core_gauss_field_and_its_parallel_frame_in_the_original_material_chart import Frame
from r938_transport_the_registered_longitude_along_the_actual_meridian_without_repeating_a_hard_latitude import Transport
TAU=2*np.pi


class Angle:
    def __init__(self,F,modes):
        old=F.height.f
        self.x=old.x.copy()
        self.modes=np.asarray(modes,dtype=int)
        if np.any(self.modes%2) or np.any(self.modes<=0):raise ValueError("Fourier seed must be even and positive")
        ar=np.zeros((7,len(self.x)-1,6+len(modes)))
        ar[:,:,:6]=old.c[:,:,1:]
        for i,k in enumerate(modes):
            q=np.cos(k*self.x);q[-1]=q[0]
            ar[-4:,:,6+i]=CubicSpline(self.x,q,bc_type="periodic").c
        f=PPoly(ar,self.x)
        self.mean=f.integrate(0,TAU)/TAU
        ar[-1]-=self.mean
        b=BPoly.from_power_basis(PPoly(ar,self.x)).c
        self.scale=np.maximum(np.max(abs(b),axis=(0,1)),1e-12)
        self.f=PPoly(ar/self.scale,self.x);self.ant=self.f.antiderivative()
        self.zero=self.ant(0.);self.bb=b/self.scale
        self.integral_error=np.max(abs(self.ant(TAU)-self.zero))

    def data(self,x):
        x=np.asarray(x)
        return self.f(x),self.f(x,nu=1),self.ant(x)-self.zero


class GlobalDensity(Transport):
    def __init__(self,F,knots,modes,order):
        self.F,self.C,self.g,self.T=F,F.C,F.g,F.T
        self.h=Angle(F,modes);self.knots=np.asarray(knots,dtype=float)
        if min(np.diff(self.knots))<=0 or self.knots[0]!=0 or self.knots[-1]!=1:raise ValueError("Invalid physical knot fractions")
        knot=self.T*np.r_[[0.]*3,self.knots,[1.]*3];self.nr=len(knot)-4
        self.B=BSpline(knot,np.eye(self.nr),3,axis=0,extrapolate=False)
        self.order=int(order);self.gx,self.gw=np.polynomial.legendre.leggauss(self.order)
        self.breaks=np.unique(np.r_[0,self.T,self.T*self.knots,self.C.coordinate(self.C.knots),np.linspace(0,self.T,73)])
        panels=self.integrals(self.breaks[:-1],self.breaks[1:])
        self.prefix=np.vstack((np.zeros(self.nr),np.cumsum(panels,axis=0)))
        m=self.prefix[-1];self.moment=m
        D=len(self.h.scale);unit=np.diag(self.h.scale)
        self.start,self.end=unit[0],unit[3]
        y=np.array([0.,self.T]);_,p,t,K,*_=self.radial(y);ty=p*p*K
        self.end_mean_error=float(max(abs(self.h.mean[[0,3]]-t)))
        fixed=np.zeros((self.nr,D))
        fixed[0]=unit[1];fixed[-1]=unit[4]
        fixed[1]=fixed[0]+self.T*self.knots[1]*ty[0]*unit[2]/3
        fixed[-2]=fixed[-1]-self.T*(1-self.knots[-2])*ty[1]*unit[5]/3
        free=np.arange(2,self.nr-2);self.pivot=int(free[np.argmax(abs(m[free]))])
        if abs(m[self.pivot])<1e-5:raise ValueError("Singular full-density terminal moment")
        fixed[self.pivot]=(self.end-self.start-m@fixed)/m[self.pivot]
        self.free=free[free!=self.pivot];self.map=np.eye(self.nr)[:,self.free]
        self.map[self.pivot]=-m[self.free]/m[self.pivot]
        self.fixed=fixed;self.control=np.zeros((len(self.free),D))
        self.amplitude=0.;self.radii_cache={}

    def raw_clock(self,y):
        p,t,K=self.g.geometry(self.F.r_of_y(y))
        return t,K*p*p

    def integrals(self,a,b):
        a=np.asarray(a);b=np.asarray(b);m=(a+b)/2;h=(b-a)/2
        y=(m[:,None]+h[:,None]*self.gx).ravel()
        _,ty=self.raw_clock(y)
        return h[:,None]*np.einsum('q,iqr->ir',self.gw,(ty[:,None]*self.B(y)).reshape(len(a),self.order,self.nr))

    def profiles(self,y):
        y=np.asarray(y);i=np.clip(np.searchsorted(self.breaks,y,side='right')-1,0,len(self.breaks)-2)
        return self.B(y),self.B(y,nu=1),self.prefix[i]+self.integrals(self.breaks[i],y)

    def radial(self,y):return self.F.radial(y)

    @property
    def coefficients_array(self):return self.fixed+self.map@self.control

    def coefficients(self,y):
        y=np.atleast_1d(y)
        b,d,h=self.profiles(y);C=self.coefficients_array
        _,p,t,K,c,cp,ph=self.radial(y)
        return list(zip(p,t,K,self.start+h@C,b@C,d@C,c,cp,ph,np.zeros(len(y)),np.zeros(len(y)),np.zeros(len(y)),strict=True))

    def inverse(self,co,u):
        j=co[4];uf=np.asarray(u)-co[6];turn=np.floor(uf/TAU);uf=uf-turn*TAU
        x=self.h.x;mass=x+(self.h.ant(x)-self.h.zero)@j
        if np.min(np.diff(mass))<=0 or abs(mass[-1]-TAU)>2e-9:raise ValueError("Density lost a registered angular interval")
        idx=np.clip(np.searchsorted(mass,uf,side='right')-1,0,len(x)-2)
        lo=x[idx].copy();hi=x[idx+1].copy()
        th=lo+(hi-lo)*(uf-mass[idx])/(mass[idx+1]-mass[idx])
        for _ in range(38):
            z=th+(self.h.ant(th)-self.h.zero)@j-uf
            if np.max(abs(z),initial=0)<6e-13:break
            rate=1+self.h.f(th)@j
            lo=np.where(z<0,th,lo);hi=np.where(z>=0,th,hi)
            q=th-z/rate
            th=np.where(abs(z)<2e-14,th,np.where((q>lo)&(q<hi),q,(lo+hi)/2))
        if max(abs(th+(self.h.ant(th)-self.h.zero)@j-uf),default=0)>7e-12:raise ValueError("Unresolved registered angular root")
        return th,turn

    def per_angle(self,co,theta,lift):
        p,t,K,h,j,jy,c,cp,ph,*_=co
        B,Bt,I=self.h.data(np.asarray(theta)%TAU)
        theta=np.asarray(theta)%TAU+TAU*lift
        J=theta+I@j
        return t+B@h,Bt@h,1+B@j,J,I@jy,ph+t*(I@j)-I@h

    def azimuth(self,y,theta):
        y=np.atleast_1d(y);theta=np.asarray(theta)
        B,Bt,I=self.h.data(theta);co=self.coefficients(y);cols=[]
        for p,t,K,h,j,jy,c,cp,ph,*_ in co:
            cols.append([t+B@h,Bt@h,1+B@j,cp+I@jy,ph+t*(I@j)-I@h,c+theta+I@j])
        return np.asarray(cols)

    def archive(self,path,original):
        np.savez_compressed(path,metric_frame_sha256=original,knots=self.knots,modes=self.h.modes,order=self.order,
                            control=self.control,moment=self.moment,coefficients=self.coefficients_array,pivot=self.pivot)

    @classmethod
    def load(cls,original,path):
        with np.load(path,allow_pickle=False) as f:
            with open(original,'rb') as fd:
                if hashlib.file_digest(fd,'sha256').hexdigest()!=str(f['metric_frame_sha256']):raise ValueError("Different finite hard bank")
            obj=cls(Frame.load(original),f['knots'],f['modes'],int(f['order']))
            if max(abs(obj.moment-f['moment']))>1e-10 or int(f['pivot'])!=obj.pivot:raise ValueError("Different full radial moments")
            obj.control=f['control'].copy()
            if np.max(abs(obj.coefficients_array-f['coefficients']))>1e-9:raise ValueError("Different global density coefficients")
            return obj
