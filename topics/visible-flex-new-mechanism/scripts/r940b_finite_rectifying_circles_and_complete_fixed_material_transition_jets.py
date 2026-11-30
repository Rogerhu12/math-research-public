"""A sewn rectifying strip determined by a measured B material circle.

The Fourier directrix supplies Frenet data. The evaluated finite position uses
periodic quintic Hermite curves and one increasing lifted material registration.
Every returned derivative differentiates that same finite position.
"""
import numpy as np
from scipy.interpolate import BPoly,PchipInterpolator
from numpy.polynomial.legendre import leggauss
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import target,L,A as RADIUS
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured

P=2*np.pi


def scalar(f):
    return f[...,None]


def product(a,b):
    return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]]


def inner(a,b,cross=False):
    symbol=np.cross if cross else lambda x,y:np.sum(x*y,axis=1)
    return [symbol(a[0],b[0]),symbol(a[1],b[0])+symbol(a[0],b[1]),
            symbol(a[2],b[0])+2*symbol(a[1],b[1])+symbol(a[0],b[2])]


def power(a,b):
    return [a[0]**b,b*a[0]**(b-1)*a[1],
            b*a[0]**(b-1)*a[2]+b*(b-1)*a[0]**(b-2)*a[1]**2]


def hermite(x,d):
    return BPoly.from_derivatives(x,[list(row) for row in zip(*d,strict=True)])


def periodic_end(j):
    return [np.concatenate((a,a[:1]),axis=0) for a in j]


def smooth(x):
    z=np.clip(x,0,1)
    return z**3*(10+z*(-15+6*z)),30*z*z*(1-z)**2,60*z*(1-z)*(1-2*z)


def primitive_clip(x,w):
    mag=np.abs(x);z=np.clip((mag-w)/w,0,1)
    step,dstep,_=smooth(z)
    integral=z-z**4*(2.5+z*(-3+z))
    value=np.sign(x)*np.where(mag<=w,mag,w*(1+integral))
    return value,1-step,-np.sign(x)*dstep/w


def fourier(c,u,orders):
    freq=np.arange(1,len(c)+1)
    e=np.exp(1j*u[:,None]*freq)
    return [2*np.real(e@((1j*freq[:,None])**i*c)) for i in orders]


