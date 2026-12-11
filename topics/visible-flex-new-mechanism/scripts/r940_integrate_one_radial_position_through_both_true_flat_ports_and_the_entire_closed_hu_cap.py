"""Evaluate the retained complete radial input from one positional primitive through both flat ports."""
import functools
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import pbdv


def consistent_radial(finite, source):
    class Radial(finite.Radial):
        def __init__(self):
            self.P = source
            self.stepmass = quad(lambda t: math.exp(-1/(t*(1-t))),0,1,epsabs=1e-15)[0]
            self.weak=np.array([
                [3.5508454217779115,2.5161022793650125,.9250377093261664,1.343153863416174,.5290625952487311,2.9326483882683263],
                [-3.8209166889760735,6.408359086069024,-1.3006887525525623,5.535197859441605,5.692006546842705,4.762950414922978]])
            self.nu=(1.4-source.AC**2-1)/2
            def basis(x):
                rt=math.sqrt(2.)
                f,fp=pbdv(self.nu,rt*x);g,gp=pbdv(self.nu,-rt*x)
                t=math.exp(source.AC*x)
                return t*np.array([[f,g],[source.AC*f+rt*fp,source.AC*g-rt*gp]])
            self._basis=basis
            self.coeff=np.linalg.solve(basis(source.T),[1.,source.VR])
            self.l,vl=basis(-source.T)@self.coeff
            self.l=float(self.l)
            self.scale=.25*math.exp(-2*source.AC*source.T)/vl
            q,c=self.core_normal(-source.T)
            qr,cr=self.core_normal(source.T)
            base=source.normal(source.BASE);m,p,d=3.4,.94,.001
            peak=p-m*d*(.5-2*source.primitive(.5))
            early=base+m*d/2;late=q+d*(m-c)/2
            widths=np.array([d,(peak-early)/m,d,(peak-late)/m,d])
            starts=self.l-widths.sum()+np.r_[0.,np.cumsum(widths)[:-1]]
            def left(i,t):
                if i==0:return base+m*d*source.primitive(t),m*source.smooth(t)
                if i==1:return early+m*widths[i]*t,m
                if i==2:return peak+m*d*(t-2*source.primitive(t)),m*(1-2*source.smooth(t))
                if i==3:return peak-m*widths[i]*t,-m
                return late+d*(-m*t+(c+m)*source.primitive(t)),-m+(c+m)*source.smooth(t)
            dr=.017
            def right(i,t):
                return (base+(qr-base)*t*t*(3-2*t)+dr*cr*t*t*(1-t),
                        -(6*(qr-base)*t*(1-t)+dr*cr*t*(2-3*t))/dr)
            self.g=[(starts,widths,left),(np.array([1+dr]),np.array([-dr]),right)]
            self.a,self.b=float(starts[0]),1+dr
            self.breaks=sorted(set([self.a,self.b,self.l,1.,*starts]))
            self._weaknode={}
            for side in (0,1):
                cut=source.LEFT if side==0 else source.RIGHT
                end=self.a if side==0 else self.b
                sign=-1 if side==0 else 1
                ell=math.log(end/cut)/8;delta=math.copysign(2**-42,ell)
                nodes=[source.A if side==0 else source.R,cut,end]
                for j in range(1,8):
                    nodes.extend([cut*math.exp(j*ell),cut*math.exp(j*ell-delta)])
                total=0.
                for n in range(45):
                    h=source.HSTEP*2.**-n
                    for step in (h,h**13,h,h**13):
                        total+=step
                        nodes.append(cut*math.exp(sign*total))
                self._weaknode[side]=sorted(set(nodes))
            self.hbase={self.b:-self._weak_integral(self.b,source.R,1)}
            for lo,hi in reversed(list(zip(self.breaks[:-1],self.breaks[1:]))):
                self.hbase[lo]=self.hbase[hi]-self.integral(lo,hi)
            self.h0=self.hbase[self.a]

        def core_normal(self,x):
            r,v=self._basis(x)@self.coeff
            fac=self.scale*math.exp(-2*self.P.AC*x);w=fac*v
            return self.P.normal(w),fac*(x*x-1.4)*r/(v*(1+w*w)**1.5)

        @functools.lru_cache(maxsize=32768)
        def core_at(self,r):
            if r<=self.l:x=-self.P.T
            elif r>=1.:x=self.P.T
            else:x=brentq(lambda x:(self._basis(x)@self.coeff)[0]-r,
                           -self.P.T,self.P.T,xtol=2e-15,rtol=1e-15)
            rr,v=self._basis(x)@self.coeff
            fac=self.scale*math.exp(-2*self.P.AC*x)
            return x,fac*v,fac*(x*x-1.4)*rr/v

        def slope(self,r):
            if self.l<=r<=1.:
                _,w,wp=self.core_at(float(r));return w,wp
            return super().slope(r)

        @functools.lru_cache(maxsize=16384)
        def _weak_cell(self,a,b,side):
            base=self.P.BASE
            if b-a<=8*math.ulp(b):
                return (b-a)*self.weak_slope((a+b)/2,side)[0]
            return base*(b-a)*quad(lambda s:self.weak_slope(a+(b-a)*s,side)[0]/base,
                                   0.,1.,epsabs=2e-13,epsrel=2e-13,limit=45)[0]

        def _weak_integral(self,lo,hi,side):
            lo=max(self.P.A,lo);hi=min(self.P.R,hi)
            if lo>=hi:return 0.
            pts=[lo]+[r for r in self._weaknode[side] if lo<r<hi]+[hi]
            # For a ramp narrower than one world-coordinate ulp the integral is
            # still bounded by (r_hi-r_lo)*max(w); positions use the one primitive.
            return math.fsum(self._weak_cell(a,b,side) for a,b in zip(pts,pts[1:]))

        def integral(self,lo,hi):
            if self.l<=lo and hi<=1.:
                x=self.core_at(float(lo))[0];y=self.core_at(float(hi))[0]
                return quad(lambda t:self.scale*math.exp(-2*self.P.AC*t)*
                            (self._basis(t)@self.coeff)[1]**2,x,y,epsabs=3e-16,epsrel=2e-14)[0]
            return quad(lambda r:self.slope(r)[0],lo,hi,epsabs=3e-16,epsrel=2e-14)[0]

        @functools.lru_cache(maxsize=16384)
        def wh(self,r):
            if r<self.a:
                w,wp=self.weak_slope(r,0)
                return w,wp,self.hbase[self.a]-self._weak_integral(r,self.a,0)
            if r>=self.b:
                w,wp=self.weak_slope(r,1)
                return w,wp,-self._weak_integral(r,self.P.R,1)
            j=np.searchsorted(self.breaks,r,side='right');hi=self.breaks[j]
            w,wp=self.slope(r)
            return w,wp,self.hbase[hi]-self.integral(r,hi)
    return Radial()


