"""A finite, globally thick family of mixed-curvature two-disk carriers on the original waist."""
import numpy as np
from scipy.integrate import solve_ivp

from rounded_disk_source import RoundedReleasedDisk, const, mul, lift, smooth


class ProxRegularCarrier(RoundedReleasedDisk):
    outer_radius=.900
    inner_radius=.0035
    ramp=.00025
    horizontal_bound=3.252

    def __init__(self,root,period,cfg,height):
        super().__init__(root,period,cfg)
        self.transverse_curvature=float(height)
        self.height=self.transverse_curvature
        if not -5<=self.transverse_curvature<=.55:raise ValueError("transverse curvature outside the certified interval")
        self.amplitude=0.
        self.wall_shear_start=1.085
        self.shell_constant=1.365
        self.sqrt_constant=self.horizontal_bound**2+self.shell_constant**2
        self.height_bias=.5*max(self.transverse_curvature,0.)*.195**2
        R=self.outer_radius;ri=self.inner_radius;e=self.ramp
        self.inner_length=np.pi*ri/2+e
        self.fillet_length=self.inner_length+R*np.pi/2
        self.plane_start=self.fillet_start+self.fillet_length
        self.center_scale=self.core*np.exp(self.sigma*(self.plane_start+self.emax))
        y=np.zeros(2);self.inner_sections=[]
        for lo,hi in ((0.,e),(e,self.inner_length-e),(self.inner_length-e,self.inner_length)):
            def ode(t,unused):
                th=self.inner_turn(np.array([t]))[0][0]
                return np.array([np.sin(th),np.cos(th)])
            sol=solve_ivp(ode,(lo,hi),y,rtol=3e-14,atol=4e-17,method="DOP853",dense_output=True,max_step=(hi-lo)/8)
            if not sol.success:raise ArithmeticError(sol.message)
            self.inner_sections.append((lo,hi,sol.sol));y=sol.y[:,-1]
        self.depth=R+y[0];self.rise=y[1]
        self.outer_ramp=e+R*e/(2*ri)

    def inner_turn(self,t):
        e=self.ramp;ri=self.inner_radius;L=self.inner_length
        z=np.minimum(t,L-t);u=np.clip(z/e,0.,1.)
        angle=e*(u**3-.5*u**4)/ri+np.maximum(z-e,0)/ri
        angle=np.where(t>L/2,np.pi/2-angle,angle)
        rate=u*u*(3-2*u)/ri
        rateprime=(6*u*(1-u)/(ri*e))*np.where(t>L/2,-1.,1.)
        return angle,rate,rateprime

    def inner_from_outer(self,v):
        # v=t+R*theta(t) is strictly increasing and keeps the physical roll well resolved.
        top=self.inner_length;rr=self.outer_radius
        lo=np.zeros_like(v);hi=np.full_like(v,top)
        for _ in range(44):
            mid=.5*(lo+hi);left=mid+rr*self.inner_turn(mid)[0]<v
            lo=np.where(left,mid,lo);hi=np.where(left,hi,mid)
        t=(lo+hi)/2;th,k,kp=self.inner_turn(t)
        dt=1/(1+rr*k);ddt=-rr*kp*dt**3
        pos=np.empty((2,len(v)))
        for a,b,section in self.inner_sections:
            hit=(t>=a)&(t<=b)
            if np.any(hit):pos[:,hit]=section(t[hit])
        return pos,th,k,kp,dt,ddt

    def curve_data(self,s):
        uq,inv=np.unique(s,return_inverse=True)
        Z,N=self.waist_complex(uq)
        return Z[inv],N[inv]

    def profile(self,x,z):
        d=np.sqrt(self.sqrt_constant-x*x);b=self.transverse_curvature
        f=d-self.shell_constant+.5*b*z*z-self.height_bias
        fx=-x/d;fz=b*z;fxx=-self.sqrt_constant/d**3;fxxx=-3*self.sqrt_constant*x/d**5
        return f,fx,fz,fxx,fxxx

    def profile_jets(self,x,z):
        f,fx,fz,fxx,fxxx=self.profile(x[:,0],z[:,0]);b=self.transverse_curvature
        d=np.sqrt(self.sqrt_constant-x[:,0]**2)
        height=lift(x,d-self.shell_constant-self.height_bias,fx,fxx)+.5*b*mul(z,z)
        return height,lift(x,fx,fxx,fxxx),b*z

    def roof_jets(self,x,z):
        height,fx,fz=self.profile_jets(x,z)
        den=const(1.,len(x))+mul(fx,fx)+mul(fz,fz);ss=den[:,0]
        inv=lift(den,ss**-.5,-.5*ss**-1.5,.75*ss**-2.5);R=self.outer_radius
        return np.stack((x-R*mul(fx,inv),const(self.H+self.rise,len(x))+height+R*inv,z-R*mul(fz,inv)),axis=-1)

    def wall_roll(self,s,y,zn=None):
        z,no=self.curve_data(s) if zn is None else zn
        m=len(s);R=self.outer_radius
        result=np.empty((m,6,3));wall=y<=self.H
        if np.any(wall):
            sy=y[wall];Z=z[wall];N=no[wall];n=len(sy)
            t=np.clip((sy-self.strip_start)/self.strip_width,0.,1.);u=2*t-1;q=1-u*u
            active=(sy>self.strip_start)&(sy<self.strip_start+self.strip_width)
            w=const(self.amplitude*q**3,n)
            w[:,2]=np.where(active,-12*self.amplitude*u*q*q/self.strip_width,0.)
            w[:,5]=np.where(active,-24*self.amplitude*q*(1-5*u*u)/self.strip_width**2,0.)
            c=Z+mul(w,N)
            lo=self.wall_shear_start;D=self.H-lo
            h,dh,ddh=smooth((sy-lo)/D);chi=const(h,n);chi[:,2]=dh/D;chi[:,5]=ddh/D**2
            yy=const(sy,n);yy[:,2]=1
            horizontal=Z-R*N
            yy+=mul(chi,self.profile_jets(horizontal.real,horizontal.imag)[0])
            result[wall]=np.stack((c.real,yy,c.imag),-1)
        if np.any(~wall):
            v=y[~wall]-self.H;Z=z[~wall];N=no[~wall];n=len(v)
            pos,th,k,kp,dt,ddt=self.inner_from_outer(v)
            t=const(th,n);t[:,2]=k*dt;t[:,5]=kp*dt*dt+k*ddt
            c,sn=np.cos(th),np.sin(th)
            cj=lift(t,c,-sn,-c);sj=lift(t,sn,c,-sn)
            d=const(R+pos[0],n);d[:,2]=sn*dt;d[:,5]=k*c*dt**2+sn*ddt
            yy=const(self.H+pos[1],n);yy[:,2]=c*dt;yy[:,5]=-k*sn*dt**2+c*ddt
            C=Z-mul(d,N);height,fx,fz=self.profile_jets(C.real,C.imag)
            raw=(mul(cj,N.real)-mul(fx,sj),sj,mul(cj,N.imag)-mul(fz,sj))
            n2=sum(mul(row,row) for row in raw);s0=n2[:,0]
            den=lift(n2,s0**-.5,-.5*s0**-1.5,.75*s0**-2.5)
            vals=(C.real,yy+height,C.imag)
            result[~wall]=np.stack([v0+R*mul(num,den) for num,v0 in zip(raw,vals)],axis=-1)
        return result

    def sv_jet(self,s,v):
        wall=v<self.plane_start;ans=np.empty((len(s),6,3))
        if np.any(wall):ans[wall]=self.wall_roll(s[wall],self.h+v[wall])
        if np.any(~wall):
            W=super().sv_jet(s[~wall],v[~wall])
            ans[~wall]=self.roof_jets(W[:,:,0],W[:,:,2])
        return ans

    def evaluate(self,p,hemisphere=1):
        W=super().evaluate(p,1)
        center=abs(p)<=np.exp(-self.sigma*(self.plane_start+self.angle_end))
        if np.any(center):
            W[center]=self.roof_jets(W[center,:,0],W[center,:,2])
        W[:,:,1]*=hemisphere
        return W

    def contour_rows(self,rows):
        e=self.outer_ramp;L=self.fillet_length
        return np.unique(np.r_[np.linspace(0,self.wall_shear_start,rows),np.linspace(self.wall_shear_start,self.H,rows+1),
            self.H+np.r_[np.linspace(0,e,max(7,rows//5)),np.linspace(e,L-e,rows+1),np.linspace(L-e,L,max(7,rows//5))]])