class Donor:
    @measured('actual_B7_donor_closed_circle_Frenet_two_jets_and_positive_lift')
    def __init__(self,world,tstar,order,vertical,scaled,angle_count=257,n=256):
        self.tstar=tstar;self.scaled=scaled
        p=P*np.arange(angle_count)/angle_count
        y=world.six('tube',np.full_like(p,tstar),p)
        self.center=np.mean(y[:,0],axis=0)
        c=np.fft.rfft(y[:,0]-self.center,axis=0)[1:order+1]/angle_count
        # Attenuate only the displacement along the least-variance donor-plane normal.
        _,_,vt=np.linalg.svd(y[:,0]-self.center,full_matrices=False)
        plane=vt[-1];c=c+(vertical-1)*(c@plane)[:,None]*plane
        u=np.linspace(0,P,n+1);quad,ww=leggauss(10)
        ab=.5*(u[1:]+u[:-1]);hw=.5*np.diff(u)
        nodes=(ab[:,None]+hw[:,None]*quad).ravel()
        speed=np.linalg.norm(fourier(c,nodes,[1])[0],axis=1)
        lengths=hw*(speed.reshape(n,-1)@ww)
        self.a=float(np.sqrt(target(np.array([tstar]))[0,1]))
        factor=self.a*P/np.sum(lengths)
        c=c*factor;lengths=lengths*factor
        d=fourier(c,u[:-1],range(6));v=d[1:4];acc=d[2:5];jerk=d[3:6]
        speed2=inner(v,v);wedge=inner(v,acc,True);cross2=inner(wedge,wedge)
        if min(np.min(speed2[0]),np.min(cross2[0]))<=1.e-10:
            raise ValueError('directrix speed or curvature is unresolved')
        speed=power(speed2,.5)
        T=product(v,[scalar(i) for i in power(speed2,-.5)])
        B=product(wedge,[scalar(i) for i in power(cross2,-.5)])
        q=product(inner(wedge,jerk),product(power(speed2,1.5),power(cross2,-1.5)))
        QT=product(T,[scalar(i) for i in q])
        W=[b+z for b,z in zip(B,QT,strict=True)]
        self.q=hermite(u,periodic_end(q));self.g=hermite(u,periodic_end(d[:3]))
        self.W=hermite(u,periodic_end(W))
        ell=np.r_[0.,np.cumsum(lengths)];ell[-1]=P*self.a
        enc=periodic_end(speed[:2]);self.ell=hermite(u,[ell,*enc])
        le=self.ell.derivative().c;qe=self.q.derivative().c
        if le.min()<=0:raise ValueError('nonpositive arc-clock Bernstein derivative')
        # All possible clothed positions use |v| <= bound. This is a finite-polynomial test.
        self.vmax=float(.83*np.min(le/np.maximum(1.e-13,np.abs(qe))))
        if self.vmax<.035:raise ValueError('regular part of the rectifying generator is too short')
        self.qmax=float(np.max(abs(self.q.c)))
        raw_tangent=fourier(c,p,[1])[0]
        raw_acc=fourier(c,p,[2])[0]
        binormal=np.cross(raw_tangent,raw_acc);binormal/=np.linalg.norm(binormal,axis=1)[:,None]
        self.sign=1. if np.sum(binormal*y[:,1])>=0 else -1.
        rk=np.unique(np.r_[np.linspace(0,L,521),.1,.1+4.65,0,L])
        g0=target(rk)
        self.dscale=PchipInterpolator(rk,np.sqrt(g0[:,1])/self.a if scaled else np.ones(len(rk)))
        density=np.sqrt(g0[:,0])/self.dscale(rk)
        self.clock=PchipInterpolator(rk,density).antiderivative()
        self.info=dict(center=tstar,order=order,vertical=vertical,scaled=scaled,
                       regular_half_width=self.vmax,arc=self.a*P,orientation=self.sign,
                       minimum_arc_slope=float(le.min()),generator_nodes=n)
        self.coeff=c

    def materials(self,p,v):
        want=self.a*np.mod(p,P);lo=(-1-np.ceil(self.qmax*np.abs(v)/(self.a*P)))*P
        hi=P-lo
        x=np.mod(p,P)
        for k in range(28):
            k0=np.floor(x/P);u=x-k0*P
            val=self.ell(u)+k0*(self.a*P)+v*self.q(u)-want
            slope=self.ell(u,1)+v*self.q(u,1)
            lo=np.where(val<=0,x,lo);hi=np.where(val>=0,x,hi)
            nxt=x-val/slope
            x=np.where((nxt>=lo)&(nxt<=hi),nxt,.5*(lo+hi))
        u=np.mod(x,P)
        err=self.ell(u)+np.floor(x/P)*(self.a*P)+v*self.q(u)-want
        if max(abs(err),default=0)>1.e-10:raise ArithmeticError('periodic inverse failed to converge')
        return u

    def six(self,t,p,width):
        d=self.dscale(t);dt=self.dscale(t,1);dtt=self.dscale(t,2)
        if self.scaled:
            # Use the original smooth analytic radius in the position, including at C1 PCHIP knots.
            x=np.pi*t/L;sn=np.sin(x);cs=np.cos(x);rate=np.pi/L
            d=(RADIUS-sn**4/512)/self.a
            dt=-4*sn**3*cs*rate/(512*self.a)
            dtt=-(12*sn**2*cs**2-4*sn**4)*rate**2/(512*self.a)
        raw=self.sign*(self.clock(t)-self.clock(self.tstar))
        rawt=self.sign*self.clock(t,1);rawtt=self.sign*self.clock(t,2)
        v,c1,c2=primitive_clip(raw,min(width,self.vmax/1.5))
        vt=c1*rawt;vtt=c2*rawt**2+c1*rawtt
        u=self.materials(p,v)
        q=self.q(u);qu=self.q(u,1);a=self.ell(u,1)+v*qu;b=self.ell(u,2)+v*self.q(u,2)
        up=self.a/a;ut=-vt*q/a
        upp=-b*up**2/a;utp=-(b*ut+vt*qu)*up/a
        utt=-(b*ut**2+2*vt*qu*ut+vtt*q)/a
        g,gu,guu=(self.g(u,k) for k in range(3))
        W,Wu,Wuu=(self.W(u,k) for k in range(3))
        Y=g+scalar(v)*W;A=gu+scalar(v)*Wu;B=guu+scalar(v)*Wuu
        Yp=scalar(up)*A;Yt=scalar(ut)*A+scalar(vt)*W
        Ytt=scalar(utt)*A+scalar(ut**2)*B+scalar(2*ut*vt)*Wu+scalar(vtt)*W
        Ytp=scalar(utp)*A+scalar(ut*up)*B+scalar(vt*up)*Wu
        Ypp=scalar(upp)*A+scalar(up**2)*B
        return np.stack((self.center+scalar(d)*Y,scalar(dt)*Y+scalar(d)*Yt,
            scalar(d)*Yp,scalar(dtt)*Y+scalar(2*dt)*Yt+scalar(d)*Ytt,
            scalar(dt)*Yp+scalar(d)*Ytp,scalar(d)*Ypp),axis=1)


class Sewn:
    def __init__(self,donor,core,span):
        self.donor=donor;self.core=core;self.span=span
        if span<=core or not (0<donor.tstar-span and donor.tstar+span<L):
            raise ValueError('sewing width would touch a hard endpoint')

    def field(self,k,t,p,Y):
        out=np.zeros_like(Y)
        if k!='tube':return out
        diff=t-self.donor.tstar;keep=np.abs(diff)<self.span
        if not np.any(keep):return out
        t0=t[keep];d=diff[keep];h=self.span-self.core
        s,s1,s2=smooth((self.span-abs(d))/h)
        st=-np.sign(d)*s1/h;stt=s2/h**2
        Z=self.donor.six(t0,p[keep],max(self.core,self.span*.55))-Y[keep]
        out[keep]=scalar(s)[:,None]*Z
        out[keep,1]+=scalar(st)*Z[:,0]
        out[keep,3]+=2*scalar(st)*Z[:,1]+scalar(stt)*Z[:,0]
        out[keep,4]+=scalar(st)*Z[:,2]
        return out