def verify(finite,source,output):
    import json
    rad=consistent_radial(finite,source);old=finite.Radial(source)
    r=np.unique(np.r_[np.linspace(.002,source.R,1401),rad.breaks,old.breaks])
    q=np.array([rad.wh(float(x)) for x in r]);o=np.array([old.wh(float(x)) for x in r])
    raw=np.abs(q-o).max(axis=0)
    test=[]
    for a,b in [(rad.a+.00013,rad.a+.00017),(.249,.2491),(.6,.62),(.86,.861),(1.01,1.01003)]:
        test.append(abs((rad.wh(b)[2]-rad.wh(a)[2])-quad(lambda x:rad.wh(x)[0],a,b,epsabs=1e-17)[0]))
    s=dict(core_left=rad.l,core_scale=rad.scale,old_diff_w_wp_z=raw.tolist(),
           primitive_integral_residual=max(test),piecewise_weak_slope_bound=source.BASE*math.exp(7),
           weak_port_height_upper=source.R*source.BASE*math.exp(7),sample_count=len(r))
    (Path(output)/'whole-upper-position-primitive-audit.json').write_text(json.dumps(s,indent=2))
    print('SINGLE POSITION PRIMITIVE',json.dumps(s),flush=True)
    if max(test)>3e-13 or raw[0]>1e-9 or raw[1]>1e-6 or raw[2]>1e-9:
        raise ArithmeticError('The independent original-to-primitive differences exceeded the audit thresholds.')
    return rad
