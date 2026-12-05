"""Close the spindle after its genuine material disk with a positive meridian radius, and read the physical horizontal support two-jet."""
import numpy as np
from scipy.special import ellipeinc


def smooth(t):
    s=np.clip(t,0.,1.)
    return s**3*(10+s*(-15+6*s))


def smooth_integral(t):
    s=np.clip(t,0.,1.)
    return s**4*(2.5+s*(-3+s))+np.maximum(t-1.,0.)


class Receiver:
    def __init__(self,S,h,H,cut,b=.32,width=.0045,tip=.022,extension=.006,order=16):
        self.S,self.h,self.H,self.q=S,h,H,cut
        self.B=S*h;self.O=H-self.B
        self.v=cut+extension;self.g=h*np.sin(self.v);self.c=np.sqrt(1-self.g**2)
        self.x0=S*ellipeinc(self.v,h*h);self.a0=self.B*np.cos(self.v)
        self.b,self.width,self.tip=b,width,tip
        cg=self.c;A=h*h-1+cg*cg;r=S*cg/np.sqrt(A)
        d1=S*(h*h-1)/A**1.5;d2=-3*S*(h*h-1)*cg/A**2.5
        d=width
        # Taylor match the true radius through its second derivative at the genuine port.
        p=np.array([r-b-d*d1+.5*d*d*d2,d*d1-d*d*d2,.5*d*d*d2])
        self.P=np.polynomial.polynomial.polymul(p,[0.,0.,0.,10.,-15.,6.])
        self.IP=np.r_[0.,self.P/np.arange(1,len(self.P)+1)]
        self.hard_mass=d*np.polynomial.polynomial.polyval(1.,self.IP)
        self.extra=(self.a0-b*cg-self.hard_mass)/(.75*tip)
        if not (self.extra>0 and self.tip<self.c-width and self.x0>0 and self.g>0 and r>=b and d1<=1e-12 and d2>=-1e-12):
            raise ValueError('The meridian radius or its positive closing mass is outside the specified domain')
        ab,wt=np.polynomial.legendre.leggauss(order);self.qx=.5*(ab+1);self.qw=.5*wt

    def tail(self,c):
        c=np.clip(c,0.,self.c)
        t=np.clip((c-self.c+self.width)/self.width,0.,1.)
        extra=np.polynomial.polynomial.polyval(t,self.P)
        C=np.minimum(c,self.tip)
        mass=C-.5*self.tip*smooth_integral((C-.5*self.tip)/(.5*self.tip))
        a=self.b*c+self.width*np.polynomial.polynomial.polyval(t,self.IP)+self.extra*mass
        R=self.b+extra+self.extra*(1-smooth((c-.5*self.tip)/(.5*self.tip)))
        return a,R

    def add_integral(self,angle,lo,hi,fn):
        span=np.clip(angle-lo,0.,hi-lo);phi=lo+span[:,None]*self.qx
        return span*((fn(np.cos(phi))*np.cos(phi))@self.qw)

    def profile(self,c,position=True):
        c=np.atleast_1d(np.clip(c,0.,1.))
        full=c>=self.c
        a=np.empty_like(c);rm=a.copy();x=a.copy() if position else None
        if np.any(full):
            sf=np.sqrt(np.maximum(0.,1-c[full]*c[full]));v=np.arcsin(np.minimum(sf/self.h,1.))
            a[full]=self.B*np.cos(v);rm[full]=self.S*c[full]/(self.h*np.cos(v))
            if position:x[full]=self.S*ellipeinc(v,self.h**2)
        if np.any(~full):
            ct=c[~full];av,r=self.tail(ct);a[~full]=av;rm[~full]=r
            if position:
                gamma=np.arccos(ct);a0=np.arcsin(self.g);a1=np.arccos(self.c-self.width)
                def start(u):
                    t=np.clip((u-self.c+self.width)/self.width,0.,1.)
                    return np.polynomial.polynomial.polyval(t,self.P)
                def end(u):return self.extra*(1-smooth((u-.5*self.tip)/(.5*self.tip)))
                v=self.x0+self.b*(np.sin(gamma)-self.g)+self.add_integral(gamma,a0,a1,start)
                v+=self.add_integral(gamma,np.arccos(self.tip),np.arccos(.5*self.tip),end)
                v+=self.extra*np.maximum(np.sin(gamma)-np.sqrt(1-(.5*self.tip)**2),0.)
                x[~full]=v
        return x,a,rm

    def section(self,z,phi):
        z,phi=np.broadcast_arrays(z,phi);z=z.ravel();phi=phi.ravel()
        dz=z-self.O
        if np.any((dz<=0)|(dz>=self.B)):raise ValueError('Expected a nonpolar upper horizontal section')
        cp=np.cos(phi);sp=np.sin(phi)
        l=np.zeros_like(z);u=np.ones_like(z)
        def read(m,position=False):
            nh=np.sqrt(np.maximum(0.,1-m*m));nx=nh*cp;c=np.hypot(m,nh*sp)
            x,a,rm=self.profile(c,position)
            ra=np.divide(a,c,out=np.full_like(c,self.b+self.extra),where=c>1e-12)
            return m*ra,nh,nx,c,x,rm,ra
        for _ in range(52):
            m=(u+l)/2;val=read(m)[0];lo=val<dz
            l=np.where(lo,m,l);u=np.where(lo,u,m)
        m=(l+u)/2;val,nh,nx,c,x,rm,ra=read(m,True)
        if not np.all(np.isfinite(val)) or np.max(abs(dz-val))>8e-11:
            raise ArithmeticError('Rounded receiver horizontal normal inversion did not close')
        # In the plane tangent to N, the projection of the x axis is the unit meridian direction times c.
        tg=-sp/c;vg=-m*cp/c
        E=ra+(rm-ra)*tg*tg;F=(rm-ra)*tg*vg;G=ra+(rm-ra)*vg*vg
        X=np.copysign(x,cp);Y=ra*nh*sp
        return np.stack((X*cp+Y*sp,-m/nh,-1/(nh**3*G),-X*sp+Y*cp,F/(nh*G),nh*(E-F*F/G)))
