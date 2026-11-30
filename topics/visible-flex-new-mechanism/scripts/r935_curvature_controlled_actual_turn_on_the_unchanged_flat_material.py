"""Arc-length rounded shoulders joined to the unchanged exact full M+ return, before full physical testing."""
from math import factorial
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq
from r935_a_flat_full_return_and_bounded_curvature_short_rotational_material import YL,YR,V0,pf,smooth,npoly
from scipy.special import erf
from r885_complete_named_scientific_operands import sha,raw
from r935_actual_complete_flat_wing_and_hard_matched_spatial_profiles import (
    ExplicitWing,ZTOP,profile_jet,floatq)

ID='R935 geometric-radius shoulder with the same full flat return and positive radial coordinate v1'


def gaussian_moments(t):
    """Integrals from zero to t of z**j exp(-z*z), j=0,1,2."""
    t=np.asarray(t,float);e=np.exp(-t*t)
    i0=np.sqrt(np.pi)*erf(t)/2.
    values=[i0,-np.expm1(-t*t)/2.,(i0-t*e)/2.]
    # Prevent cancellation in the third moment when reading signed endpoint jets.
    small=t<.08
    if np.any(small):
        z=t[small]
        for m in range(3):
            v=np.array(values[m],copy=True)
            v[small]=sum((-1)**k*z**(2*k+m+1)/(factorial(k)*(2*k+m+1)) for k in range(10))
            values[m]=v
    return values


class FixedSpeed:
    """Antiderivative of the actual right polynomial speed and a consistent C1 fit on the left."""
    def __init__(self,F,panels):
        yl,yr=float(YL),float(YR)
        def left(z):
            u=np.asarray(z,float)
            vv=float(V0)**2+sum(c*pf(u,h,p) for h,p,c in F.ll)
            lower=np.sqrt(vv);slope=np.zeros_like(u)
            for h,p,c in F.ll:
                slope+=c*2*p*16**p*h**(2*p)*u**(2*p-1)*(h-u)/(h+u)**(4*p+1)
            slope/=2*lower
            t=np.clip((u-yl)/(yr-yl),0.,1.);w=smooth(t)
            dw=140*t**3*(1-t)**3/(yr-yl)
            return (1.-w)*lower+w*F.cr,(1-w)*slope+dw*(F.cr-lower)
        x=np.unique(np.r_[0.,yl,yr,np.linspace(0.,yr,2*panels+1),
                          [a for a in F.sample_knots if 0<a<yr],[h for h,p,c in F.ll if 0<h<yr]])
        for _ in range(10):
            v,a=left(x);h=np.diff(x)
            bad=(v[:-1]+h*a[:-1]/3<=0.)|(v[1:]-h*a[1:]/3<=0.)
            if not np.any(bad):break
            x=np.sort(np.r_[x,.5*(x[:-1]+x[1:])[bad]])
        else:raise ArithmeticError('whole left speed control floor unresolved')
        self.left=CubicHermiteSpline(x,v,a);self.integral=self.left.antiderivative()
        self.fit_nodes=len(x);self.pieces=[];remaining=0.
        for a,b,co,_ in reversed(F.right):
            prim=[0.]+[v/(k+1) for k,v in enumerate(co)]
            self.pieces.append((a,b,co,prim,remaining))
            remaining+=(b-a)*sum(prim)
        self.yr=yr;self.j=self.pieces[0][1];self.remaining=remaining
        

    def read(self,d):
        d=np.asarray(d,float);y=self.j-d
        s=np.empty_like(d);v=np.empty_like(d);vd=np.empty_like(d)
        left=y<=self.yr
        s[left]=self.remaining+self.integral(self.yr)-self.integral(y[left])
        v[left]=self.left(y[left]);vd[left]=-self.left(y[left],1)
        for a,b,co,prim,rest in self.pieces:
            use=(y>a)&(y<=b);t=(y[use]-a)/(b-a)
            s[use]=rest+(b-a)*(sum(prim)-npoly(prim,t))
            v[use]=npoly(co,t)
            derivative=[k*q for k,q in enumerate(co) if k]
            vd[use]=-npoly(derivative,t)/(b-a) if derivative else 0.
        if not np.isfinite(s+v+vd).all() or np.any(v<=0.):raise ArithmeticError('invalid frozen radial arclength clock')
        return s,v,vd


