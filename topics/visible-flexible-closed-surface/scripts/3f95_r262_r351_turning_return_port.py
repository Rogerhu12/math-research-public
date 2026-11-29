"""Use the whole true R351 turning function as a free inner receiving shape."""
import numpy as np

B=0.45
CORE_RADIUS=0.64


class RightPort:
    """The registered donor supplies its original R351 baseline and Gauss nodes."""
    def __init__(self,donor,tau):
        if not 0 <= tau <= 1:
            raise ValueError("Require 0 <= tau <= 1")
        if not hasattr(donor,"curve") or not (0.05523650 < donor.w < 0.05523653):
            raise ValueError("Require the actual R351 arclength shape, including its turn")
        self.donor,self.tau=donor,tau

    def _laws(self,y):
        p=self.donor
        t=np.clip((y-p.u0)/p.w,0.,1.)
        lift=p.w*t**6*(21+t*(-60+t*(67.5+t*(-35+7*t))))
        lift=np.where(y>=p.u0+p.w,y-p.u0-p.w/2,lift)
        delta=-.37*y+p.amp*lift
        delta_prime=-.37+p.amp*t**5*(126+t*(-420+t*(540+t*(-315+70*t))))
        return y+self.tau*delta,delta,delta_prime

    def _positive_position(self,y,order):
        p=self.donor
        U=np.pi/3
        axis=0.
        primitive=np.zeros(len(y),dtype=complex)
        for lo,hi in ((0.,p.u0),(p.u0,p.u0+p.w),(p.u0+p.w,U)):
            length=hi-lo
            a,d,_=self._laws(lo+length*p.qn)
            axis+=length*np.dot((np.exp(1j*(U-a))*(-1j*d)**order).real,p.qw)/np.sin(U)
            width=np.clip(y-lo,0.,length)
            a,d,_=self._laws(lo+width[:,None]*p.qn)
            primitive+=width*((1j*np.exp(1j*a)*(1j*d)**order)@p.qw)
        return axis+primitive

    def physical_jets(self,height,u,order=0):
        if not 0<=height<=1.4 or order not in (0,1,2):
            raise ValueError("Use the physical inner sleeve and shape order 0, 1 or 2")
        u=np.asarray(u,dtype=float)
        if u.ndim!=1:raise ValueError("A flat material angle array is required")
        v=(u+np.pi/3)%(2*np.pi/3)-np.pi/3
        y=abs(v);sg=np.where(v<0,-1.,1.)
        ans=np.zeros((3,3,len(u),3))
        if order==0:
            ans[0,0,:,2]=height
            ans[1,0,:,2]=-1.
        if order==0 and self.tau==1.:
            # Use exactly the same returned Cartesian angular jets as the actual donor.
            ans[0,:,:,:2]=B*self.donor.curve(u)[:,:,:2]
            return ans
        if order==0 and self.tau==0.:
            ans[0,0,:,0]=B;ans[0,1,:,1]=B;ans[0,2,:,0]=-B
            return ans
        a,d,dp=self._laws(y)
        phase=np.exp(1j*(sg*a-v));power=1j*sg*d
        point=self._positive_position(y,order)
        pos=(point.real+1j*sg*point.imag)*np.exp(-1j*v)
        first=1j*phase*power**order
        second=-(1+self.tau*dp)*phase*power**order
        if order:second-=order*dp*phase*power**(order-1)
        for j,z in enumerate((pos,first,second)):
            ans[0,j,:,0]=B*z.real;ans[0,j,:,1]=B*z.imag
        return ans

    def right(self,end,scale,shift,u):
        if scale!=1. or shift!=0.:
            raise ValueError("Use unit isotropic scale and zero axial offset")
        return self.physical_jets(end,u)

    def parameter_jets(self,height,u,order=1):
        return self.physical_jets(height,u,order)
