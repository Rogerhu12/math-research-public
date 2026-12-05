"""A degree-one, positive arclength chart compiled from actual planar curvature-radius sections."""
import numpy as np
from scipy.interpolate import BSpline
import r939_close_the_support_displacement_at_every_horizontal_normal_and_keep_every_radial_control_strictly_convex as support

PER=2*np.pi
class Arc:
    def __init__(self,field,nr=46,n=512,order=82):
        self.field=field
        self.lo=field.lo+.012;self.hi=field.hi-.022
        k=np.r_[[self.lo]*4,np.linspace(self.lo,self.hi,nr+1)[1:-1],[self.hi]*4]
        self.rad=BSpline(k,np.eye(len(k)-4),3);sites=np.array([k[i+1:i+4].mean() for i in range(len(k)-4)])
        p=PER*np.arange(n)/n
        values=np.stack([field.base(np.full(n,z),p)[5] for z in sites])
        if values.min()<=0:raise ArithmeticError('A true radius used in the arclength normalization lost its sign')
        filt=support.jackson(order);self.m=np.arange(0,len(filt),2)
        self.rho=np.fft.rfft(values,axis=1)[:,self.m].real*filt[self.m]/n;self.rho[:,1:]*=2
        self.lower=float(values.min()/values.mean(axis=1).max())

    def primitive(self,z,p):
        hz=np.clip(z,self.lo,self.hi);B=self.rad(hz)@self.rho
        D=(self.rad(hz,1)@self.rho)*((z>self.lo)&(z<self.hi))[:,None]
        m=self.m[1:];s=np.sin(p[:,None]*m)/m;c=np.cos(p[:,None]*m)
        f=(B[:,1:]*s).sum(axis=1)/B[:,0]
        dz=((D[:,1:]*s).sum(axis=1)-f*D[:,0])/B[:,0]
        dp=1+(B[:,1:]*c).sum(axis=1)/B[:,0]
        return p+f,dz,dp

    def gate(self,z):
        span=self.hi-self.lo
        def one(x):
            t=np.clip(x,0,1)
            return support.hard.smooth(t),30*t*t*(1-t)**2
        a,ap=one((z-self.lo)/(.16*span));b,bp=one((self.hi-z)/(.19*span))
        return a*b,ap*b/(.16*span)-a*bp/(.19*span)

    def chart(self,x,u,amplitude):
        C=self.field.old.chart(x,u);z,zx,zu=C[0];p,px,pu=C[1]
        if amplitude==0:return C
        a,dz,dp=self.primitive(z,p);w,wp=self.gate(z);w*=amplitude;wp*=amplitude
        target=a+w*(u-a);new=p.copy();lo=target-PER;hi=target+PER
        for _ in range(27):
            s,sz,sp=self.primitive(z,new);diff=s-target
            if abs(diff).max()<2e-12:break
            neg=diff<0;lo=np.where(neg,new,lo);hi=np.where(neg,hi,new)
            trial=new-diff/sp;new=np.where((trial>=lo)&(trial<=hi),trial,(lo+hi)/2)
        else:raise ArithmeticError('The positive material arclength inverse did not close')
        # At fixed height the old material coordinate and both cumulative length angles have positive degree one.
        coeff=(1-w)*dz+wp*(u-a)-sz
        return np.array([[z,zx,zu],[new,(coeff*zx+(1-w)*dp*px)/sp,(coeff*zu+(1-w)*dp*pu+w)/sp]])