class RoundedWing(ExplicitWing):
    def __init__(self,F,width,amplitude,turn_length,panels=48,waist_x=0.,clock="fixed"):
        super().__init__(F,width,amplitude,panels,waist_x)
        if not .20<=turn_length<=.56:raise ValueError('arc-length turn outside supplied domain')
        self.turn_length=float(turn_length)
        vj=floatq(F.desc['junction_speed']);vy=self.velocity(np.array([self.j]))[1][0]
        self.floor=min(1.6,.75*vj);self.gap=vj-self.floor
        self.linear=-vy/(2*self.gap)
        self.clock_width=min(.05/max(vj,1.),1./(1.+abs(self.linear)))
        if clock not in ('fixed','spatial'):raise ValueError('unknown physical clock')
        self.fixed_speed=FixedSpeed(F,panels) if clock=='fixed' else None
        if not self.arc(self.j)[0]>self.turn_length:raise ValueError('turn crosses the inner hard boundary')
        d=brentq(lambda t:self.arc(t)[0]-self.turn_length,0.,self.j,xtol=1e-14)
        self.start=self.j-d;self.left=self.start-self.width
        if self.left<=0:raise ValueError('splice crosses the fixed inner open collar')
        z=np.linspace(0.,1.,panels+1);th=(np.pi/2)*z*z*(3.-2*z);th1=3*np.pi*z*(1.-z)
        cs=np.cos(th);sn=np.sin(th);cs[-1]=0.;sn[0]=0.
        self.cs=CubicHermiteSpline(z,cs,-sn*th1);self.sn=CubicHermiteSpline(z,sn,cs*th1)
        self.csi=self.cs.antiderivative();self.sni=self.sn.antiderivative()
        self.radial_gain=float(self.turn_length*(self.csi(1.)-self.csi(0.)))
        self.vertical_loss=float(self.turn_length*(self.sni(1.)-self.sni(0.)))
        self.extra_y=[self.left,self.start,self.j, self.j-self.clock_width]
        for prop in (.125,.25,.375,.5,.625,.75,.875):
            self.extra_y.append(self.j-brentq(lambda t:self.arc(t)[0]-prop*self.turn_length,0.,d,xtol=1e-14))
        self.desc=dict(identity=ID,fixed=F.tag(),physical_turn=self.turn_length,
                       splice=self.width,amplitude=self.amp,waist_shift=self.waist_x,
                       turn_panels=panels,clock=clock,junction=self.j,departure=self.start,clock_width=self.clock_width)
        self._tag=[ID,sha(raw(self.desc))]

    def arc(self,d):
        if self.fixed_speed is not None:return self.fixed_speed.read(d)
        d=np.asarray(d,float);t=d/self.clock_width;m0,m1,m2=gaussian_moments(t)
        ah=self.linear*self.clock_width;factor=1.+self.linear*d;e=np.exp(-t*t)
        s=self.floor*d+self.gap*self.clock_width*(m0+2*ah*m1+ah*ah*m2)
        v=self.floor+self.gap*e*factor*factor
        vd=2*self.gap*e*factor*(self.linear-factor*t/self.clock_width)
        return s,v,vd

    def profile(self,y):
        y=np.asarray(y,float);tail=y>=self.j
        shape=y.shape
        r,rp,rpp,z,zp,zpp=[np.empty(shape,float) for _ in range(6)]
        if tail.any():
            # The original full flat annulus is used at exactly the original material points.
            R,Z=super().profile(y[tail])
            for u,g,k in ((r,R,0),(rp,R,1),(rpp,R,2),(z,Z,0),(zp,Z,1),(zpp,Z,2)):u[tail]=g.at(k,0)
        active=~tail
        if active.any():
            s,v,vd=self.arc(self.j-y[active]);ell=self.turn_length
            q=np.clip(s/ell,0.,1.);past=s>=ell
            c=self.cs(q);n=self.sn(q);dc=self.cs(q,1)/ell;dn=self.sn(q,1)/ell
            c=np.where(past,0.,c);n=np.where(past,1.,n)
            dc=np.where(past,0.,dc);dn=np.where(past,0.,dn)
            r[active]=self.base.rj+ell*(self.csi(q)-self.csi(0.))
            z[active]=ZTOP-ell*(self.sni(q)-self.sni(0.))-np.maximum(s-ell,0.)
            rp[active]=-v*c;rpp[active]=vd*c+v*v*dc
            zp[active]=v*n;zpp[active]=-vd*n-v*v*dn
        return profile_jet(r,rp,rpp),profile_jet(z,zp,zpp)

    def added_displacement(self):
        span=float(self.arc(self.j-self.left)[0])
        # On each Hermite subinterval the four control values are bounded by 2.
        return self.amp*(self.base.rj+4*self.turn_length+span+2.92)+abs(self.waist_x)
